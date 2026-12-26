# Divergence lab / آزمایشگاه واگرایی و زیان پایدار

Run `python labs/CH03-DIVERGENCE.py` from draft root. Standard library only, no RNG, GPU or PyTorch runtime. Script actually executed, length/FNV 2620/2347772722; all assertions passed.
| Measure | Result | Unit |
|---|---:|---|
| H(P) | .8112781245 | bit |
| CE | 1 | bit |
| Forward KL | .1887218755 | bit |
| Reverse KL | .2075187496 | bit |
| JS | .0487949407 | bit |
| NLL | 3.2451124978 | bit |
| Extreme BCE/categorical | 1000 | nat |

PMF validation rejects four malformed input pairs, requires same alphabet length and total near one. No silent clipping/normalization. A zero probability on positive reference support gives infinity. Direct KL uses log difference; tiny roundoff errors possible. BCE assumes valid y and finite lesson-scale logits; categorical finite inputs of moderate range, max-shift differences may themselves overflow for extreme opposite-sign floats. Correct prediction at z=1000 produces floating zero through underflow, not mathematically exact zero. JS distance from SciPy documentation is square root; no SciPy runtime claimed.
Independent assignment: reproduce triangle failure for p=.1,.5,.9; compare forward/reverse support; derive first and second BCE derivatives and verify centered finite differences at moderate logits for several h; check categorical gradient sums to zero and soft target validation; extend BCE helper to reject invalid y/z; compare nats to bits. Record actual data/model, units, tolerances, output and limitations. Rubric 0–2 each: formulation, independent reference, support handling, stability tests, interpretation. Suggested 8/10 with no zero criterion, formative only.
