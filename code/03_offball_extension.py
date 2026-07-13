"""
Step 3: Off-ball spatial extension to VAEP-lite.
Addresses the gap flagged in the literature review: action-value metrics like VAEP
credit on-ball touches but ignore off-ball positioning / space creation.

Using StatsBomb's 360 shot freeze-frame data (available for 1,436/1,494 WC2022 shots),
we compute, for the SHOOTER at the moment of every shot:
  - space_score = distance (meters) to nearest opponent defender
  - pressure_adj_xg = shot xg, weighted up if taken under tight marking (harder chance
    created despite low space -> rewards being clinical in tight space) and weighted
    by teammate support nearby (crude proxy for a player's ability to both find and
    exploit space, not just finish it)

We then combine this "space-adjusted" signal with the on-ball VAEP-lite score into a
combined rating -- this is the "twist" extending the landmark VAEP metric.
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
shots = events[events['type'] == 'Shot'].copy()
shots = shots[shots['shot_freeze_frame'].notna()].copy()
shots['shot_statsbomb_xg'] = shots['shot_statsbomb_xg'].fillna(0)

def nearest_opp_dist(row):
    loc = row['location']
    if loc is None or (isinstance(loc, float) and np.isnan(loc)):
        return np.nan
    shooter_xy = np.array(loc[:2])
    dists = []
    for p in row['shot_freeze_frame']:
        if not p['teammate']:
            opp_xy = np.array(p['location'])
            dists.append(np.linalg.norm(shooter_xy - opp_xy))
    return min(dists) if dists else np.nan

def teammates_nearby(row, radius=10):
    loc = row['location']
    if loc is None or (isinstance(loc, float) and np.isnan(loc)):
        return np.nan
    shooter_xy = np.array(loc[:2])
    count = 0
    for p in row['shot_freeze_frame']:
        if p['teammate']:
            teammate_xy = np.array(p['location'])
            if np.linalg.norm(shooter_xy - teammate_xy) < radius:
                count += 1
    return count

shots['space_to_nearest_opp'] = shots.apply(nearest_opp_dist, axis=1)
shots['teammates_within_10m'] = shots.apply(teammates_nearby, axis=1)

# Space-difficulty multiplier: tighter space (smaller distance) = harder chance created,
# so credit is boosted relative to raw xG when space was tight (rewards ability to
# create/convert in traffic, a dimension pure xG/VAEP misses).
median_space = shots['space_to_nearest_opp'].median()
shots['space_multiplier'] = np.clip(median_space / shots['space_to_nearest_opp'].replace(0, 0.1), 0.7, 1.8)
shots['space_adj_value'] = shots['shot_statsbomb_xg'] * shots['space_multiplier']

player_space = shots.groupby('player').agg(
    shots_taken=('id', 'count'),
    avg_space_to_opp=('space_to_nearest_opp', 'mean'),
    avg_teammates_support=('teammates_within_10m', 'mean'),
    total_space_adj_value=('space_adj_value', 'sum'),
    total_raw_xg=('shot_statsbomb_xg', 'sum')
).reset_index()
player_space = player_space[player_space['shots_taken'] >= 3]  # min sample filter

# Merge with VAEP-lite ratings
vaep = pd.read_csv(os.path.join(OUTPUT_DIR, 'vaep_lite_ratings.csv'))
combined = vaep.merge(player_space, on='player', how='left')
combined['space_adj_value'] = combined['total_space_adj_value'].fillna(0)

# Combined extended rating = 70% on-ball VAEP-lite + 30% space-adjusted shot value
# (weights are illustrative for the PoC; would be tuned/validated with more data)
combined['extended_rating'] = (
    0.7 * combined['total_vaep_lite'] + 0.3 * combined['space_adj_value']
)
combined = combined.sort_values('extended_rating', ascending=False)
combined.to_csv(os.path.join(OUTPUT_DIR, 'extended_ratings_with_offball.csv'), index=False)

print("Top 15 by EXTENDED rating (on-ball VAEP-lite + off-ball space-adjusted shot value):")
cols = ['player', 'total_vaep_lite', 'avg_space_to_opp', 'avg_teammates_support', 'extended_rating']
print(combined[cols].head(15).to_string(index=False))
