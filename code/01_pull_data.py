"""
Step 1: Pull StatsBomb Open Data for FIFA World Cup 2022 (event data + 360 freeze-frame data).
This is free, public data — no API key needed.
"""
import os
import pandas as pd
from statsbombpy import sb

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(PROJECT_ROOT, 'data')

os.makedirs(DATA_DIR, exist_ok=True)

COMPETITION_ID = 43   # FIFA World Cup
SEASON_ID = 106        # 2022

print("Pulling match list...")
matches = sb.matches(competition_id=COMPETITION_ID, season_id=SEASON_ID)
matches.to_csv(os.path.join(DATA_DIR, 'wc2022_matches.csv'), index=False)
print(f"  {len(matches)} matches found")

# Pull events for every match (event data includes shot xG, pass details, etc.)
all_events = []
match_ids = matches['match_id'].tolist()

for i, mid in enumerate(match_ids):
    try:
        ev = sb.events(match_id=mid)
        ev['match_id'] = mid
        all_events.append(ev)
        print(f"  [{i+1}/{len(match_ids)}] match {mid}: {len(ev)} events")
    except Exception as e:
        print(f"  [{i+1}/{len(match_ids)}] match {mid} FAILED: {e}")

events = pd.concat(all_events, ignore_index=True)
events.to_parquet(os.path.join(DATA_DIR, 'wc2022_events.parquet'))
print(f"Total events: {len(events)}")
print(f"Saved to {os.path.join(DATA_DIR, 'wc2022_events.parquet')}")
