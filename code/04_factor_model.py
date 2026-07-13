"""
Step 4: Factor-model skill rating (inspired by the 2025 "Soccer Factor Model" paper,
which borrows from Fama-French asset-pricing factor models).

Idea: a player's per-match VAEP-lite value is partly explained by how strong their TEAM
was that match (a "market factor" -- strong teams create more/better chances for everyone
on the pitch) and partly by the player's own individual skill. We regress:

    player_match_value ~ team_strength_factor + player_fixed_effect

The player_fixed_effect (alpha) is the skill component *net of* team strength -- i.e. how
much value a player adds above and beyond what their team's overall quality would predict.

We proxy "team_strength_factor" using team-match total xG differential (a standard team
performance measure derivable from the same event data -- no external market-value data
needed for this quick PoC).

Validation: we don't have free access to real transfer-market values in this sandbox, so
as a sanity check we compare the top-alpha players against the actual WC2022 Golden
Ball (best player) and Golden Boot (top scorer) award winners -- a weak but independent
external signal that the ranking should correlate with.
"""
import os
import pandas as pd
import numpy as np
import statsmodels.formula.api as smf

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(PROJECT_ROOT, 'data')
OUTPUT_DIR = os.path.join(PROJECT_ROOT, 'output')

os.makedirs(OUTPUT_DIR, exist_ok=True)

events = pd.read_parquet(os.path.join(DATA_DIR, 'wc2022_events.parquet'))
by_match = pd.read_csv(os.path.join(DATA_DIR, 'vaep_lite_by_match.csv'))

# --- Build team strength factor per match: team's total shot xG minus opponent's ---
shots = events[events['type'] == 'Shot'].copy()
shots['shot_statsbomb_xg'] = shots['shot_statsbomb_xg'].fillna(0)
team_match_xg = shots.groupby(['match_id', 'team'])['shot_statsbomb_xg'].sum().reset_index()

matches = pd.read_csv(os.path.join(DATA_DIR, 'wc2022_matches.csv'))
team_factor_rows = []
for mid, grp in team_match_xg.groupby('match_id'):
    if len(grp) < 2:
        continue
    teams = grp['team'].tolist()
    xgs = dict(zip(grp['team'], grp['shot_statsbomb_xg']))
    for t in teams:
        opp_xg = sum(v for k, v in xgs.items() if k != t)
        team_factor_rows.append({'match_id': mid, 'team': t, 'team_xg_diff': xgs[t] - opp_xg})
team_factor = pd.DataFrame(team_factor_rows)

# --- Map player -> team per match (mode of team tagged to their events) ---
player_team = events.dropna(subset=['player']).groupby(['match_id', 'player'])['team'] \
    .agg(lambda x: x.value_counts().idxmax()).reset_index()

reg_df = by_match.merge(player_team, on=['match_id', 'player'], how='left')
reg_df = reg_df.merge(team_factor, on=['match_id', 'team'], how='left')
reg_df = reg_df.dropna(subset=['team_xg_diff'])

# Keep players with >=3 matches for stable fixed-effect estimates
match_counts = reg_df.groupby('player')['match_id'].nunique()
keep_players = match_counts[match_counts >= 3].index
reg_df = reg_df[reg_df['player'].isin(keep_players)].copy()

# --- Fixed-effects regression: vaep_lite ~ team_xg_diff + C(player) ---
# Player fixed effect coefficient = "alpha" (skill net of team strength context)
model = smf.ols('vaep_lite ~ team_xg_diff + C(player)', data=reg_df).fit()

coefs = model.params.filter(like='C(player)').reset_index()
coefs.columns = ['term', 'alpha']
coefs['player'] = coefs['term'].str.extract(r'C\(player\)\[T\.(.+)\]')
coefs = coefs.dropna(subset=['player']).sort_values('alpha', ascending=False)

coefs.to_csv(os.path.join(OUTPUT_DIR, 'factor_model_alpha.csv'), index=False)

print(f"Regression R^2: {model.rsquared:.3f}  |  team_xg_diff coef: {model.params['team_xg_diff']:.3f} "
      f"(p={model.pvalues['team_xg_diff']:.4f})")
print("\nTop 15 players by factor-model alpha (skill net of team strength):")
print(coefs[['player', 'alpha']].head(15).to_string(index=False))

# --- Sanity check against independent external signal: WC2022 award winners ---
golden_ball = "Lionel Andrés Messi Cuccittini"     # Best Player
golden_boot = "Kylian Mbappé Lottin"                # Top scorer
print(f"\nSanity check -- Golden Ball winner ({golden_ball}) rank:",
      int(coefs.reset_index(drop=True).index[coefs['player'] == golden_ball][0]) + 1
      if (coefs['player'] == golden_ball).any() else "not in filtered set")
print(f"Sanity check -- Golden Boot winner ({golden_boot}) rank:",
      int(coefs.reset_index(drop=True).index[coefs['player'] == golden_boot][0]) + 1
      if (coefs['player'] == golden_boot).any() else "not in filtered set")
