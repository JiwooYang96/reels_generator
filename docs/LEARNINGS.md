# What works on @fivebeforemonday

_Updated 2026-12-01T03:11+00:00 by `scripts/reelanalyze.py` from Instagram insights. The daily task reads this before writing._

## Rules from our own data

- DO MORE: first frame = blank frame 0: score 66 vs 44 for the rest, 3-s hold 34% vs 34% (n=4 vs 11, medium confidence)
- DO MORE: kind = special: score 64 vs 47 for the rest, 3-s hold 28% vs 35% (n=3 vs 12, medium confidence)
- DO MORE: drawing style = hatch: score 56 vs 40 for the rest, 3-s hold 64% vs 23% (n=3 vs 8, medium confidence)
- AVOID: first frame = hook on frame 0: score 44 vs 66 for the rest, 3-s hold 34% vs 34% (n=11 vs 4, medium confidence)
- AVOID: hook family = contradiction: score 33 vs 54 for the rest, 3-s hold 33% vs 34% (n=3 vs 12, medium confidence)
- AVOID: end card = save: score 44 vs 62 for the rest, 3-s hold 37% vs 27% (n=10 vs 5, high confidence)
- AVOID: kind = daily: score 47 vs 64 for the rest, 3-s hold 35% vs 28% (n=12 vs 3, medium confidence)
- AVOID: structure = escalation -> rehook -> open loop: score 37 vs 53 for the rest, 3-s hold 8% vs 40% (n=3 vs 12, medium confidence)

## Notes

- Hook score barely predicts 3-second hold (rho 0.04); tighten the rubric toward what held.

## Next experiments (A/B as trial reels, see docs/LEARNING.md)

- Hook family 'stake' has fewer than 2 reels; A/B it against the current best.
- Hook family 'contrarian' has fewer than 2 reels; A/B it against the current best.
- Hook family 'versus' has fewer than 2 reels; A/B it against the current best.

## Reels, best first

| Grade | Reel | Views | 3-s hold | Avg watch | Shares/reach | Diagnosis |
| --- | --- | --- | --- | --- | --- | --- |
| B 74 | [special-2026-11-15-buffett](https://www.instagram.com/reel/Dfu-OfNFTHY/) | 128 | 45% | 7.6s (24%) | 0.0% | Watched but not shared: the payoff or the reason to send it is weak. |
| B 72 | [special-2026-11-15-wayne](https://www.instagram.com/reel/DfvC3bpiEao/) | 93 | 40% | 6.1s (20%) | 1.2% | Winner: high reach and shared. |
| B 64 | [2026-11-16](https://www.instagram.com/reel/Df0-19MCpd4/) | 3 | 33% | 33.9s (100%) | 0.0% | Watched but not shared: the payoff or the reason to send it is weak. |
| B 61 | [2026-11-27](https://www.instagram.com/reel/DgQz_aEhz_d/) | 2 | 100% | 5.9s (20%) | 0.0% | Held well but low reach: distribution (topic, cover, timing), not the hook. |
| B 60 | [2026-11-14b](https://www.instagram.com/reel/DfuyzhSCE0A/) | 115 | 32% | 6.9s (21%) | 0.0% | Watched but not shared: the payoff or the reason to send it is weak. |
| B 59 | [2026-11-14](https://www.instagram.com/reel/Dfut4Y9FHOz/) | 52 | 17% | 9.6s (27%) | 0.0% | HOOK problem: only 17% stayed past 3 s. Check the first frame, the cover and line 1. Watched but not shared: the payoff or the reason to send it is weak. |
| B 57 | [2026-11-17](https://www.instagram.com/reel/Df3L0vXj7bY/) | 4 | 100% | 5.5s (15%) | 0.0% | MIDDLE problem: hook held (100%) but the average viewer left at 5.5s, scene 2 (counter, 4-8s): "Anthropic's IPO prices tomorrow: up to $64.4 billion.". Held well but low reach: distribution (topic, cover, timing), not the hook. |
| B 56 | [2026-11-23](https://www.instagram.com/reel/DgGg55PiUvo/) | 2 | 50% | 5.4s (18%) | 0.0% | Held well but low reach: distribution (topic, cover, timing), not the hook. |
| C 51 | [2026-11-18](https://www.instagram.com/reel/Df5wpo8CpXc/) | 28 | 41% | 6.0s (15%) | 0.0% | MIDDLE problem: hook held (41%) but the average viewer left at 6.0s, scene 2 (priceSlam, 5-10s): "Anthropic's IPO priced at $83, above the $78 top.". |
| C 46 | [special-2026-11-16-netflix](https://www.instagram.com/reel/Dfza0XTnBBG/) | 6 | 0% | 6.5s (21%) | 0.0% | HOOK problem: only 0% stayed past 3 s. Check the first frame, the cover and line 1. Watched but not shared: the payoff or the reason to send it is weak. |
| C 45 | [2026-11-19](https://www.instagram.com/reel/Df8Uoc6j2Qn/) | 51 | 22% | 5.6s (17%) | 0.0% | HOOK problem: only 22% stayed past 3 s. Check the first frame, the cover and line 1. |
| C 40 | [2026-11-29](https://www.instagram.com/reel/DgV9lc3obzU/) | 20 | 26% | 3.5s (13%) | 0.0% | still settling (<48 h) MIDDLE problem: hook held (26%) but the average viewer left at 3.5s, scene 3 (grid100, 3-7s): "In August 1997, $150 million bought about 7% of Apple.". |
| D 39 | [2026-11-20](https://www.instagram.com/reel/Df-0gw_Ey0d/) | 10 | 25% | 3.9s (14%) | 0.0% | MIDDLE problem: hook held (25%) but the average viewer left at 3.9s, scene 3 (priceSlam, 3-6s): "It paid $12 billion for Mailchimp. Sold for $3.68 billion.". |
| D 39 | [2026-11-30](https://www.instagram.com/reel/DgYiZoqJXGH/) | 0 | 100% | 0.0s (0%) | - | still settling (<48 h) MIDDLE problem: hook held (100%) but the average viewer left at 0.0s, scene 1 (open.illustration, 0-1s): "Alphabet jumped seven percent.". Held well but low reach: distribution (topic, cover, timing), not the hook. |
| D 25 | [2026-11-25](https://www.instagram.com/reel/DgLqaZ6hPj9/) | 4 | 0% | 3.0s (10%) | 0.0% | HOOK problem: only 0% stayed past 3 s. Check the first frame, the cover and line 1. |
| D 24 | [2026-11-24](https://www.instagram.com/reel/DgJFm-SFTvb/) | 5 | 0% | 2.5s (9%) | 0.0% | HOOK problem: only 0% stayed past 3 s. Check the first frame, the cover and line 1. |
| D 18 | [2026-11-28](https://www.instagram.com/reel/DgTY0UcBY-m/) | 2 | 0% | 1.8s (7%) | 0.0% | HOOK problem: only 0% stayed past 3 s. Check the first frame, the cover and line 1. |
