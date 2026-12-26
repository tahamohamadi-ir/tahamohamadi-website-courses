# Mutual information laboratory / آزمایشگاه اطلاعات متقابل

Run `python labs/CH04-MI.py` from draft root. Python standard library, deterministic CPU calculation of known finite laws (not finite-sample estimator). Script actually executed; length/FNV 2450/1410549481, all assertions passed.
| Experiment | Result |
|---|---:|
| XOR: MI / CMI | 0 / 1 bit |
| X²: covariance / MI | 0 / .918295834 bit |
| Channel: first / second / total MI | .531004406 / .278071905 / .173253628 bit |
| Fano: e / conditional H | .3 / 1.356779649 bit |
| TV / Pinsker bound | .25 / .255746003 |

XOR CMI and MI identities; nonlinear X² covariance zero since E[X]=0 and E[XY]=0; both variances nonzero. Markov independent flips .1/.2, final .26, CMI I(X;Z|Y) checked within 1e-12; independent final-channel expression. Four-class symmetric law with e=.3 yields Fano equality. TV via exhaustive subsets independently equals half L1; KL contraction equality for merged proportional cells; Pinsker constant converted from nats to bits. Helpers assume valid normalized fixed laws with disjoint axis tuples, not a public PMF validation or general estimator API. All numerical results subject to float roundoff; not proof of general inequalities.
Independent assignment: change flip probabilities including .5 and deterministic endpoints; compute MI directly from positive cells and compare entropy identity. Construct counterexample with side information that violates Markov assumption; check Fano for asymmetric confusion with a non-MAP classifier; calculate TV and KL for support mismatch. For synthetic amplitude states compare absolute-value encoding versus sign encoding with explicit zero category; state target and bins. For real data no claims here: train-only bin choice, subject-aware split and estimator uncertainty required. Rubric 0–2 each: valid law, derivation, independent reference, assumption checks, limitations. Suggested 8/10 with no zero criterion, formative only.
