# ML numerical stability lab / آزمایشگاه پایداری عددی ML

Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0 tested in Linux CPU. Isolated environment: `python -m pip install -r labs/CH07-requirements.txt`, then `python labs/CH07-ML.py`. No RNG. Standalone, not PyLab. SciPy online docs 1.18.0 and NumPy online docs 2.5 differ from tested versions. PyTorch and JAX APIs discussed only; no framework training or GPU benchmark.

## Recorded baseline
- Naive exp on large logits returns nonfinite; shifted probabilities [0.86681333,0.11731043,0.01587624], third-target loss 4.1429316284999. Shifted softmax cross-checked against SciPy; shift invariance and normalization assertions.
- Probability of second class for [1000,-1000] rounds to zero; direct log-softmax loss remains 2000. Stable shift prevents positive exponential overflow in this example, not every possible overflow. The elementary implementation assumes manageable finite differences and is not a production replacement for SciPy.
- Central directional derivative vs analytic gradient difference 1.2970485796515163e-10. FD sweep on sin(x)+x² at x=.7: best sampled h=1e-5, error 2.6723512291937368e-11; at h=1e-17 error 2.1648421872844885. Best observed step is not a universal optimum.
- Manual forward/reverse graph gradient (4.039747214665015, .7275346738469205); two evaluations of the same chain rule, not independent framework validation.
- FP16 CPU cast of 2^-30 gives 0; scale first by 2^16, cast, and unscale in Python float restores 9.313225746154785e-10. 1e5 overflows FP16. No BF16/GPU execution or speed claim.
- X columns orthogonal; condition before 999.9999999999999, after 1.0; original beta [2,.003]. Scalar chain .8^50=1.4272476927059638e-5, 1.2^50=9100.438150002134.
- Invalid empty/nonfinite logits rejected. All assertions passed. No runtime comparison.

## Independent assignment / تکلیف مستقل
Repeat on logits [-800,-803,-805], compare to SciPy with target indices 0 and 2, include shape/axis and finiteness checks. Sweep h for another smooth function with an analytic derivative; add two directions to loss gradient check. Replace X's second column with an almost-collinear column and evaluate rank/condition without explicit inversion. Record dtype, reference, failure and limitations. Treat loss scaling as an illustration: no claim about actual AMP. Use the rubric in assessments/FINAL.md; store results and code in a separate submission.
