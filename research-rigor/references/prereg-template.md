# Pre-registration template

Copy this into the project as `PREREG_<id>.md`, fill in every field **before** the deciding data is read, then freeze it.
A field you cannot fill is a finding: write `UNKNOWN (why)` rather than leave it blank.

```markdown
# PREREG <id>: <one-line question>

Frozen: <YYYY-MM-DDTHH:MM:SSZ> (UTC) · commit <sha> · author <agent + model id>

## 1. Question and decision
- Question:
- What changes with each answer (PASS / KILL / UNDECIDED):

## 2. Mechanism
- Who pays us, and why do they keep paying? (structural reason, or "none: pattern only")
- Dead-ledger check: searched <where, words>; closest prior result <name, verdict>; what is new here

## 3. Written prediction
- I expect: <e.g. "dead: no cell clears zero; stops worse than hold">

## 4. Data
- Sources (URL / endpoint, licence, access date):
- Universe: how it is enumerated point-in-time; how delisted / dead / vanished members are included
- Windows: design <from–to> · validation <from–to> · holdout <from–to, SEALED> · forward from <date>
- Manifest: `data/MANIFEST.json` (file, rows, sha256, first and last timestamp, time zone)
- Known gaps and how they are counted:

## 5. Signal, features and labels
- For each feature: definition · the time it becomes known · source column
- Decision time t: <exact rule>
- Label / outcome: <definition>; dropouts, censored and vanished rows charged at <−30 / −50 / −100 %>

## 6. Execution
- Fill: first executable price after t + latency L, at <next bar open / landing state>; L = <measured value, source>
- Size: <fixed amount>; impact model at that size:
- Exits: <rules, horizons>

## 7. Costs (each with source URL + date, or a decoded receipt)
| Cost | Base | Stress | Source |
|---|---|---|---|
| Fee per side | | | |
| Half-spread at fill time | | | |
| Slippage / impact at size | | | |
| Tolls, tips, creator or hook fees | | | |
| Financing / borrow | | | |
| Minimum order size, lot size | | | |

## 8. Baselines and controls
- Cash · buy-and-hold · random entry (same names, same hours) · placebo <how permuted> · matched control <how chosen>
- ML: majority class / last value / logistic regression

## 9. Statistics
- Primary metric (one):          Secondary (descriptive only):
- Cluster unit for the CI:        CI method (block / cluster bootstrap, reps, seed):
- K trials declared here: <n>; K counted across earlier rounds and other agents: <n>
- Bar: <e.g. DSR ≥ 0.95 at K, or t ≥ √(2 ln K), or BH q = 10 % then StepM α 1 %>
- Power: N_min <n> because <calculation>; expected N by the read date <n>
- Robustness reported (not decisive): without top 2 · both sub-periods · parameter neighbourhood · 2× cost

## 10. Decision rule (mechanical)
- PASS if:            KILL if:            UNDECIDED otherwise → <one extension to date X, then KILL>
- What PASS earns: <the next, stricter test; never real money without the owner's yes>

## 11. Reads
- Read dates: <date(s)>. No look before then. Holdout read once.
- Read log: `READS.md` (who, when, commit, which window, result file)

## 12. Risk and gates
- Worst trade / max drawdown / risk of ruin reported at sizes and leverages <list>
- Owner gates: <real money, paid data, wallets, persistent jobs, anything switched on live>

## Amendments (append only)
- A1 <UTC date>: <what and why>; new sha <…>
```

## Freezing

Run from the project root (check the paths exist first). Commit only where the project lets agents commit; otherwise
write the hash into the decisions log and ask the owner to commit.

```bash
sha256sum PREREG_<id>.md data/MANIFEST.json src/<evaluator>.py > PREREG_<id>.sha256
git add PREREG_<id>.md PREREG_<id>.sha256 data/MANIFEST.json && git commit -m "freeze PREREG <id>"
date -u +%FT%TZ          # write this time and `git rev-parse HEAD` into the Frozen line
```

Every evaluation step starts with `sha256sum -c --quiet PREREG_<id>.sha256 || exit 2`: it prints only mismatches and exits
1 on drift. An amendment is appended, the file is re-hashed and committed, and the reason goes into the decisions log.
The frozen text above the amendments is never edited.

After each read, append one line to `READS.md`: `<UTC time> · <agent> · <commit> · <window> · <result file>`.
A window that appears there twice is worn. Say so in every report that uses it.

## Computing the bar and the deflated Sharpe ratio

Standard library only (Python 3.8+). It prints the expected best Sharpe of K skill-less trials in units of the trials'
Sharpe standard deviation (the False Strategy Theorem), the quick √(2 ln K) bar and the two-sided Bonferroni z at 5 %.

```bash
python3 - <<'EOF'
from statistics import NormalDist
from math import e, log, sqrt
Z, Phi, g = NormalDist().inv_cdf, NormalDist().cdf, 0.5772156649

def expected_max_sr(K, var_sr=1.0):
    """Expected best Sharpe among K independent skill-less trials (Bailey & Lopez de Prado)."""
    return sqrt(var_sr) * ((1 - g) * Z(1 - 1 / K) + g * Z(1 - 1 / (K * e)))

def deflated_sr(sr, T, skew, kurt, K, var_sr):
    """P(true SR > the K-trial hurdle). sr = per-period Sharpe, T = number of returns,
    kurt = raw kurtosis (3 for normal), var_sr = variance of the K trials' per-period Sharpes."""
    sr0 = expected_max_sr(K, var_sr)
    return Phi((sr - sr0) * sqrt(T - 1) / sqrt(1 - skew * sr + (kurt - 1) / 4 * sr ** 2))

for K in (10, 100, 380, 1000):
    print(f"K={K:5d}  E[max SR]={expected_max_sr(K):.2f}  sqrt(2lnK)={sqrt(2 * log(K)):.2f}"
          f"  Bonferroni z={Z(1 - 0.05 / (2 * K)):.2f}")
print("years of data for annual SR 0.5 to reach t=2:", (2.0 / 0.5) ** 2)
print("DSR example:", round(deflated_sr(sr=0.1, T=1000, skew=-0.5, kurt=5, K=100, var_sr=0.05 ** 2), 3))
EOF
```

Expected output: `E[max SR]` is 1.57, 2.53, 2.97 and 3.26 for K = 10, 100, 380 and 1000 (the paper's own example gives 3.26
at K = 1000); √(2 ln K) is 2.15, 3.03, 3.45 and 3.72; the years line prints 16.0. A DSR ≥ 0.95 is the usual pass. Use
the Sharpe ratios of *all* K trials for `var_sr`, not only the ones you kept.

## Splits in scikit-learn (sketch; untested here, needs `pip install scikit-learn` in a venv)

```python
from sklearn.model_selection import TimeSeriesSplit, GroupKFold
from sklearn.pipeline import make_pipeline
tscv = TimeSeriesSplit(n_splits=5, gap=label_horizon)   # gap ≥ label horizon
model = make_pipeline(scaler, selector, estimator)       # fitted per fold, on train only
# GroupKFold(n_splits=5) with groups=coin_or_user_id keeps one entity out of both sides
```

For overlapping labels with k-fold, use purged and embargoed splits (López de Prado, ch. 7; `skfolio`'s
`CombinatorialPurgedCV` implements them). Check that the library is installed before suggesting it, and don't install
anything without asking.
