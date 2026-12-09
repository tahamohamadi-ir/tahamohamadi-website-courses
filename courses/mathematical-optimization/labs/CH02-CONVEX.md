# Convexity lab / آزمایشگاه تحدب

Tested CPU Python 3.13.5, NumPy 2.3.5. In isolated environment: `python -m pip install -r labs/CH02-requirements.txt`, then `python labs/CH02-CONVEX.py`. No RNG or time benchmark. Standalone, not PyLab.

| Model | Analytic and observed eigenvalues | Tangent gap for d=(-4,3) |
|---|---|---:|
| SPD | 1,6 | 25 |
| rank-deficient PSD | 0,2 | .5 |
| indefinite | -1,3 | -11.5 |

Jensen gap on square 6.75 and negative square -6.75. The finite examples are diagnostic, not general proofs. For the constant symmetric quadratic model, derive half dᵀHd exactly; use analytic eigenvalues. Ridge A=[[1,1],[2,2]], b=[1,2], λ=.5: H eigenvalues 0,10; H_r eigenvalues .5,10.5; condition 21, w=(10/21,10/21). Residual checked, all assertions pass. This is a different penalized objective, not an unchanged-model preconditioner. Boundary example x*=2, g=-4: min g(y-x*) over [0,2] equals zero (linear expression, endpoint test exact). 

## Independent extension / تمرین مستقل
1. For f=x^4, show strict convexity by strictly increasing derivative and give a counterexample to uniform positive Hessian bound.
2. Replace ridge λ with .1 and 2; predict μ,L and κ, compare analytic and numerical spectra, and explain why increasing regularization may bias the fitted solution.
3. Build a symmetric 2×2 indefinite matrix with off-diagonal entries; supply an explicit negative quadratic-form direction. Do not treat successful samples as proof.
4. For f=(x-4)^2 over [0,B] with B=1,4,6, give an analytic constrained optimum and check first-order condition.
Rubric (0–2 each): proof/assumptions, correct analytic reference, reproduced code, independent examples, explicit limitations. Suggested 8/10 with no zero criterion, not psychometrically validated. / فرض‌ها و اثبات، مرجع، بازتولید، مثال مستقل و محدودیت را ثبت کن.
