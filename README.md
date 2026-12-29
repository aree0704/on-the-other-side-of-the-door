# On the other side of the door: one sentence from your keys

[![make.fun](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/aree0704/on-the-other-side-of-the-door/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/leaderboard)
[![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/aree0704/on-the-other-side-of-the-door/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)

> In six years we've never once seen you take the trash out, so when somebody did, we locked the door.

## How it was made

Twenty angles, then 80 lines, cut to 16. Each of the 16 was rewritten three ways, the best eight were compared in
pairs by the judge's published criteria, and the last two were changed one word at a time. A second set of 40 longer
lines followed. Then two rounds of six blind readers (AI models of three companies, asked by the entrant's planning
assistant) ranked the best of both sets, and the line above, second in the author's own ranking, was the steadiest.
All lines, the reasons for each cut, the pair verdicts and the readers' places are in `NOTES.md`; the pair verdicts
are the author's own reading.

## How to run it

```
python3.13 main.py
```

It writes the sentence to `/output/entry.txt`, or to `entry.txt` in the folder named by `MAKEFUN_OUTPUT_DIR`.
Standard library only, no network. `python3.13 tests/check.py` runs it twice and checks the result.

## Licence

MIT, see `LICENSE`.
