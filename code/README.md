# Football Analytics Prototypes — Proof of Concept

Two working prototypes built on **free, open data** (StatsBomb Open Data, via `statsbombpy`).
No API keys, no paid data, no manual downloads needed — everything below runs from scratch.

---

## Prototype A — Athlete Evaluation (off-ball extension + factor-model alpha)

**Data:** FIFA World Cup 2022, all 64 matches, full event data + shot freeze-frames (234,637 events)

**What it does:**

1. `02_vaep_lite.py` — replicates the spirit of VAEP (Decroos et al., 2019) using a
   simplified, transparent credit-assignment rule on StatsBomb's built-in shot xG
   (shooter credit + key-pass/assist credit + second-pass decay).
2. `03_offball_extension.py` — **the twist**: uses 360 shot freeze-frame data to measure
   space-to-nearest-defender and teammate support at the moment of every shot, and blends
   this into an "extended rating" that captures off-ball positioning value — a gap flagged
   in the literature (VAEP/xT only value on-ball actions).
3. `04_factor_model.py` — **the twist**: a fixed-effects regression
   `player_value ~ team_strength + player_dummy`, borrowing from the Fama-French factor
   model idea (as in the 2025 "Soccer Factor Model" paper) to separate individual skill
   ("alpha") from the effect of playing on a strong team.

**Validation (sanity check, since real transfer-market data isn't freely accessible in
this sandbox):** top-ranked players by factor-model alpha are Messi (rank 1) and Mbappé
(rank 2) — the actual WC2022 Golden Ball and Golden Boot winners. R² = 0.40, team-strength
coefficient significant at p<0.0001.

### Exact steps to reproduce

```bash
pip install statsbombpy pandas numpy scipy scikit-learn statsmodels pyarrow --break-system-packages

python3 code/01_pull_data.py          # pulls all WC2022 events (~2-3 min, ~230k rows)
python3 code/02_vaep_lite.py          # on-ball VAEP-lite score per player
python3 code/03_offball_extension.py  # + off-ball space-adjusted extension
python3 code/04_factor_model.py       # factor-model alpha (skill net of team strength)
```

**Outputs:** `output/vaep_lite_ratings.csv`, `output/extended_ratings_with_offball.csv`,
`output/factor_model_alpha.csv`

---

## Prototype B — Match Prediction (Dixon-Coles + live in-game win probability)

**Data:** La Liga 2015/16, full season (380 matches, 20 teams, complete round robin)

**What it does:**

1. `06_dixon_coles.py` — fits the landmark Dixon & Coles (1997) model via MLE: team
   attack/defense strengths, home advantage, and the ρ low-score correlation correction.
   Converged with home_adv=0.36, ρ=-0.070 (matches the literature's typical -0.03 to -0.10
   range). Barcelona/Real Madrid correctly rank #1/#2 in attack strength; Atlético Madrid
   has the best defense — consistent with that season's actual standings.
2. `07_live_winprob.py` — **the twist**: extends the static pre-match model into a live,
   in-game win-probability curve. At any minute `t` with current score `(h, a)`, it scales
   the fitted full-match goal rates by remaining-time fraction `(90-t)/90` and Monte Carlo
   simulates (20,000 draws) the rest of the match to get `P(home win)`, `P(draw)`,
   `P(away win)` at that moment — repeated every 2 minutes to build a full curve. This is
   the type of live win-probability model common in NBA/NFL analytics but flagged as
   underdeveloped in football research.

**Demo scenario:** Real Madrid (H) vs Barcelona (A), goals at minute 20 (home), 55 (away),
78 (away). The win-probability curve correctly jumps at each goal and converges to 100%/0%
certainty exactly at minute 90 (see `output/live_winprob_demo.png`).

### Exact steps to reproduce

```bash
pip install statsbombpy pandas numpy scipy matplotlib --break-system-packages

python3 code/05_pull_laliga_results.py   # pulls La Liga match results, multiple seasons
python3 code/06_dixon_coles.py           # fits Dixon-Coles on 2015/16 full season
python3 code/07_live_winprob.py          # live win-prob demo + plot
```

**Outputs:** `output/dixon_coles_params.csv`, `output/dixon_coles_global.json`,
`output/live_winprob_demo.csv`, `output/live_winprob_demo.png`

### To query any custom scenario

```python
from code.07_live_winprob import live_curve  # (rename module to import, or copy the function)
curve = live_curve("Sevilla", "Villarreal", goal_events=[(35, 'away')])
```

Any of the 20 La Liga 2015/16 teams can be passed as `home_team`/`away_team` (see
`output/dixon_coles_params.csv` for the full list).

---

## Known limitations of this PoC (be upfront about these if you extend it)

- **Athlete evaluation:** VAEP-lite is a simplified rule-based approximation, not the full
  trained probabilistic action-value model from the original paper. The off-ball weighting
  (70/30 split) and space-multiplier bounds are illustrative, not tuned/validated.
- **Factor model:** validated only against 2 award-winner data points (Messi/Mbappé) — a
  real validation would need a larger external ground truth (e.g. scout ratings or
  market values), which wasn't freely accessible in this environment.
- **Match prediction:** Dixon-Coles was fit on a single season (380 matches) — the
  literature explicitly flags single-season fits as a generalizability risk; a production
  version should fit across multiple seasons with time-decay weighting.
- **Live win-probability:** treats goal events as instantaneous given inputs — it doesn't
  yet condition on red cards, substitutions, or momentum/pressure state, which would be a
  natural next iteration (and would need event-level in-game data rather than just final
  score sequences).
