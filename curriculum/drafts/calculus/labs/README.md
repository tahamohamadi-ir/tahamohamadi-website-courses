# Chapter 1 lab / آزمایشگاه فصل اول

Run `python labs/limits_lab.py` from the draft folder. Bisection for continuous f=x²−3 on [1,2] and constructive delta for x². At two divisions bracket [1.5,1.75], midpoint 1.625, bound .125. At ε=.14 and a=3, δ=.02. Sampling illustrates, not proves, epsilon-delta inequalities. Exercise: root of x²−5 on [2,3], 8 steps, bound 1/512; explain continuity and sign change before running. For very small tolerances finite precision limits the guarantee. No external dependencies.

## Chapter 2 / فصل دوم

Run `python labs/derivatives_lab.py`. Compare Newton iterates 2, 1.5, 17/12 for sqrt(2). Gradient descent on J=(x−3)² from 7: eta=.25 halves error; .5 reaches 3 in one step; 1 oscillates; 1.2 diverges. Compare central differences at shrinking h against derivative 8; extremely small h loses accuracy due to floating-point rounding. Do not equate central difference with differentiability (|x| at zero counterexample). Explain failure for zero derivative and distinguish residual tolerance from certified root-error bound. Standard library only.
