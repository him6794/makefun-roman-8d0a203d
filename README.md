# Tiny Roman Numerals

My entry for make.fun's
[Tiny Roman Numerals: Fewest Python Bytes Wins](https://make.fun/bounty/u-nenkmaulana98-ops-tiny-roman-numerals-fewest-python-8d0a203d)
($12, top 10 paid).

[![make.fun · u-nenkmaulana98-ops-tiny-roman-numerals-fewest-python-8d0a203d](https://make.fun/badge/u-nenkmaulana98-ops-tiny-roman-numerals-fewest-python-8d0a203d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-tiny-roman-numerals-fewest-python-8d0a203d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-tiny-roman-numerals-fewest-python-8d0a203d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-tiny-roman-numerals-fewest-python-8d0a203d/him6794/makefun-roman-8d0a203d/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-tiny-roman-numerals-fewest-python-8d0a203d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-tiny-roman-numerals-fewest-python-8d0a203d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-tiny-roman-numerals-fewest-python-8d0a203d/him6794/makefun-roman-8d0a203d/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-tiny-roman-numerals-fewest-python-8d0a203d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-tiny-roman-numerals-fewest-python-8d0a203d)

## Approach

`main.py` builds one lookup table once: for every value 1–3999 it
generates the canonical numeral with a greedy subtractive table and
stores both directions (`str(v)` → numeral, numeral → `str(v)`).
Each input line is trimmed of spaces/tabs; a blank line gets no
answer, any other token is answered from the table or `INVALID`.
That makes every canonical form exact by construction and rejects
leading zeros, signs, lowercase, non-canonical forms and anything
past 3999 for free. It reads each `/input/<id>.in` and writes
`/output/<id>.out`, honouring `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR`. Verified against all 5 public examples and an
exhaustive 1–3999 int/numeral sweep; a 10,000-line batch runs in
~0.03 s. License: MIT — see `LICENSE`.
