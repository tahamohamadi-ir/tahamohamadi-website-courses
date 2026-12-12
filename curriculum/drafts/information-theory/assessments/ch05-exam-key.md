# پاسخ‌نامه و Rubric / Worked answer key — Chapter 5
100 points. Accept equivalent valid code trees, algebra and rounding (about 1e-4 for reported probabilities). Award partial credit for correct method; do not deduct twice for propagated arithmetic errors. معیار پیشنهادی برای خودآموزی، نه استاندارد رسمی دانشگاه.
## 1 — 15
FA: K=1/2+1/4+1/4=1 (4). A پیشوند B است (3). مجموعه پسوند اولیه {1} از 0 و 01؛ حذف پیشوند 1 از 11 دوباره {1} را می‌دهد. هیچ رشته تهی یا کدواژه‌ای در پسوندها نیست؛ چرخه بدون برخورد، UD (8).
EN: K=1 (4); A prefixes B (3); residual {1} repeats via 11; it neither contains a codeword nor reaches the empty word, hence UD (8).
## 2 — 20
FA: H=1.760964 (5). طول‌های شانون 1,3,3,4 و L=2.1 (5). ادغام 0.1+0.2=0.3، سپس 0.2+0.3=0.5 و 0.5+0.5=1؛ نمونه A=0,B=10,C=111,D=110 با انتخاب C در ادغام اول، L=1.8 (7). H≤1.8≤2.1 و کد ثابت 2 است؛ هافمن کم‌هزینه‌تر (3).
EN: entropy 1.760964 (5); Shannon lengths 1,3,3,4 and L=2.1 (5); merge 0.1+0.2, 0.2+0.3, 0.5+0.5; example A=0,B=10,C=111,D=110, L=1.8 (7); H≤1.8≤2.1 and fixed L=2 (3).
## 3 — 15
FA: |(k/12−1/4)log₂3|≤0.14 ⇒ k=2,3,4 (5). تعداد 66+220+495=781 و جرم جمع C(12,k)(1/4)^k(3/4)^(12−k)=0.683975 (6). برای نرخ R<H، ε<H−R انتخاب کنید؛ حداکثر 2^{nR} رشته درست، جرم بخش نوعی ≤2^{-n(H−R−ε)} و جرم غیرنوعی رو به صفر است (4).
EN: k=2,3,4 (5); count 781, mass 0.683975 (6); choose ε<H−R and bound correctly decoded typical mass by 2^{-n(H−R−ε)} plus vanishing atypical mass (4).
## 4 — 20
FA: سطرهای مشترک (0.595,0.105)، (0.045,0.255)؛ خروجی (0.64,0.36) (6). I=h₂(0.36)−h₂(0.15)=0.332843 (6). C=1−h₂(0.15)=0.390160؛ q=0.5 خروجی یکنواخت و H(Y)=1 (5). BEC ظرفیت 0.85، مدل متفاوت است (3).
EN: joint rows (0.595,0.105), (0.045,0.255), output (0.64,0.36) (6); I=0.332843 (6); C=0.390160 at q=0.5 since output entropy reaches one (5); BEC capacity 0.85, different error model (3).
## 5 — 20
FA: E شاخص خطا و تابع J,Y است. زنجیره H(J|Y)=H(E|Y)+H(J|E,Y). جمله اول ≤h₂(Pe)، دوم ≤Pe log₂(M−1)، پس فانو (8). پردازش داده J→X^n→Y^n و H(Y^n)≤ΣH(Y_i)، H(Y^n|X^n)=ΣH(Y_i|X_i)، پس I≤ΣI≤nC (7). log₂ M=90، nC=72؛ Pe≥1−73/90=17/90≈0.188889؛ کران پایین است نه مقدار واقعی (5).
EN: E is determined by J,Y; chain rule splits conditional entropy; first term ≤h₂(Pe), second ≤Pe log₂(M−1) (8). Data processing and entropy subadditivity/product law yield I≤ΣI≤nC (7). log₂ M=90 and nC=72; Pe≥17/90≈0.188889, a lower bound not actual error (5).
## 6 — 10
FA: padding=3، هفت بلوک همینگ، 49 بیت؛ تکرار 75 بیت (4). تکرار 0.00725000 و BLER همینگ 0.04438054 (4). نرخ‌ها و واحدهای بلوک یکسان نیستند؛ FER برای پیام (2).
EN: padding=3, seven Hamming blocks, 49 bits; repetition 75 (4). Repetition error 0.00725000, Hamming BLER 0.04438054 (4). Unequal rates/block sizes; FER is message-level (2).
## Remediation / مسیر جبران
1 → lessons 01–02; 2 → 03–04; 3 → 05; 4 → 06–07; 5 → 08; 6 → 09. Scores 85–100 strong, 70–84 targeted review, below 70 revisit prerequisites. Author-proposed thresholds only.
