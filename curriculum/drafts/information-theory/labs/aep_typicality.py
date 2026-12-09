"""Weak typicality for an IID Bernoulli source (Python 3 standard library)."""
from fractions import Fraction as F
from itertools import product
from math import comb, log2, isfinite
from random import Random


def typical_stats(n, p, epsilon):
    p = F(p)
    if type(n) is not int or not 1 <= n <= 256:
        raise ValueError("n must be an integer in 1..256")
    if not 0 <= p <= 1 or not isfinite(epsilon) or epsilon <= 0:
        raise ValueError("invalid probability or tolerance")
    if p in (0, 1):
        return 0.0, 1, F(1), (n if p else 0,)
    a, b = -log2(float(p)), -log2(float(1-p))
    h = float(p)*a + float(1-p)*b
    # Floating-point membership; points within 1e-12 of boundary may vary.
    ks = tuple(k for k in range(n+1) if abs((k*a+(n-k)*b)/n-h) <= epsilon)
    size = sum(comb(n,k) for k in ks)
    mass = sum((comb(n,k)*p**k*(1-p)**(n-k) for k in ks), F(0))
    return h, size, mass, ks


def main():
    p, eps = F(1,4), 0.25
    for n in (4, 8, 16, 32, 64, 128):
        h, size, mass, ks = typical_stats(n,p,eps)
        print(n, size, f"{float(mass):.6f}", f"{size/2**n:.6g}")
        assert 0 <= mass <= 1 and size <= 2**(n*(h+eps)) + 1e-9
        assert size + 1e-9 >= float(mass)*2**(n*(h-eps))
    for p in (F(1,4), F(1,2), F(3,4), F(0), F(1)):
        for n in range(1,9):
            h, size, mass, ks = typical_stats(n,p,eps)
            probs = [p**sum(x)*(1-p)**(n-sum(x)) for x in product((0,1), repeat=n)]
            selected = [z for z in probs if z and abs(-log2(float(z))/n-h) <= eps]
            assert size == len(selected) and mass == sum(selected,F(0))
    assert typical_stats(4,F(1,4),eps)[1:3] == (4,F(27,64))
    rng = Random(20261209)
    n, trials = 32, 20000
    _, _, exact, ks = typical_stats(n,F(1,4),eps)
    accepted = set(ks)
    hits = sum(sum(rng.random()<0.25 for _ in range(n)) in accepted for _ in range(trials))
    print("Monte Carlo:", hits, "/", trials, "exact:", f"{float(exact):.6f}")
    assert abs(hits/trials-float(exact)) < 0.03
    for args in ((0,F(1,4),eps),(257,F(1,4),eps),(4,F(-1,4),eps),(4,F(1,4),0)):
        try:
            typical_stats(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")
    print("All checks passed: 40 exhaustive comparisons")


if __name__ == "__main__":
    main()
