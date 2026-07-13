"""
Step 5: Pull La Liga match results (score only, lightweight) across many seasons
from StatsBomb Open Data, to fit the Dixon-Coles model (needs many matches per
team to estimate stable attack/defense strengths).
"""
import pandas as pd
from statsbombpy import sb

season_ids = [90, 42, 4, 1, 2, 27, 26, 25, 24, 23, 22, 21, 41, 40, 39, 38, 37]  # 2004/05 - 2020/21

all_matches = []
for sid in season_ids:
    m = sb.matches(competition_id=11, season_id=sid)
    all_matches.append(m)
    print(f"season_id {sid}: {len(m)} matches")

matches = pd.concat(all_matches, ignore_index=True)
matches = matches[['match_id', 'match_date', 'season', 'home_team', 'away_team',
                    'home_score', 'away_score']]
matches['season'] = matches['season'].astype(str)
matches.to_csv('/home/claude/project/data/laliga_results.csv', index=False)
print(f"\nTotal matches: {len(matches)}")
print(matches.tail())
