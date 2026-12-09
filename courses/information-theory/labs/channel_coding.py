"""Finite-block BSC coding: exact ensemble error and seeded simulation."""
from fractions import Fraction as F
from itertools import product
from math import comb, log2
from random import Random


def ensemble(n, m, p, k):
    p = F(p)
    if type(n) is not int or not 1 <= n <= 256 or type(m) is not int or not 1 <= m <= 4096:
        raise ValueError('invalid block length or codebook size')
    if not 0 < p < F(1, 2) or type(k) is not int or not 0 <= k <= n:
        raise ValueError('require 0<p<1/2 and integer radius in 0..n')
    a = sum((comb(n,j)*p**j*(1-p)**(n-j) for j in range(k+1)), F(0))
    b = F(sum(comb(n,j) for j in range(k+1)), 2**n)
    error = 1-a*(1-b)**(m-1)
    return error, min(F(1), 1-a+(m-1)*b)


def decode(words, received, radius):
    matches = [i for i,w in enumerate(words) if (w ^ received).bit_count() <= radius]
    return matches[0] if len(matches) == 1 else None


def exhaustive_two(n, p, k):
    total = F(0)
    for a,b in product(range(2**n), repeat=2):
        words = (a,b)
        for i,w in enumerate(words):
            for noise in range(2**n):
                j = noise.bit_count()
                if decode(words,w^noise,k) != i:
                    total += p**j*(1-p)**(n-j)
    return total / (2 * 2**(2*n))


def simulate(n, m, p, k, trials=10000, seed=20261209):
    ensemble(n,m,p,k)
    if type(trials) is not int or trials < 1:
        raise ValueError('invalid trial count')
    rng = Random(seed)
    errors = 0
    for _ in range(trials):
        words = tuple(rng.getrandbits(n) for _ in range(m))
        i = rng.randrange(m)
        noise = sum((rng.random() < float(p)) << j for j in range(n))
        errors += decode(words, words[i]^noise, k) != i
    return errors


def main():
    checked = 0
    for n in range(1,5):
        for k in range(n+1):
            for p in (F(1,10), F(1,4)):
                exact, bound = ensemble(n,2,p,k)
                assert exact == exhaustive_two(n,p,k) and exact <= bound
                checked += 1
    p = F(1,10)
    for n,m,k in ((10,4,2),(20,16,4),(40,256,7)):
        exact,bound = ensemble(n,m,p,k)
        assert 0 <= exact <= bound <= 1
        print(n,m,k,round(float(exact),8),round(float(bound),8))
    exact,_ = ensemble(20,16,p,4)
    hits = simulate(20,16,p,4)
    assert abs(hits/10000-float(exact)) < .03
    assert decode((0,0),0,0) is None
    assert decode((0,7),3,0) is None
    for args in ((0,2,p,0),(4,0,p,0),(4,2,F(1,2),0),(4,2,p,5)):
        try:
            ensemble(*args)
        except ValueError:
            pass
        else:
            raise AssertionError('invalid input accepted')
    print('PASS:',checked,'exact exhaustive cases; simulation errors:',hits,'/10000')

if __name__ == '__main__':
    main()
