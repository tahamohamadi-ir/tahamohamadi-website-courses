# Logic lab / آزمایشگاه منطق

Python 3.10+; no external dependencies. Run `python labs/logic_lab.py` from the course directory. Four rows, XOR true twice, then all finite checks passed. Change the implication to `p or q` and explain the counterexample; restore original. Extend to three variables, produce eight rows and test a De Morgan identity. Finite checks do not replace proofs over infinite domains.

چهار حالت را اجرا کن، تفاوت عطف و فصل و شرطی را ببین؛ یک تغییر عمدی در شرطی ایجاد کن و مثال نقض پیدا کن. سپس نسخه صحیح را برگردان و برای سه متغیر توسعه بده.

## Sets and functions / مجموعه‌ها و توابع

Run `python labs/sets_functions_lab.py` from the course directory. Expected sizes: power set 8, union 4, product 9, range [0,1,4]. Extend the square map's codomain to {0,1,4} and verify that it becomes onto but not injective. Prove the integer enumeration and its inverse symbolically; finite assertions alone do not prove infinite claims.

هم‌دامنه تابع مربع را به {0,1,4} تغییر بده و پوشایی بدون تزریق را بررسی کن. وارون شمارش اعداد صحیح را جبری ثابت کن.

## Induction and recursion / استقرا و بازگشت

Run `python labs/induction_recursion_lab.py`. Expected S(5)=15, a₂=22, a₃=67 and 3 leaves in the example with 2 internal nodes. The recursive sum checks invalid input; examples use n≤50 because Python has a finite recursion limit. Extend with an iterative sum, compare exact results and prove equality. Deliberately change the recurrence base in a copy and find the smallest failing test. Prove the ranking decrease and postcondition separately. No third-party packages required.

نسخه حلقه‌ای مجموع را پیاده کن و برابری آن را اثبات کن؛ تست متناهی جای اثبات را نمی‌گیرد.

## Number theory / نظریه اعداد

Run `python labs/number_theory_lab.py` (standard library only). Extended Euclid, inverses, linear congruences, generalized two-modulus CRT and factorization are implemented from definitions. Bounded exhaustive comparisons verify results against enumeration and standard gcd/lcm. Extend the CRT to a list by merging pairs; prove the period invariant and test an inconsistent system. Use Python `pow(a,k,m)` for fast modular exponentiation and compare with repeated squaring. These pedagogical routines are not constant-time or suitable for production cryptography.

الگوریتم ادغام چند پیمانه را بساز و دستگاه ناسازگار را آزمایش کن. تست متناهی جای اثبات را نمی‌گیرد و کد آموزشی برای رمزنگاری عملی مناسب نیست.

## Counting and combinatorics / شمارش و ترکیبیات

Run `python labs/counting_lab.py` using Python 3.10+ and its standard library. The lab compares exact formulas with exhaustive enumeration on small inputs, checks derangements, allocation vectors, binomial coefficients and the sharp pigeonhole bound. Extend it to compare bounded allocations using inclusion–exclusion, then explain why enumerating factorially many permutations is inappropriate for large n. Expected: C(7,3)=35, P(6,3)=120, D(5)=44, constrained allocations=15.

تعداد جواب‌ها را با شمارش مستقیم و فرمول دقیق مقایسه کن؛ سپس کران بالای دو ظرف را به کمک شمول و عدم شمول اعمال کن. پیچیدگی شمارش تمام جایگشت‌ها را توضیح بده.

## Relations and orders / روابط و ترتیب‌ها

Run `python labs/relations_lab.py` using the standard library. The lab enumerates all 512 binary relations on three vertices and compares Warshall with independent traversal, both with and without zero-length reachability. It reconstructs every three-element partial order from its covers and checks Bell numbers and power-set covers. Extend it to print each intermediate matrix for a four-vertex chain; compare direct prerequisites and all indirect prerequisites, then explain why cyclic dependencies cannot be a strict partial order. Finite tests complement proofs.

ماتریس هر مرحله وارشال را چاپ کن و رابطه پیش‌نیاز مستقیم و غیرمستقیم را مقایسه کن؛ وابستگی چرخه‌دار را جداگانه تحلیل کن.

## Graphs and trees / گراف‌ها و درخت‌ها

Run `python labs/graphs_lab.py`. It checks all 1024 labelled simple graphs on five vertices using independent distance relaxation, exhaustive two-coloring and edge-trail search; Kruskal is compared with all spanning trees on connected four-vertex graphs. DFS is also checked against BFS reachability. BFS sorts neighbors for deterministic demonstrations; the linear-time bound assumes traversal of an existing unsorted or presorted adjacency list without sorting during traversal. Extend with vertex deletion for cut vertices, and an exact coloring search for small graphs. The exhaustive oracle is intentionally limited to small instances; do not use it as a scalable graph algorithm.

آزمون رأس برشی را اضافه کن و ترتیب پیمایش DFS را بررسی کن؛ سپس تفاوت جواب حریصانه و کمینه را با شمارش رنگ‌ها روی گراف کوچک بررسی کن.

## Recurrences and algorithms / بازگشت و الگوریتم

Run `python labs/recurrences_lab.py`. Compare recurrence iteration with exact closed forms and count recurrence-tree costs. The instrumented lower-bound search checks invariants at every iteration against the standard-library `bisect_left` on all nondecreasing arrays of length 0–8 over integers −2 through 2 and targets −3 through 3. Assertions add overhead and are not part of the uninstrumented logarithmic algorithm. Extend the lab with a non-instrumented search and compare comparison counts rather than hardware-dependent elapsed time.

رابطه‌های بازگشتی را با فرمول بسته مقایسه کن؛ سپس جست‌وجوی دودویی را بدون آزمون‌های تشخیصی داخل حلقه پیاده‌سازی کن و شمار مقایسه‌ها را بسنج.

## Boolean algebra and discrete probability / جبر بولی و احتمال گسسته

Run `python labs/boolean_probability_lab.py` using the standard library. Exact rational arithmetic checks Boolean identities, NAND-only XOR, full adder, all 65,536 pairs of eight-bit numbers, Bayes including zero-mass rejection, binomial and hypergeometric probability masses against exhaustive enumeration, and moments. Extend with a seeded simulation and compare empirical frequencies to exact masses; report sample size and sampling assumptions. These finite checks complement proofs and do not validate real-world detector performance.

با شبیه‌سازی دارای seed، فراوانی تجربی را با جرم دقیق مقایسه و اندازه نمونه و فرض استقلال را ذکر کن.

## Final capstones / پروژه‌های نهایی

Run `python labs/capstone_lab.py`; validates Kahn and critical path against exhaustive path lengths on 1024 edge subsets of a fixed five-vertex topological order; validates DP reconstruction against exhaustive subset enumeration on 2816 cases. Not an exhaustive test of arbitrary labelled DAGs. Start with [FA](CAPSTONE.fa.md) or [EN](CAPSTONE.en.md) specification and rubric before consulting the reference code.
