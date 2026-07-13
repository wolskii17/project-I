"""
Step 6: Fit the Dixon-Coles model (Dixon & Coles, 1997) -- the landmark statistical
model for football match prediction. Extends the independent-Poisson (Maher 1982)
model with:
  (a) team-specific attack/defense strength parameters
  (b) home-advantage parameter
  (c) a low-score correlation correction (rho) for 0-0, 1-0, 0-1, 1-1 scorelines

Fit via maximum likelihood on La Liga 2015/16 (380 matches, full season).
"""
import pandas as pd
import numpy as np
from scipy.optimize import minimize
from scipy.stats import poisson

df = pd.read_csv('/home/claude/project/data/laliga_results.csv')
df = df[df['season'] == '2015/2016'].reset_index(drop=True)

teams = sorted(set(df['home_team']) | set(df['away_team']))
n_teams = len(teams)
team_idx = {t: i for i, t in enumerate(teams)}

def tau(x, y, lam, mu, rho):
    """Dixon-Coles low-score correction factor."""
    if x == 0 and y == 0:
        return 1 - lam * mu * rho
    elif x == 0 and y == 1:
        return 1 + lam * rho
    elif x == 1 and y == 0:
        return 1 + mu * rho
    elif x == 1 and y == 1:
        return 1 - rho
    else:
        return 1.0

def neg_log_likelihood(params):
    attack = params[:n_teams]
    defense = params[n_teams:2 * n_teams]
    home_adv, rho = params[-2], params[-1]

    ll = 0.0
    for _, row in df.iterrows():
        i, j = team_idx[row['home_team']], team_idx[row['away_team']]
        lam = np.exp(attack[i] - defense[j] + home_adv)   # home expected goals
        mu = np.exp(attack[j] - defense[i])                # away expected goals
        x, y = int(row['home_score']), int(row['away_score'])
        t = tau(x, y, lam, mu, rho)
        t = max(t, 1e-10)
        ll += np.log(t) + poisson.logpmf(x, lam) + poisson.logpmf(y, mu)
    return -ll

# Init params: attack=0, defense=0, home_adv=0.2, rho=-0.05 ; constrain mean(attack)=0
x0 = np.concatenate([np.zeros(n_teams), np.zeros(n_teams), [0.2, -0.05]])

def constraint_attack_sum(params):
    return np.sum(params[:n_teams])  # sum of attack params = 0 (identifiability)

res = minimize(neg_log_likelihood, x0, method='SLSQP',
                constraints=[{'type': 'eq', 'fun': constraint_attack_sum}],
                options={'maxiter': 300, 'ftol': 1e-6})

attack = res.x[:n_teams]
defense = res.x[n_teams:2 * n_teams]
home_adv, rho = res.x[-2], res.x[-1]

params_df = pd.DataFrame({'team': teams, 'attack': attack, 'defense': defense})
params_df = params_df.sort_values('attack', ascending=False)
params_df.to_csv('/home/claude/project/output/dixon_coles_params.csv', index=False)

import json
with open('/home/claude/project/output/dixon_coles_global.json', 'w') as f:
    json.dump({'home_adv': float(home_adv), 'rho': float(rho),
               'converged': bool(res.success), 'nll': float(res.fun)}, f, indent=2)

print(f"Converged: {res.success}  |  home_adv={home_adv:.3f}  rho={rho:.4f}  NLL={res.fun:.1f}")
print("\nTop 8 attack strengths:")
print(params_df.head(8).to_string(index=False))
print("\nBottom 8 attack strengths:")
print(params_df.tail(8).to_string(index=False))
