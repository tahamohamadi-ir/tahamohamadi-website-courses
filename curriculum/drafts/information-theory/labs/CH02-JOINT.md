# Joint entropy laboratory / آزمایشگاه آنتروپی مشترک
Run `python labs/CH02-JOINT.py` from draft root. Python standard library, CPU, no randomness. Actual executed script length/FNV 2184/3514054292. Validation uses absolute 1e-12 probability-total tolerance, no implicit normalization. Chain rule is checked independently in both directions from conditional rows/columns (math.isclose default relative tolerance plus absolute 1e-12). All assertions passed.
| Model | H(X) | H(Y) | H(X,Y) | H(Y\|X) |
|---|---:|---:|---:|---:|
| Independent | 1 | 1 | 2 | 1 |
| Copy | 1 | 1 | 1 | 0 |
| Noise | 1 | 1 | 1.468996 | .468996 |
| Zero row | 0 | .811278 | .811278 | .811278 |

Rare-context table [[.8,0],[.1,.1]]: H(Y)=.468995594, H(Y|X)=.2; H(Y|X=1)=1. 
| n | H(block) | H(block)/n |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 1.468995594 | .734497797 |
| 4 | 2.406986781 | .601746695 |
| 8 | 4.282969155 | .535371144 |
Uniform initial bit and r=.1 symmetric transitions; rate h₂(.1)=.468995594. Enumeration exponential, not an estimator on real time series.
Independent assignment: change r=.25, compare formula and enumeration, test r=0 and .5; construct an asymmetric table with zero column and unequal context weights; independently compute both conditional entropies and chain rule. Construct XOR triples and verify pairwise but not mutual independence by enumeration. Report support, assumptions, units, residuals and numerical tolerances. Rubric 0–2 each: valid table/model, derivation, independent calculation, counterexample interpretation, limitations. Suggested 8/10 with no zero criterion, formative only.
