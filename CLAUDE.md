# reels_generator: run rules

The user gives a topic; you return a finished vertical news short (MP4) with sources. You do the research, hook, script and scene choices by writing a **plan file**. The code renders it. Do not hand-code new video files; if no scene fits, see "New scenes" below.

## Channel

- Account: **@fivebeforemonday** (`src/brand.ts`). Every scene shows the handle automatically; the last scene must be a follow CTA that names it (calendarCta's default CTA does). The plan check enforces this.
- **Informative over fast (Dec 10).** The user found the reels too fast-paced: "Hooking is important but
  prioritize being informative." A viewer should finish a reel understanding what happened, why, and what it means,
  not just having seen numbers fly by. So: a calm narrator (speed 1.1, was 1.38), a 0.6 s pause after every line so
  the screen can be read, one idea per scene explained in a full sentence (up to 15 words), a one-sentence hook that
  already says what happened, and 38-60 s reels. When a hook trick and clarity conflict, clarity wins. Never cut an
  explanation to make a reel shorter; cut a scene that only repeats a number instead.
- **Story first (Nov 24).** The user found the Nov 20-23 reels "meaningless": a run of numbers glued together with
  formula turns ("But the strangest part:", "Therefore...", "Your fund still got paid."). The pace was fine; the
  content wasn't. Every reel now tells ONE story a viewer could retell to a friend in one sentence: what happened,
  why, and what it means. Write that sentence first as the plan's `"story"` field (12-35 words), then make every
  scene a step of it, in the order you'd tell it out loud. If a scene doesn't move that sentence forward, cut it.
- **Numbers carry meaning.** The hook is still a big number, but every number after it says what it means in the
  same line: compared to what, since when, out of what ("$950 billion, the biggest one-day gain ever", not "Shares
  closed at a hundred sixty-five dollars."). At most one new number per scene. At least half the scenes after the
  opening show a number (not every one: explanation beats need room), and any video of 5+ scenes explains at least
  once (`causeChain`, `headline` or `timeline`). The plan check enforces both.
- Channel palette: `broadsheet` (the default; newspaper paper texture, Instrument Serif headlines, highlighter keywords, navy dark scenes, colour accents). Plans leave `palette` out. **Read `docs/STYLE.md` before planning or adding a scene**: it is the house style (colour meanings, type sizes, motion, sources) and every video must match it. Daily reels run 38-60 s (see "Daily reel"); one-off updates can be shorter.

## Setup (fresh session)

```bash
npm ci
sudo apt-get install -y fluidsynth fluid-soundfont-gm && pip install --break-system-packages mido   # music
mkdir -p ~/.claude/instagram && cp docs/voice.md ~/.claude/instagram/voice.md                    # ig-* skills
```
Versions are pinned (Remotion 4.0.540, zod 4.6.7, skills in `skills-lock.json`). Don't upgrade unless the user asks.

## Topic -> video

1. **Research.** WebSearch the topic's latest news (last 24-48 h). Open at least 2 pages with WebFetch; a snippet is not a source. **Find the real story first**: search the company by name in plain words ("why <company> stock fell today") and go with the reason the coverage gives: earnings or guidance, a deal, an analyst call, a product, regulation, rates or data, occasionally people news. Don't assume a kind of story. Name the concrete event in the hook rather than an abstraction. Check the news hit the market in the window you're covering. Pick one fresh, concrete number and a twist.
2. **Hook and script.** Most reels are won or lost here. `HOOKS.md` is the channel context, and its "Winning
   hooks in our niche" section (rewritten every Monday: `scripts/hookmine.py` collects the stock/finance reels that
   beat their accounts' normal views as frames + first-8-s transcripts, and the "Weekly hook analysis" Claude task
   reads them) shows what is working right now: adapt those formulas, never copy a line
   or a claim. The skills are in `.claude/skills` (see `VENDOR.md`).
   - **Hooks:** `hooksmith generate` for 3-5 complete hook systems from different families (number + stake,
     contradiction, belief break, versus flip, viewer callout). Upgrade each with the `viral-hooks` tactics
     (`references/hook-tactics.md`): a specific number, a power verb, the exact viewer, cut the first three words,
     a shaped curiosity gap. Since Dec 10 the hook is one clear sentence of up to 8 words that says what happened and,
     where it fits, why ("Nvidia added $950 billion as its CEO returned."); a second shot is optional and carries
     the story's twist or cause, not a generic viewer stake: "your fund" lines are allowed only when they say
     something true and specific, never as filler.
   - **Score:** `python3 .claude/skills/ig-reel/hookscore.py hooks.txt`. Keep 85+, then pick with `hooksmith audit`
     (35+/50). Honest only: the viewer stake must be true (index funds do hold the megacaps), no advice, no fake
     urgency, no number you can't source. (reelscore.py leaves hookscore's "say you" check out of the gate.)
   - **On-screen hook:** 3-6 words with the number, compressed from the voice, never the same words
     (`viral-instagram-reels` reels-hook): "−$1T in 30 days."
   - **The spine** (every reel, in order): hook (one clear sentence, optional second shot) -> lead (a second number, explained) -> THE WHY
     (the cause, by the third scene after the hook) -> what it changed or undid -> the catch (one real turn) ->
     what's next / payoff -> save card. Example (Nvidia, Nov 23): "Nvidia added $950 billion." / "The CEO who quit
     returned." / "Shares jumped 31%, the biggest one-day dollar gain ever." / "Shares had lost 28% in seven days
     after he resigned." / "On Monday the board voted unanimously to bring him back." / "Still, the stock closed 5%
     under where it was before he left." / ... / "The 31% rebound faces its first test: that filing, due
     December 4." (`tests/story-first-nvidia.json`). Each line follows from the one before; together they are the
     story sentence.
     - **Lead:** right after the hook, a new hard number with its meaning ("31%, its best day since 2003").
     - **The why, early:** viewers leave when they don't know why it happened. Say the cause plainly ("because",
       "after", "as") within the 3 scenes after the hook, attributed to the source.
     - **One real turn:** a "But / Yet / Still" line only where the facts actually turn (the stock is still below
       where it started; the deal cost more than it made). Never a formula turn: "But the strangest part:",
       "But the twist:", "Therefore", "Turns out" with no contradiction are refused as filler.
     - **CTA:** the save card (see the end card below): a one-screen recap worth a screenshot.
   - **Pace (Dec 10: informative over fast):** a calm newsreader (narration speed 1.1) and a 0.6 s pause after
     each line. One idea per scene, said in full: a cause-and-effect sentence of 10-15 words that tells the viewer
     what the number means, every story scene 6.6 s or shorter. Plain words: if a term needs explaining (10-Q,
     guidance, short seller, buyback), explain it in the same line or give it its own scene. 7-9 story scenes plus
     the end card make 38-60 s. Model: `tests/pace-informative-micron.json` (Dec 9's Micron story at the new pace).
   - **Payoff:** the last story scene echoes the hook's number or subject and closes its loop.
   - **Read it aloud test:** before scoring, read the voice lines alone in order. If a friend couldn't tell you
     what happened and why, rewrite. A high score never excuses a script that doesn't make sense.
   - **Gate:** `python3 scripts/reelscore.py plans/<id>.json` scores the HOOK (hookscore) and the SCRIPT (on-screen
     hook, story sentence, lead, the why early, numbers explained, one real turn, pace, no filler, payoff loop,
     numbers, length, one ask) out of 100. A reel is approved only
     when both are 85+; make.sh and GitHub refuse it otherwise. Report both scores with the reel. Don't reuse the
     hook family of the last entry in `runs/log.md`.
3. **Structure.** Pick one not used in the last 5 entries of `runs/log.md`: countdown, versus, myth vs fact, timeline, what-happens-next, single number, escalation -> rehook -> open loop. Spine: opening (number on screen within 1 s) -> lead (a new number, explained) -> the why -> what it changed -> one real turn -> payoff / what's next -> save card. Daily reels 38-60 s (calmer, more informative since Dec 10).
   **Build-up trial:** about once a week, try the build-up form instead of a new scene type every beat: a `chapters` card
   with the 3 beats appears after the lead (`unlocked: 0`) and comes back between bodies (`unlocked: 1`, then `2`), so
   one picture grows through the reel and the save card completes it. Set `"structure": "build-up (...)"` so the
   analyser can compare it.
   **Reasons must be reasons.** When the video promises "why" or "N reasons", each reason is a `causeChain` scene that states what caused what (cause → effect → effect on the stock), taken from the sources. A description of what happened ("down 25%", "fell 9%") is not a reason; put such numbers in the hook or a stat chip. Give every reason a `stat` (one big sourced number) and 2 short steps (about 5 words each) so it is readable in 4 s.
4. **Plan.** Write `plans/<id>.json` using scenes from `docs/SCENES.md` (see `plans/nvidia-week-nov6-broadsheet.json`). Leave `palette` at the channel default unless the user asks. Scene 1 is an `open.*` opening (rotate the opening type; `open.logo` for one-company stories). Add company logos per "Logos" below. Captions: max 2 lines of 24 chars, one boxed keyword (`key: true`), `br: true` for line 2, about 2.5 words per second. Every data scene gets a `source` ("Outlet, date").
5. **Make.** `scripts/make.sh plans/<id>.json`. It checks the plan (fix every problem it prints), builds the sound, renders `out/<id>.mp4` and `out/<id>-sheet.png`. About 1 minute.
6. **Look.** Read `out/<id>-sheet.png`. Check that nothing overlaps or is cut off and that the story reads in order. Adjust the plan and re-run if needed.
7. **Deliver.** Send the MP4 with a one-line-per-scene summary, caveats (single-source numbers, illustrative chart shapes, numbers that will go stale) and source links. Append a row to `runs/log.md`. Commit the plan and log on a branch and open a PR when the repo is attached.

## Daily reel (scheduled)

Every trading day after the New York close a scheduled task makes one reel about the day's hottest move:

1. Find the day's movers: search "stock market today" and the biggest big-tech movers (not chip stocks: they
   belong to @5beforemonday, see "Second account"), and confirm each
   closing move on Yahoo Finance or a major outlet.
   Then read `docs/LEARNINGS.md` (our own reels' results, updated daily): follow its DO MORE / AVOID rules, and
   if it lists a next experiment and the story is strong, make today an A/B trial-reel test (`docs/LEARNING.md`).
2. Pick the move with the biggest story (not just the biggest %), research it as in step 1 above, then hook
   and plan as usual. Length 38-60 s narrated, plan 42-56 s (the check allows 34-66), in this order (the spine): hook -> lead (a second number, explained) -> why it happened
   (the cause, early) -> what it changed -> one real turn where the facts turn -> what's next, with a date ->
   `endCard` (save card). Write the `story` sentence first. Use 1-2 drawings (see "Illustrations"):
   usually `open.illustration` as the hook (a metaphor for the story + the big number + the company logo pinned
   on) and/or one `illustration` beat. Do the hook and script pass in step 2
   above properly every day; only a reel that `reelscore.py` approves (85+/85+) goes out. Set `music` by the move's direction. Write the plan to `plans/daily/<date>.json` (date = the New York trading
   day) and give it:
   - `voice` on each scene: the narrator's line, a whole thought of up to 15 words, planned at about 2.4 words per
     second (the scene length is set from the narrated line). It carries the story; the caption stays the short on-screen version. Say numbers
     the way a newsreader would ("down eight point eight percent", "a hundred and ninety-two billion
     dollars"). See "Voice: hooking and trustworthy" below; the plan check enforces the limits.
   - `post.caption`: the Instagram caption. 2-3 lines, then "Get this week's five, free every Saturday ->
     link in bio.", 3-5 hashtags, a "Sources:" list, "Not investment advice." No links.
   - Last scene `endCard` (6 s, theme light, no caption), `variant: "save"`, with `title` (names the story, max
     32 chars, e.g. "Blockbuster's 3 mistakes") and `items` (2-4 recap lines, max 30 chars each, the story's beats
     with their numbers, in order). It is the screenshot: someone who saves it should have the whole story. Its
     `voice` is exactly `END_VOICE.save` from `src/scenes/endcard.tsx`. The newsletter ask is in the caption, on the
     line after the story: "Get this week's five, free every Saturday -> link in bio." On Wed/Fri make that caption
     line the paid one ("The full why, with charts, lands Sunday for members -> link in bio."). Never: "smash", "don't miss", "before it's too late", "guaranteed", made-up
     subscriber counts or deadlines.
3. `scripts/make.sh plans/daily/<date>.json` for a preview (it is silent here: the voice model runs on
   GitHub), read the sheet, fix until clean. GitHub refuses a plan that fails the check.
4. Commit the plan and the `runs/log.md` row straight to main and push. GitHub (`render-reel.yml`) then narrates it,
   mixes the sound, renders, and queues the reel in FiveBeforeMonday `reels/<date>.*`;
   `post-reel.yml` there posts it at 6:31pm New York time.
5. Wait for it: pull FiveBeforeMonday every minute for up to 20 minutes until `reels/<date>.mp4` appears,
   then send that MP4 and the caption to the user. If it doesn't appear, check the run
   (`gh run list -R JiwooYang96/reels_generator -w render-reel.yml`) and report what failed.
6. Write the day's note to FiveBeforeMonday `engine/data/daily/<date>.json` (format in that folder's README)
   and push it to main there, so the weekly issue leads with the right story.

## Second account: @5beforemonday (chips)

A second Instagram account covers **chips and semiconductors**: Nvidia, AMD, Broadcom, TSMC, Micron, Intel,
Qualcomm, Arm, ASML, Marvell, Applied Materials, Lam Research, SK Hynix, Samsung's chip arm and the AI
data-centre suppliers around them. @fivebeforemonday keeps the rest of big tech and **no longer covers chip
stocks**, so the two accounts never tell the same story (two near-identical reels each reached 2 accounts on
Nov 15; Instagram treats copies as unoriginal).

- Plans go in `plans/chips/<New York date>.json` with `"handle": "@5beforemonday"`. The render job queues them in
  FiveBeforeMonday `reels-chips/`, and post-reel.yml posts them with the `IG_ACCESS_TOKEN_2` secret.
- **Looks:** leave `palette` out. The account rotates terminal / gold / editorial / midnight / broadsheet by date
  (`src/brand.ts` ACCOUNTS, `scripts/variety.py palette()`), one each day, so the analyser can compare them
  fairly ("look" feature). Drawing style and narrator rotate as usual.
- Everything else is the same: the story-first spine, 85+/85+ gate, save card, sources, accuracy and illustration rules.
  The caption's ask is the same newsletter ("Get this week's five, free every Saturday -> link in bio.").
- Never post one account's reel, or a near-copy of it, on the other. Different stories, different days.
- `runs/log.md` rows for this account start with `chips:`.

## Scene length (hard rules)

Since Dec 10 (the user found reels too fast; "prioritize being informative") the limits give each line room:
- Opening (scene 1): at most **3.8 s** (8 words). Optional second hook shot (scene 2, `"hook": true`): at most
  **4 s** (8 words). Every other story beat: at most **6.6 s** (15 words). Each scene is its narrated line plus a
  0.6 s pause. `scripts/voice.py` speeds a clip that runs over by at most 8% (pitch kept; speeding up is what made
  reels feel rushed); past that `reelscore.py` prints HARD RULE and refuses the reel whatever its score. Fix it by
  splitting the beat in two scenes (keep the explanation), or by cutting words that don't inform.

## Frame 0 and variety

- **Frame 0 shows the hook.** Viewers skip before anything animates in, and a blank first frame looks like a
  video that hasn't started. `PlanVideo` plays the opening scene from 36 frames in (entrance done) with a slow
  push, and the opening caption is fully up at frame 0. `scripts/firstframe.py` (run by make.sh) refuses a reel
  whose frame 0 is nearly empty. Keep openings big: picture and number fill the space between caption and handle.
- **Variety** (`scripts/variety.py`, deterministic per reel id): the narrator rotates between af_heart (most
  days), af_bella and bf_emma; daily drawings rotate pencil / riso / hatch when a scene leaves `style` out;
  `open.illustration` alternates `layout` stack / flip. Set `narrator`, `style` or `layout` in a plan to pin one.
  The analyser records all three, so the learnings show which works.

## Learning from results

`docs/LEARNING.md`: each posted reel is graded daily on Instagram's numbers (3-second hold for the hook, average
watch time for the middle, shares and saves for the payoff) and the patterns go to `docs/LEARNINGS.md`, which the
daily task reads. `reelscore.py` prints `LEARNED:` lines when a plan repeats what our data says to avoid. Retention
graph screenshots from the user are saved with `scripts/reelanalyze.py retention ...`. Hook A/B tests run as trial reels.

## Sound

- **Narration** (`scripts/voice.py`): one clip per scene from its `voice` line, read by Kokoro (open-source,
  Apache-2.0, free, runs on GitHub's CPU) or Chatterbox (MIT, more expressive). Repo variables pick it:
  `VOICE_ENGINE` (`kokoro` / `chatterbox`), `VOICE_NAME` for Kokoro (channel voice `af_heart`, picked by ear; it now rotates with af_bella and bf_emma, see "Frame 0 and variety"; `VOICE_FIXED=1` keeps VOICE_NAME every day),
  `VOICE_EXAGGERATION` / `VOICE_CFG` for Chatterbox. `.github/workflows/voice-samples.yml` renders the
  candidates side by side. `VOICE_ENGINE=omnivoice` switches to OmniVoice voice design (its official weights
  are non-commercial, so not for this channel as-is); `elevenlabs` uses the paid API if a key is set.
  Speed 1.1 (calm newsreader; lowered from 1.38 on Dec 10 when the user found the reels too fast). Each clip is
  compressed, lifted ~5 dB and limited so the narrator sits clearly over the music, which plays at 60% under
  narration. Each scene lasts its line plus a 0.6 s pause to read the screen. Local renders are silent previews.
- **Music** (`scripts/music.py`): original music composed per reel to its cuts and played with the
  FluidR3 GM soundfont (MIT), so nothing to license or get flagged (96-102 BPM since Dec 10, calmer under the
  slower narrator): a hit under the hook, a newsroom pulse
  through the story, one bar of drop at the middle (an attention reset), and a resolve on the end card. It
  ducks about 6 dB under the narrator (louder bed since Nov 14). Plan field `music`: `tense` (stock fell, default), `lift` (rose),
  `neutral`, or `none`.
- **Effects** (`scripts/sfxsynth.py`, our own, in `public/sfx/lib`): a news sting on the first frame, paper
  whooshes on cuts and one paper rip on the middle cut, boom + stamp on number reveals, typewriter ticks on
  counters, a falling tone on bad-news hooks, and a low news underscore that drops under the voice. Scenes
  trigger them through their events; nothing to do in the plan.

### Voice: hooking and trustworthy

- The hook is **one clear sentence that already informs** (Dec 10): what happened, with the number on screen at
  frame 0, and the cause when it fits, **max 8 words** ("Micron jumped 11%, no longer banned from buybacks.",
  "Nvidia added $950 billion as its CEO returned."). Hooking still matters, so keep the number up front and the
  picture big, but a viewer who leaves after 3 s should still know what happened. A second hook shot (scene 2,
  `"hook": true`, max 8 words) is optional, for a real twist on a new visual. Then the lead. "You/your" is fine in the hook when
  it names the viewer's real stake ("If you own an index fund..."), never as advice.
- Then plain newsreader sentences: what happened, why (from the sources), what's next. No questions to the
  viewer, no "guys", no hype ("insane", "skyrocket", "to the moon", "must buy"; the check blocks
  these), no advice or predictions.
- Attribute anything that isn't a market price: "Reuters reports...", "according to the company".
- End on the dated next event and the follow line.

## Illustrations

Hand-drawn-look clippings: `scripts/illustrate.py` draws the scene's `subject` with FLUX.1 [schnell] on
Cloudflare Workers AI (free tier; secrets `CF_ACCOUNT_ID`, `CF_API_TOKEN` on GitHub, with `CF_ACCOUNT_ID_2` / `CF_API_TOKEN_2` as the backup account when the first is out of quota) and `scripts/tornpaper.py`
tears it out like a magazine clipping. Scenes: `open.illustration` (hook) and `illustration` (story beat).
Styles: `pencil` (house, weekdays), `riso` (bold two-colour, weekend specials), `hatch` (engraving, history).
Locally there is no key, so previews show a placeholder sheet; GitHub draws the real one.

- `subject` = a thing, place, scene or metaphor in plain words ("a tall stack of gold coins toppling over",
  "an empty leather executive chair pushed back from a desk", "a small paper boat tilting on rough waves").
- Never a real person, face, name, logo or text; the check refuses them. Portraits only come from the user as files.
- Avoid signs, screens, labels, newspapers and documents: the model invents fake text on them.
- Describe what you want; never write "no X" (FLUX has no negative prompt and tends to draw what you name).
- Weekday reels 1-2 drawings, weekend specials 3-5. Numbers and charts stay in our data scenes.

## Accuracy

- Every on-screen number comes from a page actually opened, and its scene shows the source.
- Say what a number is: "street price", "reported", "at Monday's close". `lineMove` shapes are illustrative and say so on screen.
- Sensitive stories (investigations, lawsuits, people news): only what outlets report, allegations attributed ("US officials suspect..."), no speculation or judgement, no images of the people involved.
- Politics: neutral wording, no realistic depictions of real politicians, no invented quotes. Outlet names as plain text, never logos.

## Logos

The channel covers stock news, and company logos are the hook. 472 logos (448 S&P 500 + popular extras) live in `public/logos/`, by ticker; `public/logos/manifest.json` lists them.

- **Where:** open with `open.logo` (`ticker`) when the story is about one company. Add `logo` (a ticker) to scoreboard rows, versus sides, barRank/compareBars bars, stampList rows, counter and priceSlam whenever a company is named. Up to 6 logos per scene.
- **Only the companies the story is actually about.** A logo identifies the company; never use one as decoration, for a company that is merely related, or to suggest a company endorses the channel.
- **Never alter a logo** (no recolouring, cropping, stretching, effects on the mark itself). The `Logo` component already places it on the right tile.
- **No logo for news outlets, politicians or parties.** Outlet names stay plain text.
- **Missing ticker?** `scripts/make.sh` fails with the fix. Run `python3 scripts/logos.py add TICKER` (fetches from nvstly/icons). If nvstly doesn't have it, drop the `logo` field; never draw or invent a logo.
- **Ticker != company name.** Use the share class people know (GOOGL for Alphabet, META, BRK.B has no logo). `logoName(ticker)` gives the company name from the manifest.

## Look

- No particle "glitter", sparkles or confetti: they read as AI-made. Impacts use the camera punch, shake and thin rings in `src/fx.tsx`.
- Palettes live in `src/theme.ts` (`broadsheet` default, plus `gold`, `terminal`, `editorial`, `midnight`); a plan picks one with `"palette"`. Big numbers and headlines spread `...HEAVY` (serif in broadsheet, heavy Inter otherwise) instead of `fontWeight: 900`. Fonts are bundled in `public/fonts` and loaded by `src/fonts.ts`; paper textures in `public/textures` come from Paper Shaders (Apache-2.0, `PaperStill` composition). Every colour in scenes comes from the palette tokens (`T`, `mix()`), never hard-coded, so palettes stay switchable. Logo tiles stay neutral white/black in every palette.

## Variety

Brand stays fixed (`src/theme.ts`, one palette for the channel). Rotate structure, hook family, opening type and the main data scene; nothing repeats within the last 5 log entries.

## New scenes

If no scene fits, add one to `src/scenes/` following the existing pattern (zod schema + component + events + summary), register it in `src/scenes/registry.ts`, run `npx tsx scripts/catalog.ts`, test it in a plan under `tests/`, and tell the user. Port techniques from `vendor/rve-templates` (MIT) where useful.

## Remotion rules

All motion comes from `useCurrentFrame()` + `interpolate`/`spring`; CSS animations don't render. Use `random(seed)` from remotion, never `Math.random()`. No emoji (no emoji font in the cloud workspace). Keep key content inside x 90-950 px, y 180-1500 px (`SAFE` in `src/theme.ts`).
