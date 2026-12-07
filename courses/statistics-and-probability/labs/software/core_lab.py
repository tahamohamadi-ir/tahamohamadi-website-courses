"""Original synthetic examples, cross-check fixed reference answers."""
from pathlib import Path
import json
import numpy as np
from scipy import stats
import scipy
import statsmodels.api as sm
import statsmodels

def calculate():
    x=np.array([8,9,10,10,11,11,12,12,12,13,13,14,14,15,15,16,16,17,18,24])
    one=np.repeat([12-np.sqrt(15),12+np.sqrt(15)],8)
    before=np.array([10,15,8,12])
    after=np.array([13,19,11,16])
    test=stats.ttest_1samp(one,10)
    paired=stats.ttest_rel(after,before)
    # These are the same rows as in t_output_lab.sps.
    welch = stats.ttest_ind([10, 11, 12, 13, 14], [9, 12, 15, 18, 21, 24, 27], equal_var=False)
    paired_output = stats.ttest_rel([14, 13, 14, 11, 18], [10, 12, 11, 9, 13])
    welch_ci = welch.confidence_interval()
    paired_ci = paired_output.confidence_interval()
    chi=stats.chi2_contingency([[30,10],[20,40]],correction=False)
    a=stats.f_oneway([2,3,4],[4,5,6],[6,7,8])
    train=np.array([[1,4],[2,4],[3,7],[4,8],[5,12]])
    held=np.array([[2,6],[4,8],[5,10]])
    model=sm.OLS(train[:,1],sm.add_constant(train[:,0])).fit()
    err=held[:,1]-model.predict(sm.add_constant(held[:,0]))
    baseline=held[:,1]-np.mean(train[:,1])
    return dict(mean=np.mean(x),median=np.median(x),sample_variance=np.var(x,ddof=1),
      q1=np.median(x[:10]),q3=np.median(x[10:]),one_sample_t=test.statistic,
      paired_change=np.mean(after-before),paired_t=paired.statistic,
      welch_t=welch.statistic,welch_df=welch.df,welch_p=welch.pvalue,
      welch_lower=welch_ci.low,welch_upper=welch_ci.high,
      paired_output_t=paired_output.statistic,paired_output_df=paired_output.df,paired_output_p=paired_output.pvalue,
      paired_output_lower=paired_ci.low,paired_output_upper=paired_ci.high,
      pearson_chi2=chi.statistic,anova_f=a.statistic,anova_p=a.pvalue,
      intercept=model.params[0],slope=model.params[1],r2=model.rsquared,
      test_mae=np.mean(abs(err)),test_rmse=np.sqrt(np.mean(err**2)),
      baseline_mae=np.mean(abs(baseline)),baseline_rmse=np.sqrt(np.mean(baseline**2)))

if __name__=="__main__":
    expected=json.loads(Path(__file__).with_name("reference-results.json").read_text())
    actual=calculate()
    assert set(actual)==set(expected)
    for k,v in actual.items():
        np.testing.assert_allclose(v,expected[k],rtol=1e-9,atol=1e-10,err_msg=k)
    print("Versions:",np.__version__,scipy.__version__,statsmodels.__version__)
    print(json.dumps({k:float(v) for k,v in actual.items()},indent=2))
    print("PASS: core reference values")
