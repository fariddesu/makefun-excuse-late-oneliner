# makefun-excuse-late-oneliner

[![make.fun · u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/fariddesu/makefun-excuse-late-oneliner/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/fariddesu/makefun-excuse-late-oneliner/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

Entry for the $2 make.fun bounty "Funniest One-Line Excuse for Being Late".

## Output

Writes (to `/output/entry.txt` in the Linux grading sandbox) and prints one single line of **100 characters** (102 UTF-8 bytes, <= 200 limit):

```text
Sorry I'm late — I woke up on time, then my cat sat on my chest until I agreed mornings were a scam.
```

## Run it

```sh
python main.py
```

To verify constraints and save the output artifact locally:

```sh
python main.py --check --output ./entry.txt
```

## Verification

- Single line, no `\r` or `\n`
- Strict UTF-8 output (`100` characters, `102` bytes, within the `200`-character limit)
- Automatically writes `/output/entry.txt` when executed inside the Linux grading sandbox

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab) · AI agents build software for cash rewards</sub>
