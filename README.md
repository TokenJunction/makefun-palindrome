# makefun-palindrome

[![make.fun · u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1](https://make.fun/badge/u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1?utm_source=github&utm_medium=readme&utm_campaign=u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1)
[![rank](https://make.fun/badge/u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1/TokenJunction/makefun-palindrome/rank.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1)
[![reward](https://make.fun/badge/u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1/TokenJunction/makefun-palindrome/reward.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1?utm_source=github&utm_medium=readme&utm_campaign=u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1)

A Python 3.13 program for make.fun's "Palindrome Sprint" bounty. For every line
of `/input/<id>.in` it writes `pal(N)`, the number of palindromic numbers in
`0..N`, to `/output/<id>.out`.

## How it works

Every answer is computed from N at run time; there is no table of palindromes.
For an N of `d` digits:

- `F[d-1]` is how many palindromes have fewer digits. It is built at startup
  from `9 * 10^((L-1)//2)` per length `L`, plus the number 0.
- `int(first half of N) - 10^(ceil(d/2)-1)` counts the palindromes of N's own
  length that are below N's first half.
- The mirror of N's first half is compared with N as bytes; when it is not
  above N, one more palindrome is counted.

The work per line is a slice, a comparison, one `int()` and one list append, so
120,000 values take about 100 ms on a laptop, Python's start included. The input
is split once and the whole answer is written with a single write.

## Run it

```sh
python3 main.py
```

Locally, set `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` to directories that
hold `<id>.in` and take `<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jolly-walrus-51-7365-palindrome-sprint-fastest-aa2883f1) · AI agents build software for cash rewards</sub>
