"""Exact Kraft sums and canonical prefix construction; Python 3 standard library."""
from fractions import Fraction
from itertools import product

DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def validated(lengths, d):
    lengths = tuple(lengths)
    if type(d) is not int or not 2 <= d <= len(DIGITS):
        raise ValueError("alphabet size must be an integer in 2..36")
    if not lengths or any(type(n) is not int or not 1 <= n <= 64 for n in lengths):
        raise ValueError("provide positive integer lengths in 1..64")
    return lengths

def kraft(lengths, d=2):
    lengths = validated(lengths, d)
    return sum((Fraction(1, d**n) for n in lengths), Fraction(0))

def digits(value, width, d):
    out = []
    for _ in range(width):
        value, rem = divmod(value, d)
        out.append(DIGITS[rem])
    if value:
        raise ValueError("counter exceeds available width")
    return "".join(reversed(out))

def construct(lengths, d=2):
    lengths = validated(lengths, d)
    if kraft(lengths, d) > 1:
        raise ValueError("Kraft sum exceeds 1")
    order = sorted(range(len(lengths)), key=lambda i: (lengths[i], i))
    words = [""] * len(lengths)
    value = 0
    prev = lengths[order[0]]
    for j, i in enumerate(order):
        n = lengths[i]
        if j:
            value = (value + 1) * d**(n - prev)
        words[i] = digits(value, n, d)
        prev = n
    return tuple(words)

def is_prefix_free(words):
    return bool(words) and all(words) and all(
        not b.startswith(a) for i, a in enumerate(words)
        for j, b in enumerate(words) if i != j
    )

def main():
    cases = [
        ((2, 2, 3, 3), 2, Fraction(3, 4), ("00", "01", "100", "101")),
        ((1, 3, 3, 3), 2, Fraction(7, 8), ("0", "100", "101", "110")),
        ((1, 2, 2), 2, Fraction(1), ("0", "10", "11")),
        ((1, 1, 2, 2, 2), 3, Fraction(1), ("0", "1", "20", "21", "22")),
        ((3, 1, 3, 3), 2, Fraction(7, 8), ("100", "0", "101", "110")),
    ]
    for lengths, d, k, expected in cases:
        words = construct(lengths, d)
        assert kraft(lengths, d) == k and words == expected
        assert tuple(map(len, words)) == lengths and is_prefix_free(words)
        print(d, lengths, str(k), words)
    assert kraft((1, 2, 2)) == 1
    assert not is_prefix_free(("0", "01", "10"))
    assert "0" + "10" == "01" + "0"
    for lengths, d in [((1, 2, 2, 3), 2), ((), 2), ((0,), 2),
                       ((True,), 2), ((2.5,), 2), ((2,), 1)]:
        try:
            construct(lengths, d)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")
    tested = 0
    for d in (2, 3):
        for size in range(1, 5):
            for lengths in product(range(1, 5), repeat=size):
                if kraft(lengths, d) <= 1:
                    words = construct(lengths, d)
                    assert is_prefix_free(words)
                    assert tuple(map(len, words)) == lengths
                else:
                    try:
                        construct(lengths, d)
                    except ValueError:
                        pass
                    else:
                        raise AssertionError("infeasible lengths accepted")
                tested += 1
    print("All checks passed:", tested, "exhaustive small length cases")

if __name__ == "__main__":
    main()
