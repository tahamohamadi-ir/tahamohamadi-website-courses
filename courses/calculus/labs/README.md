# Chapter 1 lab / آزمایشگاه فصل اول

Run `python labs/limits_lab.py` from the draft folder. Bisection for continuous f=x²−3 on [1,2] and constructive delta for x². At two divisions bracket [1.5,1.75], midpoint 1.625, bound .125. At ε=.14 and a=3, δ=.02. Sampling illustrates, not proves, epsilon-delta inequalities. Exercise: root of x²−5 on [2,3], 8 steps, bound 1/512; explain continuity and sign change before running. For very small tolerances finite precision limits the guarantee. No external dependencies.

## Chapter 2 / فصل دوم

Run `python labs/derivatives_lab.py`. Compare Newton iterates 2, 1.5, 17/12 for sqrt(2). Gradient descent on J=(x−3)² from 7: eta=.25 halves error; .5 reaches 3 in one step; 1 oscillates; 1.2 diverges. Compare central differences at shrinking h against derivative 8; extremely small h loses accuracy due to floating-point rounding. Do not equate central difference with differentiability (|x| at zero counterexample). Explain failure for zero derivative and distinguish residual tolerance from certified root-error bound. Standard library only.

## Chapter 3 / فصل سوم

Run `python labs/integration_lab.py`. Compare midpoint, trapezoid and Simpson with exact integral 1/3 of x² on [0,1]. Double n and compare errors; do not infer general convergence rates from this one polynomial. Gaussian example uses math.erf as a reference, not an elementary antiderivative. Irregular sample times [0,.5,2], values [0,1,4] yield 4 by trapezoids, exact only for the corresponding piecewise-linear interpolant. No missing-value extrapolation. Standard library only. Explain units and smoothness conditions before using error bounds.

## Chapter 4 / فصل چهارم

Run `python labs/series_lab.py`. Compare harmonic and alternating partial sums; the finite plots do not prove convergence. Geometric a=3,r=1/4,n=3 gives 63/16 and exact infinite sum 4. Taylor exp uses recurrence for terms, not repeated factorial powers. Compute minimum degree satisfying the conservative Lagrange bound for exp(.5), tolerance 1e-6, then compare actual error. Bound is analytic in exact arithmetic; floating-point roundoff is separate. Try x=−.5 and 1. Standard library only.

## Chapter 5 / فصل پنجم

Run `python labs/multivariable_lab.py`. Compare centered partial differences with exact (2,12), triangle integral with 1/3 and polar disk integral with π/2 (Jacobian r included). Compare straight and curved path work for F=(2x,2y) with exact 5, circle circulation for (-y,x) with 2π. Compare path counterexample on y=x and y=x²; equal values on sampled paths do not prove a limit. Refine grids and report errors; numerical integration and differences do not prove theorems. Standard library only.

## Chapter 6 / فصل ششم

Run `python labs/optimization_lab.py`. Compare manual and numerical backprop gradients (1,.5,.5), simultaneous update (-.1,-.05,1.95), robot Jacobian at straight pose, calibration gradient (-4/3,-1), and 60-step fit versus analytical (2,1). See [capstone](CAPSTONE.md) for reporting and rubric. No external dependencies. Numerical checks do not prove general convergence or real sensor performance.

## Chapter 7 / فصل هفتم

Run `python labs/applications_lab.py`. Compare washer and shell volumes with 16π/3, arc length with 14/3, cone lateral area with 4π√2, hydrostatic force with 78400 N, and rod mass/center with (4,7/6). For general absolute-difference integrals split at crossings and refine the quadrature. Numerical checks do not certify geometry or physical design; input density and axis coverage are modeling assumptions. Standard library only.

## Chapter 8 / فصل هشتم

Run `python labs/curves_lab.py`. Compare a circle traced once with twice (area integral counts multiplicity), one rose petal, graph arc length, signed-radius conversion and helix curvature/torsion. `sample_path` can export ordered coordinate samples; no actual robot execution. For optional visualization use a plotting library externally, plot coordinates with equal spatial scale, show arrows/order and distinguish time from a geometric parameter. Standard-library numerical checks do not prove general theorems or establish trajectory safety.

## Chapter 9 / فصل نهم

Run `python labs/ode_lab.py`. Compare Euler and RK4 for n=10,20,40,80 on y'=-y, [0,1]. Estimate observed order log₂(E_h/E_{h/2}); ratios approach 2 and 16, not exactly equal at finite h. For y'=-10y compare h=.1,.2,.3: decaying, neutral oscillation, unstable Euler modes. Compare logistic analytic reference and damped oscillator. Synthetic examples, not real-time control or neural simulation solver. Fixed steps only; no adaptive error guarantee, stiffness detection or event handling. Standard library only.

## Chapter 10 / فصل دهم

Run `python labs/vector_calculus_lab.py`. Compare scalar shell mass 3√5/2, upward/downward flux ±2, Green circle circulation 8π, Stokes disk-boundary circulation π, and direct six-face cube flux 24 with volume divergence 3×8. For sphere and cylinder tests use regular parameter interiors, with seam/pole boundary exceptions of measure zero. Caller must verify regularity, single coverage, orientation and field smoothness; integrators do not detect singularities or overlaps. All examples idealized; no physical sensor or flow validation. Standard library only.

## Chapter 11 / فصل یازدهم

Run `python labs/cumulative_lab.py`. Compare exact cooling, Euler and RK4, trapezoidal heat and independent balance; check ridge gradients, optimum, stability and validation/test separation. Synthetic examples only; standard library. See [final project rubrics](CUMULATIVE-PROJECTS.md).
