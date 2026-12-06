"""Actual synthetic mixed-model fitting and proper univariate outcome MI."""
import json
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import statsmodels.api as sm
from scipy.special import expit

def mixed_example():
    rng=np.random.default_rng(20261206)
    n=48; times=np.tile(np.arange(4,dtype=float),n)
    person=np.repeat(np.arange(n),4)
    b=rng.normal(0,2,n)
    y=10+1.5*times+b[person]+rng.normal(0,1,len(times))
    data=pd.DataFrame(dict(person=person,time=times,y=y))
    fit=smf.mixedlm("y ~ time",data,groups=data["person"]).fit(reml=True,method="lbfgs")
    tau=float(fit.cov_re.iloc[0,0]); sigma=float(fit.scale)
    if not fit.converged or tau<=0 or sigma<=0:
        raise RuntimeError("Mixed model failed convergence or interior variance check")
    return dict(n_groups=n,n_records=len(data),converged=bool(fit.converged),
                fixed_intercept=float(fit.fe_params["Intercept"]),fixed_slope=float(fit.fe_params["time"]),
                tau2=tau,sigma2=sigma,icc=tau/(tau+sigma))

def missing_example(m=40,delta=0.0):
    # Fully observed x; outcome missing conditional on x only.
    # Proper posterior predictive draws under normal linear regression,
    # prior proportional to 1/sigma^2; no missing predictors.
    if m<2: raise ValueError("m must be >=2")
    rng=np.random.default_rng(20261207)
    x=rng.normal(size=300); X=sm.add_constant(x)
    truth=2+1.5*x+rng.normal(size=len(x))
    missing=rng.random(len(x))<expit(-.5+.8*x)
    observed=~missing
    Xo=X[observed]; yo=truth[observed]
    cc=sm.OLS(yo,Xo).fit()
    df=len(yo)-Xo.shape[1]
    _,R=np.linalg.qr(Xo,mode="reduced")
    estimates=[]; variances=[]
    for _ in range(m):
        sigma2=cc.ssr/rng.chisquare(df)
        beta=cc.params+np.sqrt(sigma2)*np.linalg.solve(R,rng.normal(size=Xo.shape[1]))
        completed=np.empty(len(x)); completed[observed]=yo
        completed[missing]=X[missing]@beta+rng.normal(0,np.sqrt(sigma2),missing.sum())+delta
        fit=sm.OLS(completed,X).fit()
        estimates.append(fit.params[1]); variances.append(fit.cov_params()[1,1])
    q=float(np.mean(estimates)); u=float(np.mean(variances)); b=float(np.var(estimates,ddof=1))
    total=u+(1+1/m)*b
    return dict(m=m,n=len(x),missing=int(missing.sum()),delta=delta,complete_case_slope=float(cc.params[1]),
                pooled_slope=q,within=u,between=b,total=total,se=float(np.sqrt(total)),
                true_simulation_slope=1.5)

if __name__=="__main__":
    mixed=mixed_example()
    assert mixed["n_groups"]==48 and 0<mixed["icc"]<1
    assert abs(mixed["fixed_slope"]-1.5)<.5
    results=[missing_example(delta=d) for d in (-1,0,1)]
    for r in results:
        assert 0<r["missing"]<r["n"] and r["between"]>=0 and r["total"]>=r["within"]>0
        np.testing.assert_allclose(r["total"],r["within"]+(1+1/r["m"])*r["between"])
    assert results[0]["pooled_slope"]<results[2]["pooled_slope"]
    np.testing.assert_allclose(missing_example()["pooled_slope"],results[1]["pooled_slope"])
    print(json.dumps(dict(mixed=mixed,imputation_sensitivity=results),indent=2))
    print("PASS: synthetic advanced model and imputation checks")
