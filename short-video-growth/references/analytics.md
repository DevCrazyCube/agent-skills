# Reading the numbers

How to read YouTube Studio and Instagram insights, what a bad number points at, and the owner's own benchmarks.
Definitions marked **Platform** were read on the platforms' help pages on 2026-12-10 (see `sources.md`).

## Before you read anything

- **Wait long enough.** Shorts and reels: about 24 h; some take off later (owner data: a what-if Short went from
  356 to 1,228 views overnight, a day after posting). Long videos: 2-7 days. YouTube itself says not to judge CTR
  right after upload and that new videos, or videos under 100 views, swing widely.
- **Say the sample.** "63 % stayed (1.0K views, 2.5 h old)" is a finding; "63 %" alone is not.
- **Rates, not counts.** Views depend on how far the feed pushed it; rates say why it pushed or stopped.
- **Public views changed definition on 2026-08-24** (secondary press, YouTube Community post): every format now
  counts a view from the first frame. Engaged views (Shorts: past the opening seconds, no loops) still exist in
  Analytics and are what YPP counts. Never compare view counts across that date.

## YouTube Shorts

Studio: Content → the Short → Analytics. The engagement tab (`studio.youtube.com/video/<id>/analytics/tab-engagement/period-default`)
shows how many viewers stayed or swiped. The Dutch UI says "Bleef kijken" and "Weggeswipet".

| Metric (Platform definition) | What a low number points at |
|---|---|
| **Stayed to watch**: share of times viewers stayed past the first seconds | Frame 0, the on-screen title, the first spoken words. Not the middle. |
| **Average percentage viewed** (of viewers who stayed) | The middle: escalation, payoff too late, a dead stretch. Over 100 % means rewatches (secondary). |
| **Average view duration** (of viewers who stayed) | Same as above, in seconds; compare with the length. |
| Subscribers per 1,000 views | The channel's promise: does one Short make someone want the next? |
| Traffic source: Shorts feed share | Below most of the views = the feed is not testing it; check stayed-to-watch first. |

**Owner benchmarks (Dec 2026, two channels, small samples):**

| Stayed to watch | What happened | Examples |
|---|---|---|
| 8-17 % | Died at 10-20 views | abstract premise ("their goddess was a cobra"); frame 0 did not show the title's promise |
| 20-33 % | Pushed for a few hours, then stopped (68-650 views) | letterboxed v1 layout (22-24 %, stopped after ~4 h); real-person biographies |
| 50-58 % | Kept going (166-1.3K views) | a calm opening (standing by a door) 51 %; a skunk named and shown at once 57 % |
| 62-66 % | The best: about 0.7-1.4K views within a day | absurd physical premise about YOU (pool of mercury, Nutella, everything smells) |

Viewers who stayed on the weak v1 Shorts still watched about 60 %: a low stay rate with a good percentage viewed
means the opening is the whole problem.

## YouTube long videos

Studio: the video → Analytics → Reach and Engagement; Advanced mode for tables across videos.

| Metric (Platform definition) | Read it with | What it points at |
|---|---|---|
| **Impressions**: thumbnails shown on YouTube | Traffic source | Low = YouTube is not testing the video; the premise or early CTR did not earn it |
| **Impressions CTR**: how often a shown thumbnail led to a watch | Impressions, source | Half of all channels and videos sit at 2-10 %. Home and suggested lower it; channel pages raise it |
| **Average view duration / percentage** | Length, CTR | High CTR + low duration = the package promised what the video did not deliver (YouTube calls this a clickbait pattern) |
| **Intro key moment**: share still watching at 30 s | The thumbnail | Low = the opening does not confirm the thumbnail |
| **Retention curve** vs "typical" (your last 10 videos of similar length) | Dips, spikes | See shapes below |

Key moments only appear on videos of 60 s or more with at least 100 views; data takes 1-2 days.

**Retention shapes (Platform):**
- **Flat** stretch: people watch that part start to finish. Keep it.
- **Gradual decline**: normal; the slope is the score. Steeper than typical = pacing.
- **Dip**: people skip or leave there. Watch that moment and cut or tighten it.
- **Spike**: people rewatch or share there; or it was unclear and they replayed it. Find out which.
- **Top moments late in the video**: move the strongest material earlier (YouTube's advice).

**Owner benchmark:** long episodes with 77-480 impressions and about 1 % CTR got 4-20 views, too few to read
retention or finish an A/B test. The episode in the new art and voice held its few viewers for 3:40-4:41 against
0:25-1:22 for the earlier ones: retention improved before clicks did.

## Instagram Reels

Insights on the reel (professional account).

| Metric | Read it as |
|---|---|
| **Skip rate** (Platform): share of views that skipped within the first 3 s | The opening. Replaced the older "view rate" in 2025. |
| **Average watch time** vs the reel's length | Where the payoff sits against when people leave. Owner data: ~7 s on 20-30 s reels; payoffs after that were never seen. |
| **Sends per reach** (shares by DM / reach) | Whether anyone found it worth sending. Reported as a top signal for non-follower reach (secondary). |
| Saves per reach | Useful or worth coming back to |
| Likes per reach | Weaker; matters more for followers than for new reach (secondary) |
| Share of views from non-followers | Whether it is being recommended at all |

Owner data: organic reels at about 7 s average watch, 0 saves, 0 shares, 0 follows; the reels were 23-28 s with
many beats, the app as the payoff (read as an ad) and "tag a friend" captions. Faceless student-life outliers on
the same topics were 7-14 s with one premise, one text line, the punchline as an event on screen, and a loop.

## What to change, by symptom

| Symptom | Change first | Not this |
|---|---|---|
| Low stayed-to-watch / high skip rate | Frame 0, on-screen title, first spoken line | The middle or the end |
| Good stay, low % viewed | Payoff earlier, escalate, cut the dead beat | The hook |
| Low impressions and low CTR (long) | Premise and thumbnail; A/B test once impressions allow | The edit |
| High CTR, low view duration | Make the first 30 s deliver the thumbnail, or make the thumbnail honest | More clickbait |
| Good views, 0 sends or saves | The truth or usefulness: is there anything worth sending? | The caption |
| Paid views, no organic | Stop paying; fix the opening first | A bigger budget |

## The report

Per post: title, age in hours, views, stayed-to-watch or skip rate, % viewed or average watch against length,
sends or subs per 1,000, traffic source share, and one decision. Save it in the project's memory so the next
agent compares against it instead of starting over.
