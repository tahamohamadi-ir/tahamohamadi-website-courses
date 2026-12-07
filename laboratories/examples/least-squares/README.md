# Least-squares pilot / آزمایش برازش خطی

Data: x=(0,1,2), y=(1,3,5). Fit y=a+bx by ordinary least squares. b=sum((x-mean(x))(y-mean(y)))/sum((x-mean(x))²); a=mean(y)-b*mean(x). Result b=2, a=1, SSE=0. Perturb y and observe residuals. Identical x values make slope unidentifiable, so the pilot rejects them. Run locally: python laboratories/examples/least-squares/main.py. Browser execution not enabled yet.

داده‌های کوچک مصنوعی؛ شیب ۲، عرض از مبدأ ۱، مجموع مربعات باقیمانده صفر. با تغییر یکی از yها، باقیمانده‌ها را بررسی کنید. اگر همه xها برابر باشند شیب یکتا نیست. 
