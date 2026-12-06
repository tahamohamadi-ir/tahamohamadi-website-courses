# Base R only. Synthetic course examples.
x <- c(8,9,10,10,11,11,12,12,12,13,13,14,14,15,15,16,16,17,18,24)
one <- rep(c(12-sqrt(15),12+sqrt(15)), each=8)
before <- c(10,15,8,12); after <- c(13,19,11,16)
tt <- t.test(one,mu=10); pt <- t.test(after,before,paired=TRUE)
chi <- chisq.test(matrix(c(30,10,20,40),nrow=2,byrow=TRUE),correct=FALSE)
anova <- summary(aov(y~g,data=data.frame(y=c(2,3,4,4,5,6,6,7,8),g=factor(rep(1:3,each=3)))))[[1]]
train <- data.frame(x=1:5,y=c(4,4,7,8,12))
held <- data.frame(x=c(2,4,5),y=c(6,8,10))
fit <- lm(y~x,train); err <- held$y-predict(fit,held); base <- held$y-mean(train$y)
actual <- c(mean(x),median(x),var(x),median(x[1:10]),median(x[11:20]),
 unname(tt$statistic),mean(after-before),unname(pt$statistic),unname(chi$statistic),
 anova[1,"F value"],anova[1,"Pr(>F)"],unname(coef(fit)),summary(fit)$r.squared,
 mean(abs(err)),sqrt(mean(err^2)),mean(abs(base)),sqrt(mean(base^2)))
expected <- c(13.5,13,255/19,11,15.5,2,3.5,3.5/sqrt(1/12),50/3,12,.008,
 1,2,10/11,1,1,5/3,sqrt(11/3))
stopifnot(isTRUE(all.equal(unname(actual),expected,tolerance=1e-9)))
print(actual); print(R.version.string); cat("PASS: core reference values\n")
