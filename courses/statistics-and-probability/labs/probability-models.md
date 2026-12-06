# آزمایشگاه فصل ۹ / Chapter 9 lab

Run `python labs/probability_models.py` from the draft folder (Python 3.10+, standard library). First calculate manually. All data are synthetic. Expected: geometric 9/64; hypergeometric 3/10; survival exp(−1); posterior (9,6), mean 3/5 and variance 3/200; logistic probabilities 1/4, 1/2, 3/4; factorial sums (18,32,8,8), F (9,16,4).

تمرین / Exercise: change p from 1/4 to 1/2 in the geometric example; calculate the change in mean waiting time (4 to 2). Compare a uniform Beta(1,1) prior with Beta(2,3) on the same seven successes (posterior means 2/3 and 3/5). Explain why this is a sensitivity analysis, not a way to select the most desirable answer. Explain why adding a constant to all factorial observations leaves the F ratios unchanged. The factorial function is a fixed teaching example, not a general ANOVA engine.
