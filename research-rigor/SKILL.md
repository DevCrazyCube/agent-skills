---
name: research-rigor
description: How to design and validate a test of whether something really works (a trading edge or backtest, an ML model or feature, an A/B test, any intervention), so that leakage, lookahead, survivorship, made-up costs, multiple testing and paper-versus-live gaps are caught before anyone claims a result. Use when backtesting a strategy, when asked "does this edge work", "is this model better", "is this feature useful" or "did the change help", when writing a pre-registration or reading a holdout, before claiming or reporting any result, and when reviewing another agent's research.
---

# Research rigor

The owner's longest project was months of trading research by many agents (memecoins, US equities, a multi-asset
"factory", forward paper tests, on-chain ledgers). Verdict: **no validated profitable bot**; most "wins" died on leakage,
costs, lookahead or the frozen re-test. Each rule below is one of those deaths (cases in `references/traps.md`).
`evidence-first-research` labels and logs the claims; this skill designs the test so a claim is worth logging.

## 0. Before you design anything

- **Check the dead list.** `rg -il '<idea words>' ~/.agents/si/brain/memories` plus the repo's findings and decisions files.
  Don't re-run something already marked dead unless you bring a new mechanism or new data, and say which one.
- **Test the owner's actual rule, not a strawman.** If that rule loses money, measure it, say so once with the numbers, then
  help. A test of a different rule tells the owner nothing.

## 1. Write the test before the data (question, hypothesis, kill criteria)

1. **Question** in one sentence, plus what someone would do differently with each answer.
2. **Mechanism:** who loses money to you, and why they keep losing it. With no mechanism you are testing a pattern, and
   patterns on free price data all died here (see §10).
3. **Written prediction**, including "expected dead". It keeps you honest when the result arrives.
4. **Mechanical decision rule:** metric, threshold, cluster unit, N_min, read date, and the three outcomes **PASS / KILL /
   UNDECIDED** with what each one triggers. Below N_min the answer is UNDECIDED, never "early evidence".
   Write it in `references/prereg-template.md`.
5. **Power before data.** For a Sharpe ratio, years needed ≈ (t_bar / SR_annual)²: SR 0.5 at t = 2 needs 16 years, and
   trading more often does not shorten that. If the available data cannot decide, say so; don't run it as a test.

## 2. Pre-register and freeze

- Hash the spec, the data manifest and the code: `sha256sum PREREG.md data/MANIFEST.json src/*.py > PREREG.sha256`. Commit
  those files where agents may commit (else log the hash in the decisions file and ask); record the UTC time and commit.
- Every scoring step runs `sha256sum -c --quiet PREREG.sha256` first and refuses on a mismatch. A change is a dated
  amendment appended to the file with a new hash; the frozen text is never edited. Git is the anchor, not a local self-hash.
- Freeze before the deciding data exists or has been read (one test was frozen before its tape finished decoding).
- **The holdout is read once**, and the read is logged (who, when, which commit). A window read by an earlier round or by
  another agent is worn: say so in the report. Never re-run the holdout with changed rules.
- **Read on the declared date, not before.** Stopping because it looks good, or killing at n ≈ 15 against a one-week rule,
  is peeking. A/B tests: fix N in advance or use an always-valid sequential test; check units per arm match the plan.
- After changing code a running job uses, restart the process: a re-activated manifest over a stale process ran old code.

## 3. Split honestly (train / validation / holdout / forward)

| Set | Used for | Rule |
|---|---|---|
| Train (design) | fitting, choosing the sign and thresholds | everything exploratory happens here |
| Validation / CV inside train | picking the model, parameters, features | counts towards K (§7) |
| Holdout (sealed, out of sample) | one read of the frozen winner | untouched until a design gate passes |
| Forward / paper | data that did not exist at freeze | the only true out-of-sample |
| Small live | real fills | the owner's call (§11) |

- **Time series: never shuffle.** Walk forward (fit on the past, test the next block, roll on), e.g. scikit-learn
  `TimeSeriesSplit(n_splits=k, gap=h)` with `gap` ≥ the label horizon h.
- **Overlapping labels** (say a 24 h return stamped every hour): *purge* training rows whose label window overlaps the test
  window, and *embargo* rows just after the test block whenever training data follow it (k-fold, combinatorial purged CV).
- **Group leakage:** the same coin, wallet, user or patient in train and test; split by entity (`GroupKFold`).
- **Universe point-in-time:** members as they were known on each date, delisted and dead ones included.

## 4. Hunt every kind of leakage (each line is a test you can run)

- **Lookahead:** every input carries a timestamp ≤ the decision time. *Truncation test:* recompute at bar t with the data
  cut at t; the drift must be exactly 0. *Future-scramble test:* scramble everything after t; the decision must not change.
- **Fills you could not have had:** fill after signal + measured latency, at the next executable price (next bar's open,
  the pool state when your transaction lands), never at the signal's own print or close. *Delay test:* move the fill one
  bar or one session later. If the edge vanishes, it was never tradable.
- **Survivorship:** enumerate the universe from the source (exchange listings, the chain), dead names included; compare the
  outcome rate of kept and dropped rows. Never report resolved-only returns; charge dropouts −30 / −50 / −100 %.
- **Roster or universe lookahead:** a list picked knowing the outcome (today's leaderboard, today's index members, "coins
  that ran"). Random controls do not cure it. Freeze the list and test it prospectively.
- **Target leakage through features:** whole-lifetime columns, counts that include later events, preprocessing or feature
  selection fitted on all the data. Fit every step inside a `Pipeline` on train only. Ask of each column "could I have
  known this at decision time?"
- **Conditioning on the outcome:** filtering on "has ≥ 60 bars", "still listed" or "resolved" keeps the survivors (one such
  filter turned a fail into a clean pass).
- **Timestamps:** time zones (CET logged as UTC), timestamps sorted as strings, stale vendor stamps, snapshots taken before
  the close, block-time drift. Store UTC with the zone; compute epochs with timezone-aware tools.
- **Asynchronous anchors:** two legs priced at different instants manufacture mean reversion. Lag-1 autocorrelation of
  Δspread near −0.5 is bid-ask bounce, not edge. One tape, one instant.
- **Data defects:** duplicate rows (duplicated dividends carried one "edge"), joins that multiply rows, a sign flip that
  adds costs back (re-book the negated *signal* with cost, never negate net P&L), ledgers missing opening inventory
  (reconcile bought = sold + held before any P&L), API sort or paging that does not do what its name says.

## 5. Costs from the venue, not assumed

- List every cost: fee per side, half-spread at your fill time, slippage and impact at your size, tolls, tips, creator
  fees, financing or borrow, minimum order size, latency. Source each from the venue's docs and a decoded receipt or
  on-chain event, with URL and date. Read fees from the event at runtime where you can.
- Friction moves with the signal (you buy at the widest spread of a cascade or a launch): price it at that moment. Pin
  one cost per study plus a 2× stress; five different tolls across evaluators means no result.
- **Gross first:** if gross does not clear the bar (§7), no cost fix saves it; if gross clears and net does not, it is dead
  at that venue. Score excess return over cash: a lane scored on total return gets the risk-free rate for free.
- Check the venue is open to the owner's jurisdiction and account size, and that a demo API really exists (request the
  host: one documented futures demo had been retired).

## 6. Baselines and controls

Put every result next to **cash**, **buy-and-hold** of the same universe, **random entry** in the same names and hours
(momentum buys: −9.05 % against +0.63 % for a random minute), a **placebo** (same pipeline on permuted signals, size- and
exposure-matched; a calendar placebo for event-clocked ideas), **matched controls** chosen at first sight, and in ML the
**simplest model** (majority class, last value, logistic regression). If random re-pairing of controls gives the same
difference, it is selection, not cause. Check the placebo too: one "rotate the returns" null added a 12.8 % directional leg.

## 7. Count the trials (multiple testing, forking paths)

- **K = every variant scored on the data:** parameters, universes, filters, exits, horizons, sign choices, quick looks,
  earlier rounds and other agents' rounds. A choice made after seeing the data is a trial even if you ran it once.
- The bar rises with K. The best Sharpe of K skill-less trials is about σ_SR·[(1−γ)Φ⁻¹(1−1/K) + γΦ⁻¹(1−1/(Ke))]:
  2.53 σ at K = 100, 3.26 σ at K = 1000. Quick conservative bar: √(2 ln K). Use Bonferroni for a handful of tests,
  Benjamini-Hochberg FDR for screens, Romano-Wolf StepM or Hansen's SPA for correlated strategy families, a deflated Sharpe
  ratio ≥ 0.95 for the chosen one, t > 3 for a new factor. Code: `references/prereg-template.md`.
- Expect zeros. Most rounds here returned nothing, and that was correct: 3 formulas beat the bar by chance and all
  collapsed out of sample. Revived kills are selection-inflated upper bounds; only a forward test settles them.

## 8. Effect size with uncertainty

- Report the effect in units that matter (bp per trade net, %/yr, € at the real account size, accuracy points) with a
  95 % CI, mean **and** median, N and the number of clusters. A p-value is not the chance the edge is real, nor its size.
- Bootstrap over the unit that is dependent: block or stationary bootstrap for time series, cluster bootstrap by session,
  day, coin or creator. sd/√N over correlated trades overstates certainty (one arm swung 4 pp between adjacent sessions).
- **Concentration and fragility,** before you give a lean: without the top 2 winners; the share of P&L from the best days
  (8 days made 105 % of one book's); a parameter neighbourhood (a vol window of 20…180 gave −0.04…+1.27); both sub-periods.
- ML: several seeds and splits (data sampling, initialisation and hyperparameters all move scores); report the spread,
  compare paired across the same folds and seeds.
- Show label sensitivity: −33.9 % became about −10 % with another defensible label for coins that never traded again.

## 9. Data-path health (a green self-test proves nothing about the inputs)

- **Recency:** the newest row is inside the expected window. Read file ages, not status fields or dashboards:
  `stat -c '%y  %n' <ledger>; date -u +%FT%TZ`. A tracker "live" in memory had been dead for a month.
- **Coverage:** rows per feed against expected, gaps counted. **Representation:** every declared feed appears in the slice
  the consumer reads (truncating a merged, recency-sorted stream hid a whole feed). An empty but valid reply is a throttle.
- Make one live call before pinning a runner (stubbed fetchers hid a 403 that killed the first real run).
- When you fix an input fault, mark a **regime break** at the fix time and never pool rows from before and after.

## 10. Structural versus predictive wins

- Ask what produces the edge. The only survivors here were structural (a third party publishes the anchor, such as a NAV,
  and both legs are marked at the same instant). Every predictive price signal on free data died.
- **Loss avoidance is not edge:** a screen that cut unexitable buys from 35 % to 13 % still "creates no edge".
- **A high win rate is not positive EV** when losses take the whole stake. Measure the realised win size: a trailing stop
  capped winners at ~1.1R where the plan assumed 3R.

## 11. Paper versus live, and risk

- Paper with optimistic fills is a filter: a KILL is decisive, a PASS earns only a stricter causal test, never money.
- Live adds latency (the best coin rose 4.7× during a 20 s entry lag), your own price impact, stops that fill at the
  collapse bar instead of the stop price, venue limits and outages. A clean live ledger, even a small one, measures it all.
- Report risk with the return: worst trade, maximum drawdown, worst 5 %, losers per big winner, regret, risk of ruin at
  each leverage (one ladder: growth peaked near 3×; ruin was 54 % at 10× and 100 % at 50× and 200×).
- Size with fractional Kelly (at most half), only after a PASS: at full Kelly an edge overestimated 2× gives zero growth.
  Never martingale. Plain equal-risk weights beat fitted ones out of sample here.
- **Real money, paid data, wallets, persistent jobs and switching anything live are the owner's call.** Give the numbers
  and the open items, ask that one question on its own, and act only on an explicit yes.

## 12. Report honestly

Lead with the verdict and its number: **ALIVE / DEAD / UNDECIDED / NOT A CANDIDATE**, e.g. "DEAD: −10.99 bp per cluster
before costs on the design window (t −0.53, n 521); holdout left sealed". Then what it rests on (prereg hash, commit,
windows, read date), K, the checks *not* run, and what would change the verdict. No "promising" or "held up" without the
numbers and checks behind it. When wrong, retract loudly and append the fix. Label claims per `evidence-first-research`.

## Pre-claim checklist

- [ ] Prereg hashed before the data; `sha256sum -c` passed at the read; K written down
- [ ] Holdout read once and logged; no other round or agent wore it
- [ ] Every feature and fill causal: truncation drift 0, the fill delayed one bar still works
- [ ] Universe point-in-time and survivorship-complete; dropouts charged
- [ ] Costs sourced from the venue; net and 2× stress; excess over cash
- [ ] Beats cash, buy-and-hold, random entry and placebo
- [ ] Cluster CI; N ≥ N_min; without top 2; both halves; parameter neighbourhood
- [ ] Inputs recent, complete, every feed represented
- [ ] Hostile review by a fresh agent given the code, not your conclusion

## Reviewing another agent's research

Reproduce one headline number from the pinned commit; ask for K and the holdout read log; compare fill and signal times;
find where the universe came from; inspect the placebo; check input file ages. Cross-agent audits (roster lookahead,
"forward" entries from before the freeze, missing opening inventory, stale code) were the highest-yield step here.

## Course terms

| Coursework term | What it looks like here |
|---|---|
| Data leakage (target leakage, train-test contamination) | lookahead, leaky columns, preprocessing on all data |
| Overfitting, generalisation gap | design Sharpe 1.77 falling to 0.99 on the sealed holdout |
| Cross-validation | walk-forward, `TimeSeriesSplit(gap=)`, purged k-fold |
| Hypothesis test, p-value, power | the kill rule, the null distribution, N_min |
| Multiple comparisons | K trials, √(2 ln K), FDR, deflated Sharpe |
| Confidence interval, bootstrap | block and cluster bootstrap CIs |
| Selection, survivorship and collider bias | dropped dead coins, bar-count filters, leaderboards |
| Confounding, control group | matched controls, placebos, random entry |
| Distribution shift | regime breaks, edges that decay after publication |

## Files

`references/traps.md` (the owner's real failures by kind, with the fix and source memory), `references/prereg-template.md`
(template, freeze commands, multiple-testing bar and DSR code), `references/sources.md` (primary sources, access dates).
