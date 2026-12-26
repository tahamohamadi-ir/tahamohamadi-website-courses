"""Original deterministic Mathematical Prerequisites chapter 5 lab."""
from cmath import exp, phase
from math import pi, isclose, prod

def close(a, b):
    return abs(a-b) <= 1e-10

z = 2-3j
assert z*(4+1j) == 11-10j
assert z*z.conjugate() == 13
assert close((3+2j)/(1-2j), -0.2+1.6j)
assert close((-(3**0.5)+1j)*exp(1j*pi/3), -(3**0.5)-1j)
assert isclose(phase(-1+1j), 3*pi/4, abs_tol=1e-10)
roots = [3*exp(1j*(pi+2*pi*k)/3) for k in range(3)]
assert all(close(w**3, -27) for w in roots)
assert all(abs(roots[i]-roots[j]) > 1e-10 for i in range(3) for j in range(i))
print("three distinct cube roots verified:", len(roots))

a = [3]
for _ in range(3):
    a.append(2*a[-1]+1)
assert a == [4*2**n-1 for n in range(4)]
errors = [1,2,-1]
assert sum(e**2 for e in errors)/len(errors) == 2
rows = [[1,2,4],[3,0,5]]
assert sum(sum(row) for row in rows) == 15
assert prod(rows[1]) == 0 and prod([]) == 1 and sum([]) == 0
assert (0.5)**2 < 0.5
print("sequence:", a)
print("MSE:", 2.0)
print("table total:", 15)
print("all assertions passed")
