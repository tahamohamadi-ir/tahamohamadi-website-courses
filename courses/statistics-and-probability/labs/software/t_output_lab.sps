* Original synthetic data. Run in a new session without unsaved datasets.
* Independent test: compare group 1 minus group 2.
DATA LIST FREE / grp score.
BEGIN DATA
1 10
1 11
1 12
1 13
1 14
2 9
2 12
2 15
2 18
2 21
2 24
2 27
END DATA.
EXAMINE VARIABLES=score BY grp
 /PLOT=BOXPLOT NPPLOT
 /STATISTICS=DESCRIPTIVES.
T-TEST GROUPS=grp(1,2) /VARIABLES=score /CRITERIA=CI(.95).

* Paired test: each row is one participant; feedback minus silent.
DATA LIST FREE / feedback silent.
BEGIN DATA
14 10
13 12
14 11
11 9
18 13
END DATA.
COMPUTE change=feedback-silent.
EXAMINE VARIABLES=change
 /PLOT=BOXPLOT NPPLOT
 /STATISTICS=DESCRIPTIVES.
T-TEST PAIRS=feedback WITH silent (PAIRED) /CRITERIA=CI(.95).
T-TEST /TESTVAL=0 /VARIABLES=change /CRITERIA=CI(.95).
