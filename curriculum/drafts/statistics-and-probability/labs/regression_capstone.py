from statistics import mean, variance, correlation
from math import sqrt

# Synthetic teaching data, not empirical measurements.
train = [(1,4),(2,4),(3,7),(4,8),(5,12)]
test = [(2,6),(4,8),(5,10)]
x, y = zip(*train)
xb, yb = mean(x), mean(y)
sxx = sum((v-xb)**2 for v in x)
sxy = sum((a-xb)*(b-yb) for a,b in train)
b1 = sxy/sxx
b0 = yb-b1*xb
residuals = [b-b0-b1*a for a,b in train]
sse = sum(v*v for v in residuals)
sst = sum((v-yb)**2 for v in y)
se_slope = sqrt(sse/(len(x)-2)/sxx)
print("fit", b0, b1, "r", correlation(x,y), "SSE", sse, "R2", 1-sse/sst)
print("slope t", b1/se_slope, "CI", (b1-3.182*se_slope,b1+3.182*se_slope))
for name,predict in [("OLS",lambda a:b0+b1*a),("baseline",lambda a:yb)]:
    errors = [b-predict(a) for a,b in test]
    print(name, "MAE", mean(abs(v) for v in errors),
          "RMSE", sqrt(mean(v*v for v in errors)))
