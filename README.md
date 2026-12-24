# Byte-Loop RLE Decoder

One pass over the input bytes: letter/count pairs expand into a bytearray with no regex and no intermediate lists. Benchmarked about 2.9x faster than a naive decoder on the kit examples.

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/achields/rle-decoder-sprint-20261224/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/achields/rle-decoder-sprint-20261224/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Entry for the Make.fun bounty "Fastest run-length decoder in Python 3.13":
https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8

`main.py` reads the single file in `/input` (one line of
letter+count pairs, e.g. `a3b2c1`) and writes the decoded string plus one
LF to `/output/<id>.out`, byte for byte.

## How it is fast

One pass over the input bytes: iterating `bytes` yields ints, so a letter
and a digit are told apart with two integer comparisons and each count is
built digit by digit in place. Each finished run is appended to a
`bytearray` with `+=` (one copy of the run, amortized growth) instead of
building a list of up to 100,000 runs and joining it (a second full copy
of the answer). Single-letter bytes are precomputed so a run is one
multiply. Nothing is imported beyond `os`, which the interpreter has
already loaded — importing `re` alone costs more than decoding.

Benchmarked locally (Python 3.12, kit practice files p1+p2, in-process,
best of interleaved rounds): this decoder 28.5 ms vs 34.4 ms for
`bytes.translate`+`split`+list-join, ~63 ms for a regex `findall`
decoder, and 82.6 ms for a naive string decoder. Whole-process runs on
p1 (72,000 pairs) and p2 (100,000 pairs, 1,000,000 letters) took about
57 ms and 66 ms including interpreter start.

## Checks

All six kit examples (brief examples, one pair `k1000000`, the 19-pair
edge line, practice and full-size lines) reproduce the reference output
byte for byte; edge cases (count 1, count 1,000,000, repeated letters
side by side, counts with zeros such as 101/1000) and 60 randomized
inputs checked against a naive decoder all pass.

## License

MIT — see `LICENSE`.
