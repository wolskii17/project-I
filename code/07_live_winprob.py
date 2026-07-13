"""
Step 7: Live in-game win-probability simulator (the "twist" on Dixon-Coles).

Dixon-Coles gives PRE-match attack/defense strengths -> full 90-min expected goals
(lambda, mu). This extension conditions on the CURRENT match state (score, minute)
and Monte Carlo-simulates the REMAINING time only, to produce a live win/draw/loss
probability curve -- similar in spirit to NBA/NFL live win-probability models, which
are comparatively underdeveloped in football research (the gap identified earlier).

Method:
  1. Get pre-match lambda (home exp. goals/90) and mu (away exp. goals/90) from the
     fitted Dixon-Coles attack/defense parameters.
  2. At a given minute `t` (0-90) with current score (h, a), scale the full-match
     rates by remaining time fraction: lambda_rem = lambda * (90-t)/90, same for mu.
  3. Simulate N=20,000 independent Poisson draws for goals scored by each side in the
     remaining time, add to current score, and tally P(home win), P(draw), P(away win).
  4. Repeat for every minute 0->90 to build the live probability curve.
"""
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

params = pd.read_csv('/home/claude/project/output/dixon_coles_params.csv').set_index('team')
with open('/home/claude/project/output/dixon_coles_global.json') as f:
    glob = json.load(f)
home_adv, rho = glob['home_adv'], glob['rho']

def pre_match_rates(home_team, away_team):
    a_h, d_h = params.loc[home_team, ['attack', 'defense']]
    a_a, d_a = params.loc[away_team, ['attack', 'defense']]
    lam = np.exp(a_h - d_a + home_adv)   # home expected goals over 90 min
    mu = np.exp(a_a - d_h)                # away expected goals over 90 min
    return lam, mu

def live_win_prob(home_team, away_team, minute, home_score, away_score, n_sims=20000, seed=0):
    rng = np.random.default_rng(seed)
    lam, mu = pre_match_rates(home_team, away_team)
    frac_remaining = max(0.0, (90 - minute) / 90)
    lam_rem = lam * frac_remaining
    mu_rem = mu * frac_remaining

    extra_home = rng.poisson(lam_rem, n_sims)
    extra_away = rng.poisson(mu_rem, n_sims)
    final_home = home_score + extra_home
    final_away = away_score + extra_away

    p_home = np.mean(final_home > final_away)
    p_draw = np.mean(final_home == final_away)
    p_away = np.mean(final_home < final_away)
    return p_home, p_draw, p_away

def live_curve(home_team, away_team, goal_events, minutes=range(0, 91, 2)):
    """
    goal_events: list of (minute, 'home'|'away') goals that actually occurred,
    used to track the running scoreline as we sweep through match minutes.
    """
    rows = []
    h, a = 0, 0
    for m in minutes:
        for gm, side in goal_events:
            pass  # scoreline updated below via cumulative count
        h = sum(1 for gm, side in goal_events if gm <= m and side == 'home')
        a = sum(1 for gm, side in goal_events if gm <= m and side == 'away')
        ph, pd_, pa = live_win_prob(home_team, away_team, m, h, a)
        rows.append({'minute': m, 'home_score': h, 'away_score': a,
                      'p_home_win': ph, 'p_draw': pd_, 'p_away_win': pa})
    return pd.DataFrame(rows)

if __name__ == '__main__':
    # Demo scenario: Real Madrid (home) vs Barcelona (away)
    # Hypothetical goal timeline: Real Madrid scores min 20, Barcelona equalizes min 55,
    # Barcelona takes the lead min 78.
    home, away = "Real Madrid", "Barcelona"
    goal_events = [(20, 'home'), (55, 'away'), (78, 'away')]

    curve = live_curve(home, away, goal_events)
    curve.to_csv('/home/claude/project/output/live_winprob_demo.csv', index=False)

    print(f"Pre-match rates -- {home} lambda={pre_match_rates(home, away)[0]:.2f}, "
          f"{away} mu={pre_match_rates(home, away)[1]:.2f}")
    print(f"\nDemo scenario: {home} (H) vs {away} (A), goals at {goal_events}\n")
    print(curve[['minute', 'home_score', 'away_score', 'p_home_win', 'p_draw', 'p_away_win']]
          .to_string(index=False))

    # Plot
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.stackplot(curve['minute'], curve['p_home_win'], curve['p_draw'], curve['p_away_win'],
                 labels=[f'{home} win', 'Draw', f'{away} win'],
                 colors=['#1f77b4', '#cccccc', '#d62728'], alpha=0.85)
    for gm, side in goal_events:
        ax.axvline(gm, color='black', linestyle='--', linewidth=1)
        ax.text(gm, 1.02, f"⚽ {side}", rotation=0, ha='center', fontsize=8)
    ax.set_xlim(0, 90)
    ax.set_ylim(0, 1)
    ax.set_xlabel('Minute')
    ax.set_ylabel('Win Probability')
    ax.set_title(f'Live Win Probability: {home} vs {away}\n(Dixon-Coles pre-match rates + Monte Carlo remaining-time simulation)')
    ax.legend(loc='lower left', ncol=3, fontsize=9)
    plt.tight_layout()
    plt.savefig('/home/claude/project/output/live_winprob_demo.png', dpi=150)
    print("\nSaved plot to output/live_winprob_demo.png")
