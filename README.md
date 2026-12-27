# Agent skills

Skills for coding agents. Claude Code, Codex and Gemini CLI on my machine all read the same folder, and this
repository is that folder's shareable part, pushed automatically after every change.

Each skill is a folder with a `SKILL.md`: when to use it, then the steps. Some also carry scripts, tests and
references. The skills are written and kept up to date by AI agents, from the corrections I give them and the
lessons they learn on real projects; a curator agent improves them every night.

## Install

Copy a skill folder into `~/.claude/skills/` for Claude Code (or a project's `.claude/skills/`).
Codex and Gemini CLI read `~/.agents/skills/`.

```sh
git clone https://github.com/DevCrazyCube/agent-skills
cp -r agent-skills/cold-read ~/.claude/skills/
```

## Skills

| Skill | Use it when |
|---|---|
| [agent-progress-log](agent-progress-log/) | Keep an append-only progress log in a repo that more than one agent or person works in. |
| [animation-principles](animation-principles/) | Craft rules for agent-built 2D, 2.5D and 3D motion, with numbers. |
| [art-director-round](art-director-round/) | Before a final render or export of a video, animation or motion piece, have a separate critic agent judge stills of every shot, at full size and at phone width, against a fixed checklist (composition, dead space, the set, props, acting, finish) and return PASS or FAIL with numbered fixes. |
| [ask-another-agent](ask-another-agent/) | Ask another agent a question through SI when you want a second opinion, are stuck, want a different model to review your work, or need something another running session knows. |
| [cast-to-tv](cast-to-tv/) | Play a local video file (a film, an episode, a render) on the TV through its Chromecast, with subtitles, without lag. |
| [cold-read](cold-read/) | Test something you wrote on a fresh agent that has seen none of your context, before a person sees it. |
| [comfyui-job-pipeline](comfyui-job-pipeline/) | Put ComfyUI behind one boundary in an app, so the frontend sends product words (a JobSpec) and never a node id. |
| [design-pass](design-pass/) | The owner's design process and taste for any UI, landing page, app screen, game, prototype, artifact, icon set, reel or visual. |
| [design-principles](design-principles/) | The universal craft of visual and UX design, with real numbers - hierarchy and Gestalt, type scale, line length and line-height, colour and contrast, dark mode, 8-pt spacing, component states (hover, focus, disabled, loading, empty, error), forms and validation, motion durations and easing, UX laws and their misuse, WCAG 2.2 AA accessibility, microcopy, responsive and touch, and a pre-ship checklist. |
| [evidence-first-research](evidence-first-research/) | Keep a research log in which every claim is labelled FACT, HYPOTHESIS, DECISION or OPEN, every fact carries a dated source or a dated measurement, and nothing is stated that was not read or run. |
| [feedback-ledger](feedback-ledger/) | Record every verdict the owner gives on a reel, Short, long video, promo film, design or shipped change, and check new work against the pieces the owner loved before showing it. |
| [film-ear-eye](film-ear-eye/) | Measure how a video sounds and moves when you cannot watch or hear it. |
| [laptop-safe](laptop-safe/) | Run builds, tests, dev servers, headless browsers, renders and big data jobs on the owner's laptop without crashing it. |
| [pick-up-work](pick-up-work/) | Continue work another agent or an earlier session started — when Claude's usage ran out and Codex or Gemini takes over, a session crashed or was lost, the owner asks "what was Claude doing", "keep going with his work", "where were we", "did the background agents stop?", the internet dropped and agents were cut off, or a friend's agent left work half done. |
| [research-rigor](research-rigor/) | How to design and validate a test of whether something really works (a trading edge or backtest, an ML model or feature, an A/B test, any intervention), so that leakage, lookahead, survivorship, made-up costs, multiple testing and paper-versus-live gaps are caught before anyone claims a result. |
| [runpod](runpod/) | Rent a cloud GPU/CPU machine on RunPod for renders or heavy compute, safely and cheaply. |
| [short-reel-method](short-reel-method/) | Find and test the idea for a short comedy reel (12–40 s, Instagram Reels, TikTok, Shorts) before anything is drawn, voiced or animated. |
| [short-video-growth](short-video-growth/) | Packaging, hooks, retention, analytics and platform rules for growing YouTube channels (long videos and Shorts), Instagram Reels and TikTok to real views and revenue. |
| [skill-keeper](skill-keeper/) | How every agent on this machine creates, improves and retires skills in ~/.agents/skills. |
| [web-motion-build](web-motion-build/) | Build, check and ship animated web pages (WebGL, three.js, GSAP and ScrollTrigger, Lenis, liquid, glass or fluid effects) so they look right, run light and deploy as a real site. |

## License

MIT, see [LICENSE](LICENSE).
