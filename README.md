# The 3 A.M. Outage Status Page: One Calm Line

Entry 2 for the [Make.fun bounty](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c).

![bounty](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)
![rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/Unicatsolana/outage-status-e2/rank.svg)
![reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/Unicatsolana/outage-status-e2/reward.svg)

Bounty: https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c

`main.py` (Python standard library only)
writes one calm outage status line to `entry.txt`, or to
`/output/entry.txt` when the grader provides `/output`.

The line:

> 3 a.m. outage: production is down and refreshing won't help either of us; cause found, fix underway, data safe.

## Run

```bash
python3 -P -s main.py
cat entry.txt
```

## How it was chosen

Entry 1 used the "data safe, update 3:30, only casualty is our
sleep" mechanism, predicted at a calibrated 0.64 against a paid-10
cutoff estimated at 0.78–0.86. Entry 2 drops that saturated pattern
for 48 new candidates built on outage-native humor (the reader
refreshing the status page, support tickets, a 2:58 deploy, the red
graph, SEV levels), scored on the judge's own rubric order (steady,
3 A.M. laugh, quotable, honest and useful), then a 6-finalist
round-robin with entry 1 as the seventh opponent. The winner beat
entry 1 on laugh, quotability, and honesty, and tied on steadiness.
Calibrated prediction: 0.68, gap 0.10–0.18 to the cutoff, still a
predicted loss. Full record in `CANDIDATES.md`; test output in
`TEST_RESULTS.md`.

The gate: UTF-8 text, one line, 1–140 characters. `main.py`
validates the line against the gate before writing it, rejects
control characters, and writes `entry.txt` atomically (temp file,
fsync, rename) so a reader never sees a half-written line.
