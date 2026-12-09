"""Palindrome Sprint — make.fun entry.

Reads /input/<id>.in and writes /output/<id>.out: pal(N) for every N, one per
line, where pal(N) counts the palindromic numbers in 0..N.
"""
import os

IN_DIR = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

# C[L] = how many L-digit palindromes there are (L >= 1, no leading zero),
# F[k] = how many palindromes have at most k digits (the number 0 included).
C = [0] * 14
F = [0] * 14
C[1] = 9
F[0] = 1
F[1] = 10
power = 1
for _L in range(2, 14):
    C[_L] = 9 * power
    F[_L] = F[_L - 1] + C[_L]
    if _L % 2 == 0:
        power *= 10

POW10 = [1]
for _k in range(1, 8):
    POW10.append(POW10[-1] * 10)


def main():
    name = os.listdir(IN_DIR)[0]
    with open(os.path.join(IN_DIR, name), "rb") as f:
        data = f.read()

    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()

    res = []
    append = res.append
    for s in lines:
        d = len(s)
        mid = (d + 1) >> 1
        half = s[:mid]
        n = F[d - 1] + int(half) - POW10[mid - 1]
        if half + half[:d - mid][::-1] <= s:
            n += 1
        append(str(n))

    with open(os.path.join(OUT_DIR, name[:-3] + ".out"), "wb") as f:
        f.write(b"\n".join([x.encode() for x in res]))
        f.write(b"\n")


main()
