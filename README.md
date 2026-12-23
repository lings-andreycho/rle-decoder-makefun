# rle-decoder-makefun

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/lings-andreycho/rle-decoder-makefun/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/lings-andreycho/rle-decoder-makefun/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Entry for the make.fun bounty
[Fastest Run-Length Decoder in Python 3.13](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8):
read one line of run-length pairs (lowercase letter + positive count, e.g.
`a3b2c1`) from stdin and write the decoded string (`aaabbc`) to stdout.
Standard library only, offline.

## Approach

No regex and no per-character Python loop — every step runs in C:

- **General path:** two `bytes.translate` + `split` passes separate the
  letters from the counts (digits → spaces leaves the letters, letters →
  spaces leaves the counts), then `map(operator.mul, letters, map(int,
  counts))` repeats each letter its count times and `b"".join` assembles
  the output.
- **Single-digit fast path:** when letters and counts strictly alternate
  (checked with C-level `isdigit`/`isalpha` on the strided slices), the
  counts are read straight from `data[1::2]` and translated to raw byte
  values, skipping the second split and all `int()` parsing. All-ones
  input decodes to `data[0::2]` directly.

Output is written with no trailing newline added. Verified against fixed
cases (`a3b2c1`, `z26`, `a1`, `a1000`, empty input, with/without trailing
newline) and 300 randomized inputs mixing single- and multi-digit counts.

## Benchmarks

In-process, best of 3, local Python 3.12 (entry targets 3.13):

| Input (200k pairs unless noted) | This entry | Regex `findall`+join | Manual scan |
| --- | ---: | ---: | ---: |
| count = 1 | 1.2 ms | 62.3 ms | 57.5 ms |
| count 1–9 | 19.3 ms | 73.9 ms | 67.7 ms |
| count 10–99 (10.9 MB out) | 65.1 ms | 114.8 ms | 114.0 ms |
| count = 1000, 2k pairs (2 MB out) | 2.4 ms | 2.5 ms | 3.4 ms |

## Run

```sh
echo a3b2c1 | python3 main.py
# aaabbc
```

## License

MIT — see [LICENSE](LICENSE).
