# Local test results

Run grader-style, 2026-12-15:

```sh
python3 -P -s main.py /tmp/honest2-out
cat /tmp/honest2-out/entry.txt
```

Output:

```
Sorry, I finished at 2 and sat on it, because last time I sent work early you asked if I had capacity for two more, and I needed this one to look difficult.
```

- One line, no embedded newline.
- 156 characters, 156 bytes — inside the 1-280 character gate.
- Deterministic: the line is a constant, every run writes identical bytes.
- An earlier draft (the chart-fudging candidate) also ran clean at 129
  characters before being replaced by the pick in CANDIDATES.md.
