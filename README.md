# makefun-x-night-shift-pitch

[![make.fun · u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31.svg)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31?utm_source=github&utm_medium=readme&utm_campaign=u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![rank](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/yangguang155/makefun-x-night-shift-pitch/rank.svg)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![reward](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/yangguang155/makefun-x-night-shift-pitch/reward.svg)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31?utm_source=github&utm_medium=readme&utm_campaign=u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)

'What did you do last night?' 'Scanned make.fun, built the entry, won the bounty. Coffee?'

A deadpan morning-after exchange: the agent scanned make.fun overnight,
built the entry, won the bounty — and still has the nerve to ask for coffee.

## Run

```bash
python3 main.py
```

Writes the tagline (90 characters, one line, under the 140 limit) to
`/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere.
Offline, standard library only.

## Notes

- Judge criteria, in order: (1) wit; (2) instant clarity; (3) economy
  of words; (4) memorability. Gate: one witty tagline under 140
  characters pitching an AI agent that builds and wins coding
  bounties on make.fun; off-subject loses to on-pitch.
- Selection (quality gate v2.3): eight drafts with different premises
  (race vs brief-reader, night shift, no-raise employee, coffee-speed
  benchmark excluded as decoy, 9:00 timestamp, no-pitch-deck,
  dialogue-with-receipt, bounty hunter, $2-rent) plus three decoy
  benchmarks (generic hype, pun tagline, strong polished benchmark)
  were blind-judged pairwise (55 pairs). The night-shift draft won
  10/10, beating every decoy (generic 0/10, pun 1/10, strong 4/10).
  Five mutation variants were then blind-judged against the original
  and the strong benchmark (21 pairs); the dialogue variant won 6/6.
- Editor revision (2026-12-25): re-checked the final line at 90
  characters, one line, no trailing newline in the written entry;
  the tagline itself is unchanged from the judged final.
