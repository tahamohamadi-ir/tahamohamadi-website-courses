"""Unit tests for scripts/quality_audit.py."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from quality_audit import audit_lesson, audit_path


def _sample_lesson(fa: str, en: str, concepts=None, kind="lesson"):
    return {
        "meta": {
            "slug": "sample-lesson",
            "chapter": "ch1",
            "kind": kind,
            "concepts": concepts if concepts is not None else ["function"],
        },
        "fa": fa,
        "en": en,
    }


class QualityAuditTests(unittest.TestCase):
    def test_clean_lesson_has_zero_findings(self):
        fa = """## پیش‌بینی

فرض کن حسگری فقط ورودی‌های نامنفی را می‌پذیرد.

:::predict[آیا هر ورودی مجاز دقیقاً یک خروجی دارد؟]
```quiz
id: q-p1
type: tf
answer: true
prompt: "در یک تابع، هر ورودی مجاز دقیقاً یک خروجی مشخص دارد."
explain: "یکتا بودن خروجی شرط اصلی تعریف تابع است."
```

:::reveal
اگر یک ورودی دو خروجی مختلف تولید کند، رابطه دیگر تابع نیست؛ برای همین در تعریف :term[تابع]{id=function} بر یکتایی خروجی تأکید می‌کنیم.
:::
:::

## شهود و نمودار

:::stage
```widget plot
id: s1
fns: ["sqrt(x-a)"]
params: { a: [0, 4, 1, 2] }
x: [0, 8]
y: [0, 3]
caption: "اسلایدر $a$ را جابه‌جا کن و ببین نقطهٔ شروع نمودار روی محور افقی کجا می‌رود."
alt: "نمودار رادیکال $x-a$ که از نقطهٔ $(a,0)$ به سمت راست بالا می‌رود."
```
:::

## جمع‌بندی

:::summary
- دامنه را پیش از هر محاسبه‌ای مشخص کن.
- خروجی هر ورودی مجاز باید یکتا باشد.
:::

```cards
- id: c1
  kind: why
  q: "چرا $x=1$ در دامنهٔ $\\sqrt{x-2}$ نیست؟"
  a: "چون زیر رادیکال منفی می‌شود و عدد حقیقی نمی‌دهد."
- id: c2
  kind: apply
  q: "دامنهٔ $f(x)=1/(x-3)$ کدام مجموعه است؟"
  a: "همهٔ اعداد حقیقی به جز $x=3$."
```
"""
        en = """## Predict

Suppose a sensor accepts only non-negative inputs.

:::predict[Does every valid input produce one output?]
```quiz
id: q-p1
prompt: "In a function, each allowed input maps to a single well-defined output."
explain: "A unique output per input is the defining condition of a function."
```

:::reveal
If one input produced two different outputs, the mapping would fail the function rule. Checking the allowed domain keeps the output unambiguous.
:::
:::

## Intuition and plot

:::stage
```widget plot
id: s1
caption: "Move the slider $a$ and watch where the curve begins on the horizontal axis."
alt: "Graph of the square root of x minus a rising to the right from point (a, 0)."
```
:::

## Summary

:::summary
- Check the domain before evaluating a formula.
- Every allowed input produces exactly one output.
:::

```cards
- id: c1
  q: "Why is $x=1$ excluded from the domain of $\\sqrt{x-2}$?"
  a: "Because $1-2=-1$ is negative under an even root."
- id: c2
  q: "What is the domain of $f(x)=1/(x-3)$?"
  a: "All real numbers except $x=3$."
```
"""
        findings = audit_lesson(_sample_lesson(fa, en), filename="test.lmd", glossary_slugs={"function"})
        self.assertEqual(findings, [])

    def test_flags_duplications_telegraphic_unicode_and_register(self):
        fa = """## شهود

نمودار √(x−2) از x=2 شروع می شود و برای x<2 خروجی ندارد.

:::predict
```quiz
id: q-p1
type: tf
answer: false
prompt: "سود در (1,4)؟"
explain: "این یک جمله توضیحی برای آزمایش است."
```

:::reveal
این یک جمله توضیحی برای آزمایش است.
:::
:::

:::stage
```widget plot
id: s1
fns: ["sqrt(x-2)"]
x: [0, 8]
caption: "نمودار √(x−2) از x=2 شروع می شود و برای x<2 خروجی ندارد."
alt: "نمودار √(x−2) از x=2 شروع می شود و برای x<2 خروجی ندارد."
```
:::

فرض کنید جدول را ببینید و مقدار آن را تعیین کنید.

:::summary
- **دامنه چیست؟** همه ورودی های مجاز.
- **برد چیست؟** همه خروجی های واقعی.
:::

```cards
- id: c1
  kind: why
  q: "دامنه چیست؟"
  a: "همه ورودی های مجاز."
- id: c2
  kind: apply
  q: "برد چیست؟"
  a: "همه خروجی های واقعی."
```
"""
        en = """## Intuition

This concept plays a crucial role in modern calculus and is not just algebra, but geometry.
"""
        findings = audit_lesson(_sample_lesson(fa, en), filename="bad.lmd", glossary_slugs={"function"})
        codes = {f.code for f in findings}
        self.assertIn("DUP_CAP_ALT", codes)
        self.assertIn("DUP_PROSE_CAP", codes)
        self.assertIn("DUP_SUMMARY_CARDS", codes)
        self.assertIn("DUP_REVEAL_EXPLAIN", codes)
        self.assertIn("TELEGRAPHIC_QUIZ", codes)
        self.assertIn("UNICODE_MATH", codes)
        self.assertIn("NO_TERM_LINK", codes)
        self.assertIn("REGISTER_DRIFT", codes)
        self.assertIn("ZWNJ_ISSUE", codes)
        self.assertIn("AI_PROSE_TELL", codes)

    def test_audit_path_on_single_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            cdir = Path(tmp) / "demo"
            (cdir / "chapters").mkdir(parents=True)
            (cdir / "glossary.lmd").write_text(
                "@@@ bundle\nversion: 2\ncourse: demo\n@@@\n@@@ glossary\nterms:\n  - slug: foo\n    fa: فو\n    en: Foo\n    def_fa: 'توضیح'\n    def_en: 'Desc'\n@@@\n",
                encoding="utf-8",
            )
            ch = cdir / "chapters" / "01-ch1.lmd"
            ch.write_text(
                "@@@ bundle\nversion: 2\ncourse: demo\n@@@\n"
                "@@@ chapter\nslug: ch1\nposition: 1\n@@@\n@@@ fa\ntitle: فصل\n@@@\n@@@ en\ntitle: Ch\n@@@\n"
                "@@@ lesson\nslug: l1\nchapter: ch1\nconcepts: [foo]\n@@@\n"
                "@@@ fa\ntitle: درس\n@@@\n## شروع\n\nاین :term[فو]{id=foo} را ببین.\n"
                "@@@ en\ntitle: Lesson\n@@@\n## Start\n\nInspect this concept.\n",
                encoding="utf-8",
            )
            res = audit_path(ch)
            self.assertEqual(res.files_checked, 1)
            self.assertEqual(res.lessons_checked, 1)
            self.assertEqual(res.findings, [])


if __name__ == "__main__":
    unittest.main()
