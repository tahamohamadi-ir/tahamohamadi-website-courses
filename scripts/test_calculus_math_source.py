"""Lexical source checks for displayed mathematics (not a KaTeX compiler)."""
import json,re,unittest
from pathlib import Path
C=Path(__file__).resolve().parents[1]/"courses/calculus"
MATH=re.compile(r"\$\$([\s\S]*?)\$\$|(?<!\\)\$(?!\$)([^\n$]+?)(?<!\\)\$")
class CalculusMathSourceTests(unittest.TestCase):
    def test_math_delimiters_and_braces(self):
        manifest=json.loads((C/"course.json").read_text(encoding="utf-8"))
        count=locales=0
        for path in manifest["files"]:
            if not path.startswith("chapters/"):continue
            for lesson in (C/path).read_text(encoding="utf-8").split("@@@ lesson\n")[1:]:
                slug=lesson.splitlines()[0]
                fa,en=lesson.split("@@@ fa\n",1)[1].split("@@@ en\n",1)
                for lang,body in (("fa",fa),("en",en)):
                    locales+=1
                    body=re.sub(r"\x60\x60\x60[\s\S]*?\x60\x60\x60","",body)
                    with self.subTest(slug=slug,lang=lang):
                        self.assertIsNone(re.search(r"(?<!\\)\$",MATH.sub("",body)))
                        for match in MATH.finditer(body):
                            count+=1
                            expr=match.group(1) if match.group(1) is not None else match.group(2)
                            depth=0
                            for ch in expr:
                                if ch=="{":depth+=1
                                elif ch=="}":depth-=1
                                self.assertGreaterEqual(depth,0,expr)
                            self.assertEqual(depth,0,expr)
                            self.assertNotRegex(expr,r"[\u0600-\u06ff]")
        self.assertEqual(locales,142)
        self.assertGreaterEqual(count,682)

    def test_cauchy_precedes_lhopital(self):
        ch=(C/"chapters/02-derivatives-and-applications.lmd").read_text(encoding="utf-8")
        m=ch.split('slug: "mean-value-theorem"',1)[1].split("@@@ lesson\n",1)[0]
        self.assertIn("قضیه مقدار میانگین کوشی",m)
        self.assertIn("Cauchy's mean value theorem",m)
        self.assertEqual(m.count(r"[f(b)-f(a)]g'(\xi)=[g(b)-g(a)]f'(\xi)"),2)
