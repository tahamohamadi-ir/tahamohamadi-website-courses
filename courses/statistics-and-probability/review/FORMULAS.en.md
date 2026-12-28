# Formula reference

This sheet does not replace assumptions and derivations in the lessons. Notation follows the course.

## 1. Description and measurement

$$\bar x=\frac1n\sum_i x_i$$

Numerical mean; n>0.

$$s^2=\frac{\sum_i(x_i-\bar x)^2}{n-1},\quad s=\sqrt{s^2}$$

Sample n>1; variance unbiased under iid finite variance.

$$IQR=Q_3-Q_1$$

Median-of-halves convention; report software convention.

$$d_i=f_i/(nw_i)$$

Relative-frequency histogram height for positive width.

## 2. Probability

$$P(A^c)=1-P(A),\quad P(A\cup B)=P(A)+P(B)-P(A\cap B)$$

Inclusive union.

$$P(A\mid B)=P(A\cap B)/P(B)$$

Requires P(B)>0.

$$P(A\cap B)=P(A)P(B)$$

Independence criterion.

$$\binom nr=\frac{n!}{r!(n-r)!}$$

Unordered, without repetition.

$$P(H\mid E)=\frac{P(E\mid H)P(H)}{\sum_i P(E\mid H_i)P(H_i)}$$

Positive-probability partition containing H; positive denominator.

## 3. Distributions

$$F(x)=P(X\le x),\quad P(a<X\le b)=F(b)-F(a)$$

CDF for any law.

$$p_X(k)=P(X=k),\quad\sum_k p_X(k)=1$$

Discrete PMF.

$$P(a<X<b)=\int_a^b f(x)\,dx$$

Density model.

$$P(X=k)=\binom nk p^k(1-p)^{n-k}$$

Binomial: n independent common-p trials.

$$P(X=k)=e^{-\lambda}\lambda^k/k!$$

Poisson λ>0; nonnegative integer k.

$$z=(x-\mu)/\sigma$$

σ>0; standardizing does not imply normality.

## 4. Moments and sampling

$$E[X]=\sum_x xp(x),\quad Var(X)=E[X^2]-E[X]^2$$

Absolute integrability; finite second moment for variance.

$$Cov(X,Y)=E[XY]-E[X]E[Y]$$

Finite second moments.

$$Var(aX+bY)=a^2Var(X)+b^2Var(Y)+2abCov(X,Y)$$

Include covariance.

$$SE(\bar X)=\sigma/\sqrt n$$

iid; not generally valid for dependent data.

$$P(|\bar X-\mu|\ge\epsilon)\le\sigma^2/(n\epsilon^2)$$

iid finite variance, ε>0.

$$\sqrt n(\bar X-\mu)/\sigma\xrightarrow{d}N(0,1)$$

Classical iid CLT with positive finite variance.

## 5. Estimation

$$Bias(T)=E[T]-\theta,\quad MSE=Var(T)+Bias(T)^2$$

Finite second moment.

$$\hat p_{MLE}=k/n$$

iid Bernoulli n>0.

$$\bar X\pm z_{1-\alpha/2}\sigma/\sqrt n$$

iid normal known σ; or justified approximation.

$$\bar X\pm t_{n-1,1-\alpha/2}s/\sqrt n$$

iid normal unknown σ, s>0.

$$\frac{\hat p+z^2/(2n)\pm z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n}$$

Approximate Wilson binomial interval; critical z.

## 6. Hypothesis tests

$$t=(\bar X-\mu_0)/(s/\sqrt n)$$

One-sample, df=n−1 under iid normal model.

$$t=\frac{\bar X_1-\bar X_2-\Delta_0}{\sqrt{v_1+v_2}},\quad v_i=s_i^2/n_i$$

Welch independent groups; approximate df in lesson 6.5.

$$Power(\delta)=1-\Phi(z_{1-\alpha}-\delta\sqrt n/\sigma)$$

Right-sided known-σ iid normal z test only.

$$\alpha/m$$

Bonferroni with valid p-values; Holm uses sequential thresholds.

$$d=(\bar X_1-\bar X_2)/s_p,\quad d_z=\bar D/s_D$$

Independent pooled SD and paired design respectively; scales differ.

## 7. Regression

$$b_1=S_{xy}/S_{xx},\quad b_0=\bar y-b_1\bar x$$

Simple OLS with intercept and Sxx>0.

$$e_i=y_i-\hat y_i,\quad SSE=\sum e_i^2,\quad R^2=1-SSE/SST$$

SST>0; test R² can be negative.

$$s_e=\sqrt{SSE/(n-2)},\quad h_0=1/n+(x_0-\bar x)^2/S_{xx}$$

Simple model n>2; predictor leverage factor.

$$\hat y_0\pm t_*s_e\sqrt{h_0},\quad \hat y_0\pm t_*s_e\sqrt{1+h_0}$$

Mean CI and individual PI; classical normal model, t* df=n−2.

$$MAE=\frac{\sum|e_i|}{n},\quad RMSE=\sqrt{\frac{\sum e_i^2}{n}}$$

Held-out errors from frozen model.

## 8. Applied inference supplement

$$X^2=\sum (O-E)^2/E$$

Positive expected counts; valid null model and approximation.

$$E_{ij}=R_iC_j/N,\quad df=(r-1)(c-1)$$

Contingency independence; positive margins and independent units.

$$V=\sqrt{X^2/[N\min(r-1,c-1)]}$$

Cramér's V based on Pearson statistic.

$$F=\frac{SS_B/(k-1)}{SS_W/(N-k)},\quad\eta^2=SS_B/SS_T$$

Classical ANOVA; independent normal common-variance model for exact inference.

$$U_1=R_1-n_1(n_1+1)/2$$

Pooled ranks; reference method appropriate to ties.

$$X^TX\hat\beta=X^Ty$$

OLS; full rank for unique solution. QR or SVD for computation.

$$n_{\rm each}\approx\left\lceil2\left[(z_{1-\alpha/2}+z_{1-\beta})\sigma/\delta\right]^2\right\rceil$$

Approximate independent two-sided z planning with equal groups and known common σ; verify exact power.

## 9. Extended models

$$P(X=k)=(1-p)^{k-1}p$$

Geometric first-success number; iid Bernoulli.

$$P(Y=k)=\frac{\binom Kk\binom{N-K}{n-k}}{\binom Nn}$$

Hypergeometric; simple random sample without replacement.

$$E[T]=a/\lambda,\quad Var(T)=a/\lambda^2$$

Gamma shape a, rate λ.

$$p\mid x\sim Beta(a+k,b+n-k)$$

Beta prior, conditionally independent Bernoulli model.

$$p(x)=1/(1+e^{-\eta}),\quad OR=e^{\beta_1}$$

Logistic; one-unit OR holding other predictors fixed.

$$(m_{11}-m_{01})-(m_{10}-m_{00})$$

Difference-of-differences interaction in 2×2.

## 10. Longitudinal and missing data

$$df_1=k-1,\quad df_2=(n-1)(k-1)$$

Complete one-factor repeated ANOVA; sphericity and classical assumptions.

$$ICC=\tau^2/(\tau^2+\sigma^2)$$

Simple random-intercept model, independent constant-variance residuals.

$$\hat b_i=\frac{m\tau^2}{m\tau^2+\sigma^2}\bar r_i$$

Known parameters, simple Gaussian model.

$$T=\bar U+(1+1/m)B,\quad SE=\sqrt T$$

Scalar Rubin rules; proper imputation and compatible model.

## 11

$$I_n(\theta)=nI_1(\theta)$$

Fisher information for regular iid samples

## 12

$$C_p=(USL-LSL)/(6\sigma)$$

Stable process capability using within-process SD, ignoring centering

## 13

$$(n-1)S^2/\sigma^2 \sim \chi^2_{n-1}$$

Normal iid sample with divisor n−1 for sample variance

## 14

$$r_s=\mathrm{cor}(R_X,R_Y)$$

Spearman with average tied ranks and nonconstant rankings

## 15

$$D=(\mu_{A,2}-\mu_{A,1})-(\mu_{B,2}-\mu_{B,1})$$

Two-group two-time interaction on the additive scale

## 16

$$t=(\bar d-\delta_0)/(s_d/\sqrt n)$$

SPSS paired test with n complete pairs and iid normal differences of positive variance

## 17

$$t=(\bar x-\bar y)/\sqrt{s_x^2/n_x+s_y^2/n_y}$$

Python Welch statistic for independent samples under equal null means and positive standard error

## 18

$$\hat y_0=\hat\beta_0+\hat\beta_1 x_0$$

R simple regression point prediction with intercept within observed support
