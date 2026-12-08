# Interpolation and quadrature laboratory / آزمایشگاه درون‌یابی و انتگرال‌گیری

Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0 tested in Linux. Install dependencies in an isolated environment: `python -m pip install -r labs/CH05-requirements.txt`; run `python labs/CH05-APPROX.py` from the draft root. Barycentric weight computation uses fixed rng=0. Current online SciPy API pages were v1.18.0; runtime baseline specifically 1.17.0.

Predict before execution: why more equispaced nodes can be harmful; what natural boundary conditions mean; expected trapezoid/Simpson error ratios. / پیش‌بینی کن چرا گره یکنواخت درجه بالا ممکن است بدتر شود و نسبت کاهش خطا چقدر است.

## Recorded baseline
Classical Runge benchmark (standard function, independently implemented) on [-1,1], 17 nodes each, 2001 evaluation points:
| method | sampled max absolute error |
|---|---:|
| uniform polynomial | 1.439385e+01 |
| Chebyshev–Lobatto polynomial | 3.671290e-02 |
| natural cubic spline | 3.745403e-03 |

For exp on [0,1], analytic reference e−1:
| n | trapezoid error | Simpson error |
|---:|---:|---:|
| 8 | 2.236764e-03 | 2.326241e-06 |
| 16 | 5.593001e-04 | 1.455928e-07 |
| 32 | 1.398319e-04 | 9.102726e-09 |
| 64 | 3.495839e-05 | 5.689700e-10 |

Ratios 3.999/15.978, 4.000/15.994, 4.000/15.999. Three-node Gaussian exp integral error 8.240865e-07; exactness tests on degrees 0–5 passed. Adaptive peak: true-reference difference 3.469447e-17, estimated absolute error 1.536021e-11, 420 evaluations. No timing claims. All assertions passed, including duplicate spline node rejection and extrapolation disabled. Analytic references are evaluated in float; sampled max is not a certified supremum.

## Extension / تمرین مستقل
Repeat with 9 and 25 nodes and the smooth synthetic signal sin(3x)+0.1x, compare sampled max error on independent grid. Compare natural and clamped boundary conditions using known endpoint slopes, and explain why noisy observations may require smoothing. For quadrature use sqrt(x) on [0,1] with analytic reference 2/3, compare observed convergence with smooth exp example; explain why C²/C⁴ bounds do not apply. Move peak and try with/without specified breakpoint, report actual error, estimate, status and evaluation count. / گره‌ها، مرجع و خطا را ثبت کن؛ نتیجه را به همه توابع تعمیم نده.

Standalone lab, not native PyLab. Browser and independent reviewer gates remain open.
