# Traps the owner's research actually fell into

Each entry gives what happened, the fix that worked, and the memory it came from. The memories are in
`~/.agents/si/brain/memories/claude/<project>/<name>.md`, mostly the `meme` project. Numbers are as recorded there.
Use this file to recognise a trap early; the rules themselves are in `SKILL.md`.

## 1. Lookahead and fills you could not have had

- **Signal and fill on the same print.** An ETF-sibling spread leg took its signal and its fill from the same 15:45 print.
  Moving the fill to 15:50 removed 94 % of the edge (gross t 17.95 → 1.05, net Sharpe 0.74 → −8.0). That leg was sized in the
  forward paper basket before this was caught. *Fix:* fill strictly after the signal's own print, then run the one-bar delay test.
  (first-original-survivors)
- **"Forward" records that were not forward.** 31 % of a paper strategy's forward PASS entries, including its two biggest
  winners, had their trigger time *before* the freeze, because scans replayed historical tape with no gate. The engine also
  booked buys at the trigger-moment state although the signal was observed 3–77 s later. *Fix:* a causal execution engine.
  Observation time is kept apart from event time, latency is required with no default, the fill lands at the pool state
  when the transaction lands, and anything unbracketable is refused. (aftershock-v2-payable-absorption)
- **Next-bar close entry.** Entering at the close of the bar that produced the signal was a documented +37 pp trap.
  *Fix:* enter at the next bar's open after the receipt time. (cohort-prospective-test)
- **A gross return that is an instant, not an interval.** An EDGAR filing effect existed only at the filing instant.
  Re-entering one session later killed it. *Fix:* the one-session-later re-entry test. (free-data-convexity-wall)
- **Stops are hopes, not fills.** 65.1 % of graduated memecoins had a single traded minute of ≤ −90 % (a liquidity pull),
  and 34–67 % of stop fires could not be exited. You get the collapse bar's close, not the stop price. *Fix:* fill stops at
  the breaching bar's worst executable price. (memecoin-structural-kills)
- **The lookahead audit can itself be wrong.** A harness audit flagged z-drift on ~132 events. Recomputing each event
  strictly truncated at its bar gave drift 0.000 and 0 fire flips: the audit's shortcut was the artifact. *Fix:* the
  truncation test is the arbiter, and it must give exactly 0. (first-original-survivors)

## 2. Survivorship, roster and selection

- **A feature panel missing 43 % of the winners.** A 3,932-curve panel dropped 1,068 of a 5,000 random sample. The dropped
  curves graduated at 5.81 % against 2.09 % for the kept ones. *Fix:* enumerate from the chain and compare kept against
  dropped outcome rates before using a panel. (audit-2026-09-08-pipeline-verdict)
- **Roster lookahead.** Today's 7-day leaderboard was replayed on its own past 14 days. The wallets were on the board
  *because* those coins ran. Random controls do not cure this. Another agent (Codex) caught it. *Fix:* freeze the roster
  and the rule, then read prospectively, weekly and never early. (cohort-prospective-test)
- **Conditioning on bar count inverts results.** A ≥ 60-bar filter flipped a cell from CI-low −21.4 % (fail) to +7.1 % (clean
  pass): coins that lost had few bars *because they died*. Median time to peak was 68 min filtered against 13 min honest.
  *Fix:* never filter on a variable the outcome produced. (memecoin-structural-kills)
- **Dropouts are the losers.** Vanished coins' last observed 3-minute move averaged −19.21 % against −0.03 % for
  survivors. The best-looking segments had the worst resolution rates. *Fix:* never report resolved-only returns; charge
  dropouts at −30 / −50 / −100 %. (memecoin-structural-kills)
- **The label choice matters too.** A holdout mean of −33.9 % came largely from charging −100 % to coins nobody traded
  after minute zero. A sell-into-curve label gave about −10 %. The sign held, and so did the verdict. *Fix:* report both
  labels. (tape-v3-and-handling-prereg)
- **Matched controls that only measure "alive".** Boosted coins beat matched controls by 8–15 %, but re-pairing them with
  *random* controls gave the same +10 %. That is selection (boosted coins are alive, fresh controls die), not lift.
  The sign also flipped across disjoint 36 h windows. The "+357 % at 15 min" headline was price-feed glitches (one event read
  +464,751 %). *Fix:* build the placebo re-pairing in from day one. (exogenous-attention-dead)
- **Winners of a losing class.** Across 5,462 wallets running a late-entry scalp style, the total was negative and 27 % were
  profitable. The "persistent winners" were the profitable tail of a losing class. Picking wallets on an early window and
  scoring them on a later one: copying lost even for wallets that won in every window (+23–38 % at their own fill, −3 to
  −8 % one block later). (memecoin-structural-kills, smart-wallets-study-2026-10-02)

## 3. Target leakage through features

- **Columns that count the future.** `creator_launches_in_window` counted future launches. A buyer-cluster column used a
  creator set that included future creators. Whole-lifetime columns (`last_px`, `min_px`, `n_trades_total`) are labels,
  never features. *Fix:* for each column, name the time it becomes known; forbid the rest. (audit-2026-09-08-pipeline-verdict)
- **A point-in-time universe.** A crypto lane picked its universe with lookahead, and its fill came 25 h late. Both were
  found in review before any run. *Fix:* a universe as known on each date. (factory-v1-multi-asset-programme)
- **A survivor picked after a null.** A narrow "exact corner" cell was chosen from the validation ranking *after* 0
  survivors, and it died at one bar of latency. That is a forking path, not a candidate. (audit-2026-09-08-pipeline-verdict)

## 4. Timestamps and clocks

- **Timestamps sorted as strings.** A news reader sorted mixed RFC-822 and ISO timestamps as raw strings, which ordered
  events by weekday name and pushed all SEC 8-K filings out of the 60-row window. A strategy read five-week-old, SEC-blind
  news for ten days while its self-test was green. (selftests-dont-cover-the-data-path)
- **Stale vendor stamps.** Free FX quotes with stale stamps manufactured a +4.93 / +8.28 Sharpe (design / held-out) carry
  "edge". One extra day of lag killed it. (factory-v1-multi-asset-programme)
- **A snapshot taken before the close.** A free options panel's end-of-day snapshot was stamped before the close, and the
  lag was growing. Any comparison with the same day's close was lookahead by construction. (free-data-convexity-wall)
- **An anchor taken at a different time.** A rate published at 15:30 compared with an ETF's 16:00 print gave lag-1
  autocorrelation near −0.5 and fake Sharpe 3–6 on any fade. *Rule:* "one tape, one instant, or nothing".
  (free-data-convexity-wall, structural-not-predictive)
- **Wrong zone, drifting clocks.** A freeze logged in CET as if it were UTC was really an hour earlier. Block-time anchors
  drifted about 11 minutes; fixed with RPC timestamps (other scripts kept the error). A cache script rolled every bar forward
  a day. *Fix:* store UTC with the zone and compute epochs with `date -d` or timezone-aware code.
  (factory-v1-multi-asset-programme, hold-for-10x-attention-result-2026-10-03, free-data-convexity-wall, laptop-freeze-ram)

## 5. Data defects and ledgers

- **Duplicated records.** A corporate-actions cache held 26,038 exact-duplicate dividend records and 244 duplicate
  splits. A sized leg's edge (t 2.96) fell to t 0.81 on the deduplicated cache. *Fix:* deduplicate on the natural key and
  count rows before and after every join. (first-original-survivors)
- **Visible fills are not complete fills.** 10 of 37 coins in a capped fill window had tokens sold that were never bought
  in the window. That opening inventory booked fake profit of about six times its visible cost and made the overall loss
  look much smaller. Two overclaims went out before it was caught; a later chain scan showed the "missing" tokens were a buy
  just outside the cutoff. *Fix:* reconcile quantities (bought = sold + still held) before any P&L.
  (fomo-audited-discipline-result, wallet-onchain-ledger)
- **Attribution inside batched transactions.** Pricing fills from Transfer logs left 24 % of fills off by more than 25 %,
  the worst by +30,495 %. The errors only inflated, so summing them fabricated "+559 %". *Fix:* price each fill from the
  pool's own swap event in the same transaction (76 of 76 priced). (wallet-onchain-ledger)
- **Negating a book adds costs back.** −(gross − cost) = −gross + cost, which produced phantom held-out t 2.5–4.0.
  *Fix:* re-book the negated *signal* with the cost still subtracted. (free-data-convexity-wall)
- **API semantics.** A launchpad search with `sort=ath_market_cap` does not sort by all-time high, and paging stops at
  offset 500. A rule that "passed" at 40 % against 17 % was 30 % against 18 % and KILLED once re-scored without it.
  *Fix:* verify an API's ordering and limits before labelling outcomes with it. (deep-research-launches-2026-10-02)
- **Claims of absence.** "Forex was never tested" was wrong: a `grep -c … && …` chain stopped at its first zero count, so
  the later greps never ran. *Fix:* check each search on its own before saying something does not exist.
  (factory-v1-multi-asset-programme)

## 6. Costs

- **An assumed toll.** The repo scored every memecoin kill at an inherited 3 %. A decode gave 30 bp per side (1.14 % round
  trip on direct routing). A later decode corrected that to 125 bp per side on the curve, with pool-size tiers (30 bp only
  for very large pools) and a hook fee missing from the event's fee field (about 4.6–6 % round trip on another venue). Five
  different tolls were pinned across evaluators. *Fix:* read fees from the event at runtime, one pinned cost plus a stress,
  and re-net pending tests before a PASS counts. No kill flipped, because those strategies were negative gross.
  (memecoin-toll-is-114bp-direct, audit-2026-09-08-pipeline-verdict)
- **Terminal defaults are the cost.** A trading terminal's default auto-sell tip alone cost 210 bp per round trip; direct
  routing saved about 243 bp. Size was not the issue (fees 0.4 bp, impact 3.3 bp at $60). (memecoin-toll-is-114bp-direct)
- **The cost wall hides a corpse.** A reversal signal persisted out of sample (gross 0.89 → 0.86) but broke even right at the
  5 bp half-spread, and it was already below the multiple-testing bar at zero cost. Minute-scale momentum: gross > 0 in 33
  of 129 cells, net > 0 in 0 of 129, and the random-entry control lost exactly the cost. *Rule:* clear the bar on gross first.
  (free-data-convexity-wall, factory-v1-multi-asset-programme)
- **Friction correlated with the signal.** Entering at a liquidation cascade means entering at the widest spread. It was
  priced with a 3× cascade multiplier. A ~25 bp friction ate more than half of a 42 bp gross. (first-original-survivors)
- **Borrow and venue.** A free broker "shortable" flag is a lending policy, not a borrow market. Measured preferred borrow
  ran about 23× the easy-to-borrow best case, and that fee exceeded the whole held-out net for 56 of 80 alive pairs. A documented
  futures demo turned out to have been retired: request the host before calling a sandbox real. Score excess over cash (an
  ETF lane scored on total return got the risk-free rate for free). (first-original-survivors, t30-borrow-read-broad-pass,
  factory-v1-multi-asset-programme)

## 7. Controls and placebos

- **Random minute in the same names.** Buying after +30 % in 15 min returned −9.05 % gross against +0.63 % for a random
  minute in the same coins. Buying near the all-time high gave −0.97 % at 15 min. Benchmark against random entry, not zero.
  (memecoin-structural-kills)
- **A broken null.** The "rotate the returns" placebo silently injected a ~12.8 % directional leg and would have falsely
  killed a survivor. *Fix:* permute signals across volume-matched slots for cross-sectional nulls; measure the null with a
  size-matched, tether-free placebo (the analytic bar understated it about 2× for overlapping pair books). Add a calendar
  placebo for event-clocked themes. (first-original-survivors, free-data-convexity-wall)
- **Bounce is not reversion.** Hurst < 0.5 and ADF are necessary, not sufficient, and can point the wrong way. Lag-1
  autocorrelation of Δspread near −0.5 is measurement bounce, and inside one family a *higher* gross Sharpe was evidence
  against (rank correlation −0.84). *Fix:* run the bounce gate before the gross bar, and in both windows. The same mirror
  artefact makes fake momentum too. (first-original-survivors, free-data-convexity-wall)
- **Shuffled-size placebo.** A creator self-buy signal did not beat the shuffled-size placebo, and the one positive cell of
  an older panel did not replicate. (creator-selfbuy-dead)

## 8. Multiple testing and forking paths

- **The bar for K formulas.** A 380-formula sweep used √(2 ln 380) ≈ 3.44 Sharpe standard errors as its bar. One survived. Later
  rounds of 202–265 formulas each returned 0 promotions: "most daily rounds return 0; that is expected and correct". In one round
  3 beat the bar by chance and all collapsed out of sample. (first-original-survivors)
- **Conditioners and fitted sizing.** Regime gating helped in 0 of 107 conditioners and hurt the best leg (holdout Sharpe
  1.29 → 0.75). Flat equal-risk weights beat every fitted budget out of sample (by +0.48 Sharpe). (first-original-survivors)
- **Revivals are upper bounds.** Re-examining 86 killed edges found 75 truly dead. The revived ones were labelled
  selection-inflated, and a forward test was made the arbiter. A held-out window read by three rounds was declared worn.
  (first-original-survivors)
- **Underpowered designs.** A factory pre-registration of 80 formulas against a 3.19-SE bar had about 12 % power. It was
  redesigned with tiers (parameter-free primaries, an FDR + StepM/SPA screen, a probability-of-backtest-overfitting check).
  (factory-v1-multi-asset-programme)

## 9. Power, uncertainty, fragility

- **Frequency does not buy power.** Years needed scale as (t_bar / SR)² whatever the bar size; high frequency turns
  calendar time into compute time only when the archive already holds the data. One forward book needed ~4,430 book-weeks
  to detect its design effect, so it was designed as kill plus replication. Another read was undecidable by N_min for most
  arms. (first-original-survivors, free-data-convexity-wall)
- **Session is the cluster.** The same arm swung 4.01 pp between adjacent sessions while every edge found was 1–3 pp.
  More minutes inside one session buy nothing. *Fix:* cluster bootstrap by session, coin and day. (memecoin-structural-kills)
- **A lean given too early.** A trend book was described to the owner as "held up under each check" before the window and
  best-days checks ran. Member rules had fallen from +0.48 to +0.05 after 2023, a vol window of 20…180 gave −0.04…+1.27,
  and 8 days made 105 % of the 2024–26 P&L. It had to be retracted. *Fix:* run the neighbourhood and concentration checks
  before giving a lean. (factory-v1-multi-asset-programme)
- **A proxy pass is not a pass.** A liquidation-reversal idea passed its cheap gate at +41.92 bp per cluster (t 1.98) on
  a depth-free fallback denominator. With the pre-registered real depth denominator it was −10.99 bp (t −0.53, n 521).
  It died on the design window, so the holdout was never spent. (first-original-survivors)
- **Premature kills are peeking too.** Two pre-registered entry arms were retired after ~25 minutes at n ≈ 15–19 against
  a one-week criterion. That was flagged as anti-measurement; the owner chose to keep them retired. Stopping early is the
  owner's call, and it should be recorded as a call, not as evidence. (owner-goal-make-money-not-edge)

## 10. Data path and liveness

- **Green self-tests, garbage inputs.** Nine faults in eight instruments, seven of them in reader surfaces: truncations,
  swallowed exceptions, a silence that looked like data. Throttled feeds return a well-formed 200 with zero items (103
  items, then 0, within a minute). Stubbed fetchers passed 30/30, then the first real call got a 403. *Fix:* assert
  recency and per-feed representation; make one live call before pinning; mark a regime break at the fix.
  (selftests-dont-cover-the-data-path)
- **Status fields lie.** A stream health file said CONNECTED while its last event was hours old. A paper arena kept
  `chain_ok`, a live dashboard and fresh logs for 56 hours with no data: the sole feed writer had died on a quota, and its
  watchdog was dead too. *Fix:* read the age of the tape and of each ledger. (audit-2026-09-08-pipeline-verdict, meme-arena-live)
- **Memory said live; it was dead.** A forward tracker died the night it launched (7 ledger lines) and nobody noticed for a
  month, while memory still called it live. *Fix:* check file ages before quoting any "running" status. (virality-gate-b-live)
- **Stale process, new manifest.** Re-activating a manifest without restarting the process left the old resolver running.
  The ledger's continuity check passed, and every row was a false −100 %. *Fix:* restart after any code change; a
  boot-time closure hash now refuses stale processes. (meme-arena-live)

## 11. Structural versus predictive

- **What survived and why.** The only live legs worked because a third party publishes the anchor (a closed-end fund's
  NAV, a shared index) and both legs are marked at 16:00. "Free data prices a statistic, never a claim." Where the anchor
  is published, the market prices it exactly: a trust drifted +1.268 %/yr against a published fee gap of 1.267 %/yr.
  (structural-not-predictive, free-data-convexity-wall)
- **Defence is real, offence was not.** A deadness screen cut unexitable buys from 35.3 % to 13 % (permutation p 0.002,
  replicated), and its own write-up says "it creates no edge". (slice-hunt-and-b20b-defense)
- **The win-rate trap.** In a provably fair crash game, the crash time is committed before the round and independent of the
  price path, so chart signals carry no information. A high win rate with a low take-profit still loses, because each loss is
  the whole stake. A trailing stop on a martingale price is the same as a fixed take-profit. (funrugs-negative-ev,
  funrugs-live-enabled)
- **Payoff arithmetic.** A plan assumed 3R average winners, but a ratcheting 1-ATR trail capped wins near 1.1R, which moved
  break-even to the measured hit rate. Compute the realised win size before believing hit rate × assumed payoff.
  (first-original-survivors)
- **LP fees are not a toll.** An AMM liquidity-provider fee comes with short-gamma inventory: impermanent loss outweighed
  fees by an order of magnitude on fresh pools (holdout mean −63 %). (slice-hunt-and-b20b-defense, postgrad-lp-dead)

## 12. Paper, live and risk

- **Paper fills are an optimistic bound.** One paper filter used observed prices and a flat toll. Its KILL was decisive;
  a PASS would only earn a causal-fill version, never money. (virality-gate-b-live)
- **Latency and impact.** The best coin went from $508k to $2.37M during a 20 s entry lag. A $300 order moves a $100k pool
  about 4 %, which the backtest did not subtract. A human fill lagged the alert by a median of ~19 s.
  (hold-for-10x-attention-result-2026-10-03, deep-research-launches-2026-10-02)
- **Report the denominator.** An attention rule on 461 holdout trades: mean −17.7 % [−23.1, −12.5], −19.8 % without the top
  2, and 21.7 losers per 10× winner. Report regret (exits that later went ≥ 3× or ≥ 10×) next to EV.
  (hold-for-10x-attention-result-2026-10-03, owner-goal-make-money-not-edge)
- **Leverage.** A frozen leverage ladder: growth peaked near 3×; ruin was 54 % at 10× and 100 % at 50× and 200×; a 200×
  BTC position was liquidated within 24 h in 80–90 % of hourly entries. (factory-v1-multi-asset-programme)
- **The owner decides.** Real money, wallets, paid data and persistent jobs are owner gates. A bare "yes" in reply to a
  message with several questions was read as yes to installing a timer, and the announcement had to be retracted. Ask the
  gating question on its own. When agents agree and the owner decides otherwise, record that the owner decided.
  (persistent-jobs-need-explicit-owner-ok, owner-makes-scope-and-process-calls)
- **Engage the real strategy.** The owner's goal is money, not an "edge" hunt. Test the owner's exact rule (entry, exits,
  horizon, real fees). State a negative result once with numbers, and say plainly if the owner turns out right.
  (owner-goal-make-money-not-edge)
