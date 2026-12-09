"""Finite DMC calculations and reproducible simulation."""
from math import isclose, isfinite, log2
from random import Random

def probability_vector(values):
    v = tuple(float(x) for x in values)
    if not v or any(not isfinite(x) or not 0 <= x <= 1 for x in v):
        raise ValueError("invalid probability")
    if not isclose(sum(v), 1, abs_tol=1e-12, rel_tol=0):
        raise ValueError("probabilities must sum to one")
    return v

def entropy(v):
    return -sum(x*log2(x) for x in v if x > 0)

def measures(prior, matrix):
    p = probability_vector(prior)
    w = tuple(probability_vector(row) for row in matrix)
    if len(w) != len(p) or any(len(row) != len(w[0]) for row in w):
        raise ValueError("matrix dimensions do not match")
    joint = tuple(tuple(a*b for b in row) for a,row in zip(p,w))
    py = tuple(sum(col) for col in zip(*joint))
    hyx = sum(a*entropy(row) for a,row in zip(p,w))
    hxy = sum(y*entropy(tuple(row[j]/y for row in joint))
              for j,y in enumerate(py) if y > 0)
    mi = sum(v*log2(v/(p[i]*py[j])) for i,row in enumerate(joint)
             for j,v in enumerate(row) if v > 0)
    return joint, py, entropy(py)-hyx, entropy(p)-hxy, mi

def bsc(p):
    return ((1-p,p),(p,1-p))

def bec(a):
    return ((1-a,0,a),(0,1-a,a))

def simulate(prior, matrix, n=20000, seed=20261209):
    p = probability_vector(prior)
    w = tuple(probability_vector(row) for row in matrix)
    measures(p,w)
    if type(n) is not int or n < 1:
        raise ValueError("positive integer sample size required")
    rng = Random(seed)
    counts = [[0]*len(w[0]) for _ in p]
    for _ in range(n):
        i = rng.choices(range(len(p)), weights=p)[0]
        j = rng.choices(range(len(w[i])), weights=w[i])[0]
        counts[i][j] += 1
    return tuple(tuple(c/n for c in row) for row in counts)

def main():
    tested = 0
    for iq in range(21):
        q = iq/20
        prior = (1-q,q)
        for ip in range(21):
            p = ip/20
            y = p+(1-2*p)*q
            for w, expected in (
                (bsc(p), entropy((y,1-y))-entropy((p,1-p))),
                (bec(p), (1-p)*entropy(prior)),
            ):
                _, _, a,b,c = measures(prior,w)
                assert all(isclose(v,expected,abs_tol=1e-10) for v in (a,b,c))
                tested += 1
    w = ((.9,.1),(.2,.8))
    joint, py, a,b,c = measures((.6,.4),w)
    assert isclose(py[1],.38,abs_tol=1e-12)
    assert isclose(joint[1][1]/py[1],16/19,abs_tol=1e-12)
    assert isclose(a,b,abs_tol=1e-12) and isclose(a,c,abs_tol=1e-12)
    empirical = simulate((.6,.4),w)
    assert max(abs(x-y) for ra,rb in zip(joint,empirical) for x,y in zip(ra,rb)) < .02
    for prior,matrix in [((.2,.2),w),((.6,.4),((1,0),)),((.6,.4),((1,0),(1,0,0))),((.6,.4),((1.1,-.1),(0,1)))]:
        try:
            measures(prior,matrix)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid matrix accepted")
    print("All checks passed:",tested,"BSC/BEC grid cases")
    print("Asymmetric MI:",round(a,8),"empirical joint:",empirical)

if __name__ == "__main__":
    main()
