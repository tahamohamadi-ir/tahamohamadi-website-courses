# برگه مرور فرمول‌ها

این برگه جایگزین فرض‌ها و اثبات‌های درس نیست. نمادگذاری مطابق دوره است.

## 1. توصیف و اندازه‌گیری

$$\bar x=\frac1n\sum_i x_i$$

میانگین عددی؛ n>0.

$$s^2=\frac{\sum_i(x_i-\bar x)^2}{n-1},\quad s=\sqrt{s^2}$$

نمونه n>1؛ نااریبی واریانس با فرض iid و واریانس متناهی.

$$IQR=Q_3-Q_1$$

قرارداد نصف‌ها؛ قرارداد نرم‌افزار را گزارش کن.

$$d_i=f_i/(nw_i)$$

ارتفاع هیستوگرام فراوانی نسبی برای عرض w_i مثبت.

## 2. احتمال

$$P(A^c)=1-P(A),\quad P(A\cup B)=P(A)+P(B)-P(A\cap B)$$

اجتماع شامل اشتراک.

$$P(A\mid B)=P(A\cap B)/P(B)$$

شرط P(B)>0.

$$P(A\cap B)=P(A)P(B)$$

شرط استقلال دو پیشامد.

$$\binom nr=\frac{n!}{r!(n-r)!}$$

انتخاب بدون ترتیب و تکرار.

$$P(H\mid E)=\frac{P(E\mid H)P(H)}{\sum_i P(E\mid H_i)P(H_i)}$$

افراز مثبت‌احتمال شامل H؛ مخرج مثبت.

## 3. توزیع‌ها

$$F(x)=P(X\le x),\quad P(a<X\le b)=F(b)-F(a)$$

CDF برای هر توزیع.

$$p_X(k)=P(X=k),\quad\sum_k p_X(k)=1$$

PMF گسسته.

$$P(a<X<b)=\int_a^b f(x)\,dx$$

مدل دارای چگالی.

$$P(X=k)=\binom nk p^k(1-p)^{n-k}$$

دوجمله‌ای: n آزمون مستقل با p مشترک.

$$P(X=k)=e^{-\lambda}\lambda^k/k!$$

پواسون λ>0؛ k صحیح نامنفی.

$$z=(x-\mu)/\sigma$$

σ>0؛ استانداردسازی به تنهایی نرمال‌سازی نیست.

## 4. گشتاور و نمونه‌گیری

$$E[X]=\sum_x xp(x),\quad Var(X)=E[X^2]-E[X]^2$$

امید مطلقاً متناهی؛ برای واریانس گشتاور دوم متناهی.

$$Cov(X,Y)=E[XY]-E[X]E[Y]$$

گشتاورهای دوم متناهی.

$$Var(aX+bY)=a^2Var(X)+b^2Var(Y)+2abCov(X,Y)$$

کوواریانس را فراموش نکن.

$$SE(\bar X)=\sigma/\sqrt n$$

iid؛ برای داده وابسته لزوماً معتبر نیست.

$$P(|\bar X-\mu|\ge\epsilon)\le\sigma^2/(n\epsilon^2)$$

iid و واریانس متناهی، ε>0.

$$\sqrt n(\bar X-\mu)/\sigma\xrightarrow{d}N(0,1)$$

CLT کلاسیک iid با واریانس مثبت متناهی.

## 5. برآورد

$$Bias(T)=E[T]-\theta,\quad MSE=Var(T)+Bias(T)^2$$

گشتاور دوم متناهی.

$$\hat p_{MLE}=k/n$$

برنولی iid و n>0.

$$\bar X\pm z_{1-\alpha/2}\sigma/\sqrt n$$

نرمال iid و σ معلوم؛ یا تقریب توجیه‌شده.

$$\bar X\pm t_{n-1,1-\alpha/2}s/\sqrt n$$

نرمال iid و σ ناشناخته، s>0.

$$\frac{\hat p+z^2/(2n)\pm z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n}$$

ویلسون تقریبی برای نسبت دوجمله‌ای؛ z بحرانی.

## 6. آزمون فرضیه

$$t=(\bar X-\mu_0)/(s/\sqrt n)$$

تک‌نمونه‌ای، df=n−1 تحت مدل نرمال iid.

$$t=\frac{\bar X_1-\bar X_2-\Delta_0}{\sqrt{v_1+v_2}},\quad v_i=s_i^2/n_i$$

Welch برای گروه مستقل؛ df تقریبی در درس ۶.۵.

$$Power(\delta)=1-\Phi(z_{1-\alpha}-\delta\sqrt n/\sigma)$$

فقط آزمون راست‌طرفه z با σ معلوم و iid نرمال.

$$\alpha/m$$

Bonferroni با p معتبر؛ Holm آستانه ترتیبی دارد.

$$d=(\bar X_1-\bar X_2)/s_p,\quad d_z=\bar D/s_D$$

به ترتیب گروه مستقل با SD تجمیعی و طرح زوجی؛ مقیاس‌ها متفاوت‌اند.

## 7. رگرسیون

$$b_1=S_{xy}/S_{xx},\quad b_0=\bar y-b_1\bar x$$

OLS ساده با عرض از مبدأ و Sxx>0.

$$e_i=y_i-\hat y_i,\quad SSE=\sum e_i^2,\quad R^2=1-SSE/SST$$

SST>0؛ R² آزمون ممکن است منفی باشد.

$$s_e=\sqrt{SSE/(n-2)},\quad h_0=1/n+(x_0-\bar x)^2/S_{xx}$$

مدل ساده n>2؛ اهرم پیش‌بین.

$$\hat y_0\pm t_*s_e\sqrt{h_0},\quad \hat y_0\pm t_*s_e\sqrt{1+h_0}$$

CI میانگین و PI فردی؛ مدل کلاسیک نرمال، t* با df=n−2.

$$MAE=\frac{\sum|e_i|}{n},\quad RMSE=\sqrt{\frac{\sum e_i^2}{n}}$$

خطای داده آزمون با مدل تثبیت‌شده.
