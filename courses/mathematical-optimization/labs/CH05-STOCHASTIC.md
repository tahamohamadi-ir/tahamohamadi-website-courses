# Stochastic and proximal optimization laboratory / آزمایشگاه روش‌های تصادفی و پروکسیمال

Python 3.13.5 standard library, Linux CPU; run `python labs/CH05-STOCHASTIC.py`. No dependencies, no GPU or PyTorch execution, no timing benchmark. Synthetic scalar finite sum, exact minimizer 3, gap (x−3)^2/2. For each of five methods, twenty seeds 0–19, independent Random(seed), same stream per seed across methods, B=4 with replacement, 1000 updates, 4000 component-gradient evaluations per run. Rates are author-selected, not optimized. Repeated execution verifies exact reproducibility within the tested environment; repetition is a separate verification, not added to training budget.
| Method | Mean gap | Median |
|---|---:|---:|
| SGD | .027190306 | .014827888 |
| decay | .00066134828 | .00031773041 |
| AdaGrad | .0029557586 | .00069037439 |
| RMSProp | .014501511 | .0086544124 |
| Adam | .011269839 | .0041207058 |

Variance enumerated 5 and 2.5 for B=1,2. First bias-correction identities checked. Coupled first step 1.9000000025 vs decoupled 1.96, initial zero buffers; not a full AdamW training benchmark. L1 solutions [-2,-0,0,0,2] verified against analytic subgradient condition and 100 proximal updates. All assertions passed. The floating negative zero equals zero.

## Independent assignment / تمرین مستقل
- Vary B=1,4,16 with matched sample-gradient budget, compare mean and median across independent seeds 100–119. Derive variance for replacement vs without replacement.
- Choose a small documented grid of learning rates on separate tuning seeds, then evaluate held-out seeds. Report variability, not universal ranking.
- Derive first Adam and AdamW updates for nonzero loss gradient and state. Compare actual formula and sign; no claim that decay optimizes same objective.
- Change λ and b in proximal example, predict exact sparsity and verify subgradient stationarity.
Rubric 0–2 each: assumptions and reference, budget parity, reproducibility, independent extension, limitations. Suggested 8/10 with no zero criterion, educational only.
