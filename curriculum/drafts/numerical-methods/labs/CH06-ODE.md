# ODE lab / آزمایشگاه معادلات دیفرانسیل عددی

Tested Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0. In an isolated environment run `python -m pip install -r labs/CH06-requirements.txt`, then `python labs/CH06-ODE.py`. Online SciPy docs were 1.18.0; runtime 1.17.0. No random data. Standalone, not native PyLab.

## Fixed-step convergence / همگرایی گام ثابت
y'=-2y, y(0)=1, T=1, analytic reference exp(-2).
| n | Euler final error | Heun final error | RK4 final error |
|---:|---:|---:|---:|
| 20 | 1.375863e-2 | 4.871743e-4 | 2.451852e-7 |
| 40 | 6.823127e-3 | 1.171438e-4 | 1.469759e-8 |
| 80 | 3.397478e-3 | 2.873184e-5 | 8.996432e-10 |
| 160 | 1.695215e-3 | 7.115312e-6 | 5.564463e-11 |
Last halving ratios 2.0042, 4.0380, 16.1677. Estimate log2(ratio) and compare with orders 1,2,4. Analytic reference evaluated in float; avoid extending ratios to roundoff regime.

## Stiffness / سختی
y'=-1000(y-cos(t))-sin(t), y(0)=1, exact cos(t); t∈[0,2]. Perturbations satisfy e'=-1000e. Same rtol=1e-7, atol=1e-9, independent 1001-point dense-output grid; exact Jacobian supplied to Radau/BDF. No t_eval.
| solver | steps | nfev | njev | nlu | sampled max abs error |
|---|---:|---:|---:|---:|---:|
| RK45 | 982 | 5900 | 0 | 0 | 8.265179e-8 |
| Radau | 15 | 113 | 0 | 14 | 8.229623e-7 |
| BDF | 55 | 120 | 0 | 16 | 4.333029e-8 |
Not a time benchmark; internal solve costs differ, sampled error is not certified continuous supremum. Equal tolerances do not imply equal errors. At h=.03 for lambda=-100, Euler amplification -2 and backward Euler .25.

## Event / رویداد
Half-amplitude event for y'=-2y, y(0)=1; descending, terminal, max_step=.1. Event time .3465735903, difference from analytic ln(2)/2 = 2.893830e-11. status=1 intentional termination. Invalid max_step=0 rejected. All assertions passed.

## Independent extensions / تمرین مستقل
1. Replace rate 1000 with 10 and 10000 (same exact cos(t)); compare counts and sampled error, report status.
2. On y'=-2y, test step sizes around stability boundary h=1 over several steps. Explain bounded vs decay.
3. For harmonic oscillator u'=v, v'=-u, initial (1,0), compare energy (u²+v²)/2 for Euler, RK4 and exact solution over a fixed interval; this is diagnostic, not proof of long-time conservation.
4. Test event g=y-0.1 and compare time to ln(10)/2 on a long enough interval; check sign/direction and solver status.

خطا، تعداد گام و هزینه ارزیابی و حل داخلی را جدا گزارش کن. بدون آزمون زمان ادعای سرعت نکن. مدل‌های آموزشی اعتبار فیزیکی سامانه واقعی را ثابت نمی‌کنند.
