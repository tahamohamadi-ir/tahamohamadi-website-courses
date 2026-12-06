* Synthetic examples only. Run in a fresh session without unsaved data.
DATA LIST FREE / score.
BEGIN DATA
8 9 10 10 11 11 12 12 12 13 13 14 14 15 15 16 16 17 18 24
END DATA.
FREQUENCIES VARIABLES=score /STATISTICS=MEAN MEDIAN STDDEV VARIANCE.
* Quartiles: use course median-of-halves convention manually.
DATA LIST FREE / side.
BEGIN DATA
-1 -1 -1 -1 -1 -1 -1 -1 1 1 1 1 1 1 1 1
END DATA.
COMPUTE score=12+side*SQRT(15).
T-TEST /TESTVAL=10 /VARIABLES=score /CRITERIA=CI(.95).
DATA LIST FREE / pre post.
BEGIN DATA
10 13
15 19
8 11
12 16
END DATA.
T-TEST PAIRS=post WITH pre (PAIRED) /CRITERIA=CI(.95).
DATA LIST FREE / sensor fault count.
BEGIN DATA
1 1 30
1 0 10
2 1 20
2 0 40
END DATA.
WEIGHT BY count.
CROSSTABS /TABLES=sensor BY fault /STATISTICS=CHISQ PHI /CELLS=COUNT EXPECTED ROW.
WEIGHT OFF.
* Read the Pearson Chi-Square row (not Continuity Correction).
DATA LIST FREE / grp y.
BEGIN DATA
1 2
1 3
1 4
2 4
2 5
2 6
3 6
3 7
3 8
END DATA.
ONEWAY y BY grp /STATISTICS DESCRIPTIVES HOMOGENEITY.
DATA LIST FREE / x y.
BEGIN DATA
1 4
2 4
3 7
4 8
5 12
END DATA.
REGRESSION /STATISTICS COEFF R ANOVA /DEPENDENT y /METHOD=ENTER x.
* Fixed training coefficients b0=1 b1=2, training baseline 7.
DATA LIST FREE / x y.
BEGIN DATA
2 6
4 8
5 10
END DATA.
COMPUTE err=y-(1+2*x).
COMPUTE baseerr=y-7.
COMPUTE ae=ABS(err).
COMPUTE se=err**2.
COMPUTE baseae=ABS(baseerr).
COMPUTE basese=baseerr**2.
DESCRIPTIVES VARIABLES=ae se baseae basese /STATISTICS=MEAN.
* Square roots of mean squared errors yield RMSE.
