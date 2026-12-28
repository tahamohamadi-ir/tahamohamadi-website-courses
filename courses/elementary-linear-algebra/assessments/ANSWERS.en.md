# Linear algebra final — Solutions

1. Subtract to get (a−1)y=b−2. For a≠1 take y=(b−2)/(a−1), x=2−y. For a=1 and b=2 all (2−t,t) work. For a=1 and b≠2 there is no solution.

2. Zero output implies x=z=−y, so {(1,−1,1)} spans the kernel and is independent. Columns one and three form the standard plane basis. Rank 2 plus nullity 1 gives 3.

3. Triangularity gives 2 and 3. The eigenvector equations reduce to y=0 and y=x respectively. Choose columns (1,0) and (1,1) for P. Its determinant is 1 and AP=P diag(2,3).

4. The projection coefficient is (3+2)/(1+4)=1. Subtract (1,2) to get (2,−1), orthogonal to the generator with norm √5.

5. Complete the square to obtain (x+2y)²+(a−4)y². For a>4 only the origin gives zero. At (−2,1) the value is a−4, so equality gives positive semidefiniteness and below 4 the positive value at (1,0) establishes indefiniteness.

## Final B

60 minutes, 20 points. Each question earns 2 for method and 2 for justified conclusions. Work over the reals.

1. For the linear map f=x+2y−z, zero maps to zero and linear combinations of kernel elements map to zero. Thus U is its kernel and a subspace. Since z=x+2y, (1,0,1) and (0,1,2) span U. The first two coordinates determine the coefficients uniquely.

2. Adding yields 3x=6, hence x=2 and y=1. The determinant is −3. Replacing the first or second column by the right side gives −6 or −3 respectively. Division by −3 confirms both values.

3. The first vector is fixed and the second negated. Coordinate columns are (1,0) and (0,−1). Squaring gives identity, so power 101 returns this same diagonal matrix.

4. Divide the first by √2. Subtract half the original first vector from the second to get (1,−1,2)/2 of length √6/2. Normalizing gives (1,−1,2)/√6. Its first two entries sum to zero, verifying orthogonality.

5. Let Au=λu and Av=μv. Then λuᵀv=(Au)ᵀv=uᵀAᵀv. Symmetry turns this into uᵀAv=μuᵀv. Thus (λ−μ)uᵀv=0. The first factor is nonzero, forcing the inner product to vanish.

## Final C

60 minutes, 20 points. Each question earns 2 for method and 2 for justified conclusions. Work over the reals.

1. Subtract twice row one from row two to obtain (0,0,a−6). At a=6 there is one pivot and two free variables. Otherwise there are two pivots and one free variable. Rank plus nullity is three in both cases.

2. Write x=Ax+(x−Ax). The first term lies in the image and A(x−Ax)=0. If w=Av lies in the kernel then w=A²v=Aw=0. The difference of image terms in two decompositions belongs to this intersection, so both decompositions agree.

3. The characteristic polynomial is (λ−2)². Eigenvectors satisfy ay=0. Nonzero a leaves only one independent direction. At zero the matrix is 2I and every basis is an eigenbasis.

4. The x values sum to zero, giving normal equations 3b=9 and 2m=5. Predictions are (0.5,3,5.5), leaving (0.5,−1,0.5). Both the residual sum and the x-weighted residual sum vanish.

5. On the circle q=2−2xy. Nonnegativity of both squares (x±y)² gives −1≤2xy≤1. The minimum 1 occurs along (1,1) and maximum 3 along (1,−1). Divide each by √2 and take both signs.

## Lesson review from course quizzes, ungraded

### 1 · `number-fields-q1`

3 — $2\cdot3=6\equiv1\pmod5$.

### 2 · `bounds-sup-inf-q1`

3 — Every element is below $3$, and elements approach $3$ arbitrarily closely.

### 3 · `functions-and-completeness-q1`

0 — The integrand is odd on a symmetric interval.

### 4 · `linear-systems-start-p1`

0 — Doubling the first equation gives $4$ on the right, not $5$; the system is inconsistent.

### 5 · `elimination-start-p1`

False — The operation is not reversible. For example, it turns $x=1$ into $0=0$.

### 6 · `gauss-jordan-start-p1`

1 — Each variable column has a pivot, so $x=2$ and $y=3$ are unique.

### 7 · `matrix-operations-start-p1`

False — For $BA$, the column count of $B$ must match the row count of $A$, but $4\ne2$.

### 8 · `matrix-properties-start-p1`

True — Transposing swaps rows and columns, and the factor order reverses.

### 9 · `matrix-inverse-start-p1`

False — The second row is twice the first, so the determinant is zero.

### 10 · `ch2-l04-q4`

2 — The first diagonal entry of the identity changes from $1$ to $2$.

### 11 · `ch3-l01-q1`

10 — $4\cdot1-(-2)\cdot3=4+6=10$.

### 12 · `cofactor-expansion-start-p1`

-1 — It is $(-1)^{1+2}=-1$.

### 13 · `ch3-l03-q1`

1 — $R_2-2R_1$ and $R_3-R_1$ (determinant unchanged) give $\begin{bmatrix}1&2&3\\0&1&1\\0&0&1\end{bmatrix}$ with determinant $1$.

### 14 · `ch3-l04-q1`

24 — $2^3\cdot3=24$.

### 15 · `det-applications-start-p1`

3 — The absolute determinant of the two side vectors is $6$; the triangle has half that area.

### 16 · `determinant-theory-start-p1`

0 — Swapping those columns leaves the matrix unchanged but reverses the determinant sign, so it is zero.

### 17 · `determinant-review-q1`

3 — The determinant is $-3$, so the volume is $3$.

### 18 · `vectors-in-rn-start-p1`

False — Coordinates are ordered, and the first entries differ.

### 19 · `vector-spaces-start-p1`

False — The sum of $x^2+x$ and $-x^2$ is $x$, which is outside the set.

### 20 · `ch4-l03-q3`

2 — The combination is $(2,3)$.

### 21 · `subspaces-q1`

0 — A kernel is defined by $Ax=0$.

### 22 · `span-and-generators-q1`

-4 — $a=2(1)-3(2)=-4$.

### 23 · `linear-independence-q1`

2 — The first two are independent and their sum is the third.

### 24 · `bases-coordinates-dimension-start-p1`

2 — Solving $a+b=3$ and $a-b=1$ gives $a=2$ and $b=1$.

### 25 · `linear-maps-and-rank-start-p1`

1 — Every output lies on the line spanned by $(1,2)$, and that vector occurs as an output.

### 26 · `wronskian-and-function-bases-q1`

4 — $4e^0=4$.

### 27 · `subspace-sums-and-intersections-start-p1`

0 — Only the zero vector belongs to both lines, so the dimension is zero.

### 28 · `inner-product-axioms-q1`

3 — $(1+i)(-i)+2(1+i)=3+i$.

### 29 · `inner-product-on-functions-start-p1`

0 — The function $x$ is odd, so its integral on the symmetric interval is zero.

### 30 · `gram-matrix-start-p1`

0 — Their Gram matrix is $\begin{bmatrix}1&2\\2&4\end{bmatrix}$. Its determinant is zero, reflecting dependence.

### 31 · `orthogonality-and-orthogonal-bases-q1`

6 — $1+4+1=6$.

### 32 · `trigonometric-basis-start-p1`

0 — Their product is odd, so its integral on the symmetric interval is zero.

### 33 · `positive-definite-inner-products-q1`

5 — $6-1=5$.

### 34 · `norm-cauchy-angle-q1`

10 — Orthogonality gives $5+5=10$.

### 35 · `orthogonal-coordinates-start-p1`

2 — The coefficient is $\langle(4,3),(2,0)\rangle/\langle(2,0),(2,0)\rangle=8/4=2$.

### 36 · `projection-onto-line-start-p1`

3 — The projection is $(3,0)$; the residual $(0,4)$ is perpendicular to the axis.

### 37 · `gram-schmidt-fit-check`

8.0 — The mean time is 2. The residual is $(-2,0,2)$ and the squared entries sum to $4+0+4=8$.

### 38 · `orthogonal-complements-start-p1`

2 — The line has dimension 1, and $\dim U+\dim U^\perp=3$, leaving dimension 2.

### 39 · `projection-onto-subspace-fit-check`

4.5 — The constant costs 6 and the line costs 1.5. The reduction is $6-1.5=4.5$. For mean squared error the reduction would be 1.5.

### 40 · `radians-period-frequency-q3`

125 — $1000/8=125$.

### 41 · `calculus-quadratic-prerequisites-q3`

4 — Differentiate $4y+8$ to get $4$.

### 42 · `covariance-centering-whitening-q3`

1 — The two nonzero feature columns are dependent.

### 43 · `complex-polar-exponentials-q3`

0 — $1+i-1-i=0$.

### 44 · `network-and-input-output-models-q3`

3 — $A_{12}x_2=12/4=3$.

### 45 · `stochastic-matrices-and-markov-q3`

60 — $5q=3$.

### 46 · `four-fundamental-subspaces-q3`

6 — $2(3)=6$.

### 47 · `transition-and-affine-transformations-q3`

2 — The coordinates swap.

### 48 · `cumulative-algebra-checkpoint-q1`

3 — Adding gives $3x=9$.

### 49 · `visualizer-check`

(3,2) because the first row selects the second coordinate and the second row selects the first.

### 50 · `eigenvalues-eigenvectors-multiplicity-q4`

2 — Only the second coordinate is forced to zero; the first and third are free.

### 51 · `diagonalization-and-dynamics-q3`

26 — $27-1=26$.

### 52 · `hermitian-spectral-theorem-q3`

2 — $\lvert i\rvert^2+1=2$.

### 53 · `positive-definiteness-sylvester-q3`

0 — $(2-2)^2=0$.

### 54 · `cholesky-factorization-q3`

16 — $(2\cdot2)^2=16$.

### 55 · `mahalanobis-and-metric-learning-q3`

13 — $3^2+2^2=13$.

### 56 · `least-squares-with-qr-q3`

0 — The intercept column consists of ones.

### 57 · `functionals-and-ridge-q3`

4 — The prediction is the sum of the two coefficients.

### 58 · `singular-value-decomposition-q3`

2 — Exactly one singular value is discarded.

### 59 · `polynomial-approximation-by-projection-q3`

8 — Expand the square and integrate its even terms.

### 60 · `moore-penrose-pseudoinverse-q3`

18 — It is twice the square of three.

### 61 · `principal-component-analysis-q3`

3 — Take its inner product with the horizontal unit axis.

### 62 · `nonnegative-matrix-factorization-q3`

2 — The second column is twice the chosen basis column.

### 63 · `fourier-series-coefficients-q3`

16 — Square the amplitude 4 and multiply by the sine's squared norm.

### 64 · `dft-sampling-eeg-q3`

64 — It is half the sampling rate.

### 65 · `linear-programming-geometry-q3`

0 — The sum equals four.

### 66 · `simplex-slack-dual-q3`

10 — Multiply four by two and add two.

### 67 · `pivoting-and-iterative-solvers-q3`

8 — Read x from the starting vector.

### 68 · `power-method-q3`

4 — The second coordinate is multiplied by two twice.

### 69 · `ai-la-1-q1`

2 — Each column of $W$ produces one output in $XW$. Its four rows match the input features and its two columns determine the output width.

### 70 · `ai-la-2-q1`

2 — Each row corresponds to one output and each column to one input variable. The Jacobian has three rows and two columns.

### 71 · `ai-la-3-q1`

2 — Read only the first coordinate in the two equally likely outcomes. Its expectation is $(0+4)/2=2$.

### 72 · `ai-la-4-q1`

1 — Of the singular values 1 and 0.01, only the first exceeds 0.05. One direction survives.

### 73 · `ai-la-5-q1`

6 — Each query produces a weighted combination of four values. The weight matrix has six rows and four columns, so the output has six rows.
