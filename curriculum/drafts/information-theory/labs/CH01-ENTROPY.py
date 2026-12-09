"""Finite-alphabet entropy diagnostics; Python standard library only."""
import math
from itertools import product


def entropy(p):
    p = tuple(p)
    if not p or any(not math.isfinite(x) or x < 0 for x in p):
        raise ValueError('invalid probability vector')
    if not math.isclose(math.fsum(p), 1.0, rel_tol=0, abs_tol=1e-12):
        raise ValueError('probabilities must sum to one')
    return math.fsum(-x * math.log2(x) for x in p if x > 0)


assert entropy([1, 0, 0]) == 0
assert entropy([.5, .25, .125, .125]) == 1.75
assert entropy([.25] * 4) == 2
assert math.isclose(entropy([.9, .1]), entropy([.1, .9]))
for p in ([], [-.1, 1.1], [.2, .2], [math.nan, 1]):
    try:
        entropy(p)
    except ValueError:
        pass
    else:
        raise AssertionError('invalid PMF accepted')

# Compare exact finite-sample expectation with true fair-bit entropy.
for n in (1, 2, 4, 8, 16, 32, 64):
    mean = math.fsum(math.comb(n, k) / 2**n * entropy([k/n, 1-k/n])
                     for k in range(n+1))
    assert 0 <= mean <= 1 + 1e-12
    if n <= 4:
        brute = math.fsum(entropy([sum(s)/n, 1-sum(s)/n])
                          for s in product((0, 1), repeat=n)) / 2**n
        assert math.isclose(mean, brute, abs_tol=1e-12)
    print(n, f'{mean:.9f}', f'{mean-1:.9f}')

# Independent product law, with a nonuniform categorical source.
p = [.5, .25, .125, .125]
assert math.isclose(entropy([a*b for a in p for b in p]), 2*entropy(p))
print('all assertions passed')
