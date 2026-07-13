"""
Step 2: VAEP-lite — a lightweight replication of the VAEP idea (Decroos et al. 2019)
without training a full ML model. We credit players for actions that raise scoring
probability, using StatsBomb's built-in shot xG as the ground-truth value signal:

  - Shooter gets full credit  = shot_statsbomb_xg
  - Key passer (assist)       = pass_shot_assist credit = xg of the shot it created
  - Second-to-last passer     = 0.5x credit (simple possession-chain decay, VAEP-style)
  - Goal bonus                = +1.0 on top of xg for actual goals (like VAEP's actual-outcome term)

This is a simplified, transparent stand-in for VAEP's full probabilistic action-value
model (which requires training gradient-boosted scoring/conceding probability models
on labeled game states) -- suitable for a quick PoC.
"""
import os
import pandas as pd
import numpy as np

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(PROJECT_ROOT, 'data')
OUTPUT_DIR = os.path.join(PROJECT_ROOT, 'output')

os.makedirs(OUTPUT_DIR, exist_ok=True)

events = pd.read_parquet(os.path.join(DATA_DIR, 'wc2022_events.parquet'))
events = events.sort_values(['match_id', 'index']).reset_index(drop=True)

player_value = {}  # (player, match_id) -> value

def add_value(player, match_id, val):
    if pd.isna(player):
        return
    key = (player, match_id)
    player_value[key] = player_value.get(key, 0.0) + val

shots = events[events['type'] == 'Shot'].copy()
shots['shot_statsbomb_xg'] = shots['shot_statsbomb_xg'].fillna(0)

for _, row in shots.iterrows():
    xg = row['shot_statsbomb_xg']
    is_goal = row['shot_outcome'] == 'Goal'
    goal_bonus = 1.0 if is_goal else 0.0

    # 1. Shooter credit
    add_value(row['player'], row['match_id'], xg + goal_bonus)

    # 2. Key pass (assist) credit -- find the pass that assisted this shot
    if pd.notna(row.get('shot_key_pass_id')):
        passer_rows = events[events['id'] == row['shot_key_pass_id']]
        if len(passer_rows) > 0:
            passer = passer_rows.iloc[0]['player']
            add_value(passer, row['match_id'], xg + goal_bonus)  # full assist credit

            # 3. Second-to-last action decay: whoever passed to the assister
            possession = passer_rows.iloc[0]['possession']
            match_events = events[(events['match_id'] == row['match_id']) &
                                   (events['possession'] == possession) &
                                   (events['index'] < passer_rows.iloc[0]['index'])]
            prior_passes = match_events[match_events['type'] == 'Pass']
            if len(prior_passes) > 0:
                second_passer = prior_passes.iloc[-1]['player']
                if second_passer != passer:
                    add_value(second_passer, row['match_id'], 0.5 * (xg + goal_bonus))

# Aggregate to player level (sum across all matches, count matches played)
rows = []
for (player, match_id), val in player_value.items():
    rows.append({'player': player, 'match_id': match_id, 'vaep_lite': val})
df = pd.DataFrame(rows)

player_agg = df.groupby('player').agg(
    total_vaep_lite=('vaep_lite', 'sum'),
    matches=('match_id', 'nunique')
).reset_index()
player_agg['vaep_lite_per90'] = player_agg['total_vaep_lite'] / player_agg['matches']
player_agg = player_agg.sort_values('total_vaep_lite', ascending=False)

player_agg.to_csv(os.path.join(OUTPUT_DIR, 'vaep_lite_ratings.csv'), index=False)
df.to_csv(os.path.join(DATA_DIR, 'vaep_lite_by_match.csv'), index=False)

print("Top 15 players by total VAEP-lite value (WC 2022):")
print(player_agg.head(15).to_string(index=False))
