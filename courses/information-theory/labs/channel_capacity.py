"""Finite DMC capacity with a Blahut-Arimoto gap certificate."""
from math import isclose, isfinite, log2


def entropy(p):
    return -sum(v * log2(v) for v in p if v > 0)


def validate(matrix):
    w = tuple(tuple(float(v) for v in row) for row in matrix)
    if not w or not w[0] or any(len(row) != len(w[0]) for row in w):
        raise ValueError("nonempty rectangular matrix required")
    if any(not isfinite(v) or not 0 <= v <= 1 for row in w for v in row):
        raise ValueError("invalid probability")
    if any(not isclose(sum(row), 1, abs_tol=1e-12, rel_tol=0) for row in w):
        raise ValueError("rows must sum to one")
    return w


def capacity(matrix, tol=1e-9, max_iter=10000):
    w = validate(matrix)
    if not isfinite(tol) or tol <= 0 or type(max_iter) is not int or max_iter < 1:
        raise ValueError("invalid stopping parameters")
    p = tuple(1 / len(w) for _ in w)
    for iteration in range(1, max_iter + 1):
        r = tuple(sum(pi * a for pi, a in zip(p, col)) for col in zip(*w))
        if any(ri == 0 and any(row[j] > 0 for row in w) for j, ri in enumerate(r)):
            raise ArithmeticError("output underflow on active column")
        d = tuple(sum(a * (log2(a) - log2(b)) for a, b in zip(row, r) if a > 0)
                  for row in w)
        lower = sum(pi * di for pi, di in zip(p, d))
        upper = max(d)
        if upper - lower <= tol:
            return p, lower, upper, iteration, True
        if iteration < max_iter:
            weights = tuple(pi * 2 ** (di - upper) for pi, di in zip(p, d))
            if any(v == 0 for v in weights):
                raise ArithmeticError("input underflow")
            p = tuple(v / sum(weights) for v in weights)
    return p, lower, upper, iteration, False


def main():
    cases = 0
    for k in range(21):
        a = k / 20
        for w, expected in (
            (((1-a, a), (a, 1-a)), 1-entropy((a, 1-a))),
            (((1-a, 0, a), (0, 1-a, a)), 1-a),
        ):
            p, lo, hi, n, ok = capacity(w)
            assert ok and lo-1e-12 <= expected <= hi+1e-12
            cases += 1
    p, lo, hi, n, ok = capacity(((1, 0), (.5, .5)))
    assert ok and abs(p[1]-.4) < 1e-8
    assert lo-1e-12 <= log2(1.25) <= hi+1e-12
    print("Z-channel:", p, lo, hi, n)
    for w, expected in [(((1,0,0),(0,1,0)), 1), (((.3,.7),(.3,.7)), 0),
                        (((1,0),), 0), (((1,0),(0,1),(.5,.5)), 1)]:
        _, lo, hi, _, ok = capacity(w, tol=1e-8)
        assert ok and lo-1e-12 <= expected <= hi+1e-12
    for w in [(), ((1,0),(1,)), ((.2,.2),), ((-1,2),)]:
        try:
            capacity(w)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid matrix accepted")
    assert not capacity(((1,0),(.5,.5)), max_iter=1)[-1]
    print("All checks passed:", cases, "BSC/BEC cases; Z, four edge cases, four invalid matrices, iteration cap")


if __name__ == "__main__":
    main()
