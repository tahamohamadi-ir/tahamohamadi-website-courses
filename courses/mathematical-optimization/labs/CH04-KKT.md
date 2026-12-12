# Constrained optimization lab / آزمایشگاه بهینه‌سازی مقید

Tested Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Linux CPU. In a virtual environment install `python -m pip install -r labs/CH04-requirements.txt`, then `python labs/CH04-KKT.py`. No RNG, no timing benchmark. Standalone, not PyLab.

| Model | Reference | Recorded |
|---|---|---|
| equality x²+2y², x+y=6 | (4,2), ν=-8, cost 24 | (4,2,-8), cost 24; block residual <1e-10 |
| SLSQP min (x-4)², x≤2 | x=2, λ=4, q=4 | x=1.9999999999999112; cost=4.000000000000355 |
| resource LP | primal (2,4), dual (1,1), reward 14 | gap 0, complementarity checks pass |
| PGD [0,2], alpha=.25 | x=2, G=0, raw gradient -4 | 1 update, G=0, raw gradient -4 |
| Slater failure | q=-1/(4λ), supremum 0 unattained | -.25,-.025,-.0025 at λ=1,10,100 |
| nonconvex gap | p*=1,d*=0 | gap 1 (analytic endpoint calculation) |

SLSQP uses 2-x≥0 while analytic Lagrangian uses x-2≤0. λ=4 is analytic, not extracted from solver. Residuals primal/dual/stationarity/complementarity/gap = 0,0,1.7763568394002505e-13,3.552713678800501e-13,3.552713678800501e-13. Tolerances only for these units; selected numeric evaluations of counterexamples are not proofs. All assertions passed. SciPy docs online 1.18.0; runtime 1.17.0.

## Independent assignment / تمرین مستقل
1. Replace equality RHS by 9; derive solution and multiplier analytically, verify block residual. 
2. Change B in x≤B to 3,4,5; derive KKT, verify feasibility and dual gap, explain active constraint with zero multiplier.
3. Solve resource model with B=5 and13; derive new dual certificates instead of extrapolating u=(1,1). Check primal and dual constraints and complementarity.
4. PGD on a box with mixed active/inactive coordinates: demonstrate why raw gradient norm is not stationarity. Construct an invalid multiplier and show a failed certificate.
Report assumptions, analytic reference, code, residuals, failures and limitations. Rubric 0–2 each: formulation, independent reference, primal/dual residuals, reproduction, limitations. Suggested 8/10 with no zero criterion; educational only.
