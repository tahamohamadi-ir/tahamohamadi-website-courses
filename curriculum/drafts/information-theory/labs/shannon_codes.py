"""Shannon coding on finite rational positive support, Python 3."""
from fractions import Fraction as F
from itertools import product
from math import log2, prod
from kraft_codes import construct, kraft, is_prefix_free

def shannon(probabilities):
    p = tuple(F(x) for x in probabilities)
    if not p or any(x < 0 for x in p) or sum(p) != 1:
        raise ValueError("probabilities must be nonnegative and sum to one")
    support = tuple(i for i, x in enumerate(p) if x)
    positive = tuple(p[i] for i in support)
    lengths = []
    for x in positive:
        # Minimum l >= 1 with 2**l * numerator >= denominator.
        l = max(1, x.denominator.bit_length() - x.numerator.bit_length())
        if x.numerator << l < x.denominator:
            l += 1
        lengths.append(l)
    words = construct(lengths)
    h = sum(float(x) * (log2(x.denominator) - log2(x.numerator)) for x in positive)
    mean = sum((x * n for x, n in zip(positive, lengths)), F(0))
    return support, tuple(lengths), words, h, mean

def block(p, n):
    p = tuple(F(x) for x in p)
    if not p or any(x < 0 for x in p) or sum(p) != 1:
        raise ValueError("invalid distribution")
    if type(n) is not int or not 1 <= n <= 16 or len(p)**n > 4096:
        raise ValueError("block exceeds lab limit")
    return shannon(prod(xs) for xs in product(p, repeat=n))

def main():
    for p, expected in [
        ((F(1,2),F(1,4),F(1,4)), (1,2,2)),
        ((F(1,2),F(3,10),F(1,5)), (1,2,3)),
        ((F(3,4),F(1,4)), (1,2)),
        ((F(1),F(0)), (1,)),
        ((F(0),F(1,2),F(1,2)), (1,1)),
    ]:
        support, lengths, words, h, mean = shannon(p)
        assert lengths == expected and is_prefix_free(words)
        assert kraft(lengths) <= 1 and float(mean) >= h - 1e-12
        if len(support) > 1:
            assert float(mean) < h + 1
        print(p, lengths, words, round(h, 6), mean)
    p = (F(3,4),F(1,4))
    _, lengths, _, h, mean = block(p, 2)
    assert lengths == (1,3,3,4) and mean == F(31,16)
    tested = 0
    for total in range(2, 65):
        for a in range(1, total):
            p = (F(a,total), F(total-a,total))
            _, lengths, words, h, mean = shannon(p)
            for x, l in zip(p, lengths):
                assert F(1,2**l) <= x < F(1,2**(l-1))
            assert is_prefix_free(words) and kraft(lengths) <= 1
            assert h - 1e-12 <= float(mean) < h + 1
            tested += 1
    for p in [(), (F(1,2),), (F(-1),F(2))]:
        try:
            shannon(p)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid probabilities accepted")
    for n in (0, 13):
        try:
            block((F(1,2),F(1,2)), n)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid block accepted")
    print("All checks passed:", tested, "binary rational distributions")

if __name__ == "__main__":
    main()
