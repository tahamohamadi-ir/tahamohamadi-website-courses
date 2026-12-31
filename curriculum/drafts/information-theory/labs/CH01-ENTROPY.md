# Discrete entropy lab / آزمایشگاه آنتروپی گسسته

Run `python labs/CH01-ENTROPY.py` from the draft root. Standard library only, no RNG, no hardware benchmark. Actual CPU execution: all assertions passed. PMF validation tolerance 1e-12, no silent normalization. Zero mass excluded from log.
| N | Expected Ĥ (bits) | Bias |
|---:|---:|---:|
| 1 | 0 | −1 |
| 2 | .5 | −.5 |
| 4 | .780639062 | −.219360938 |
| 8 | .902442244 | −.097557756 |
| 16 | .953361607 | −.046638393 |
| 32 | .977089604 | −.022910396 |
| 64 | .988638975 | −.011361025 |

Fair Bernoulli source has H=1 bit. Values computed by binomial summation, cross-checked by exhaustive enumeration for N≤4. Output rounded to nine decimal places. Numerical examples do not prove general bias inequality, which follows from Jensen and concavity in the lesson.
Independent assignment: use p=.25 and exact binomial weights; compare expected plug-in entropy to h₂(.25), independently verify N=2; show a realized sample with estimate exceeding true entropy; repeat with a three-symbol distribution via multinomial enumeration at small N. Report alphabet, sample model, validation rules, expected value vs realization, units, numerical limitations. Do not treat marginal empirical entropy as entropy rate.
Rubric (0–2 each): model and units, valid implementation, independent reference, bias interpretation, limitations. Suggested 8/10 with no zero criterion, formative only.
