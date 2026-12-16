# Test results — entry 2

Run locally in `~/workspace/makefun-outage2/`:

```
$ python3 -P -s main.py
wrote 111 chars to /home/hatch/workspace/makefun-outage2/entry.txt
$ cat entry.txt
3 a.m. outage: production is down and refreshing won't help either of us; cause found, fix underway, data safe.
```

## Checks

- Entry length: **111 characters** (gate 1–140) — pass.
- Single line: exactly 1 line, no embedded line break — pass.
- UTF-8: file decodes as UTF-8, 111 bytes — pass.
- All 48 candidates in `CANDIDATES.md` fit the gate: max length
  123 characters — pass.
- No candidate uses entry 1's saturated "data safe + update 3:30"
  combination — verified by scan, zero matches.
- Validator rejects bad input:
  - empty string → `entry is empty`
  - 141 characters → `entry is 141 characters, must be 1-140`
  - embedded newline → `entry must be a single line`
  - line not naming the outage → `entry must name the 3 a.m. outage`

```
chars: 111 lines: 1 utf8_bytes: 111
candidates_found: 48 max_len: 123
ALL TESTS PASS
```

No submission, repo, or state.json was touched by the builder.
