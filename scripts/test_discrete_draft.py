"""Regression checks for the authored discrete mathematics chapters."""
import json,re,runpy,unittest
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]
C=ROOT/"courses/discrete-mathematics"
class DiscreteDraftTests(unittest.TestCase):
    def test_localized_term_links_resolve_to_glossary(self):
        manifest = json.loads((C / "course.json").read_text(encoding="utf-8"))
        glossary = (C / "glossary.lmd").read_text(encoding="utf-8")
        terms = yaml.safe_load(glossary.split("@@@ glossary\n", 1)[1].split("\n@@@", 1)[0])["terms"]
        entries = {term["slug"]: term for term in terms}
        for path in manifest["files"]:
            if not path.startswith("chapters/"):
                continue
            text = (C / path).read_text(encoding="utf-8")
            for locale, body in re.findall(r"^@@@ (fa|en)\n(.*?)(?=^@@@ (?:fa|en|lesson|chapter)\n|\Z)", text, re.M | re.S):
                directives = re.findall(r":term\[[^\]\n]+\]\{([^}\n]+)\}", body)
                self.assertEqual(len(directives), body.count(":term["), path)
                for attrs in directives:
                    with self.subTest(path=path, locale=locale, attrs=attrs):
                        match = re.fullmatch(r"id=([a-z0-9]+(?:-[a-z0-9]+)*)", attrs)
                        self.assertIsNotNone(match)
                        slug = match.group(1)
                        self.assertIn(slug, entries)
                        self.assertTrue(entries[slug][locale].strip())
                        self.assertTrue(entries[slug][f"def_{locale}"].strip())

    def test_inventory_and_answers(self):
        manifest=json.loads((C/"course.json").read_text(encoding="utf-8"))
        plan=json.loads((C/"curriculum.json").read_text(encoding="utf-8"))
        chapters=[p for p in manifest["files"] if p.startswith("chapters/")]
        authored=[l["slug"] for c in plan["chapters"] for l in c["lessons"] if l["status"]=="authored"]
        texts=[(C/p).read_text(encoding="utf-8") for p in chapters]
        found=[s for text in texts for s in re.findall(r'^@@@ lesson\nslug: "([^"]+)"',text,re.M)]
        self.assertEqual(found,authored)
        self.assertEqual(len(found),67)
        keys={}
        for text in texts:
            for lesson in text.split("@@@ lesson\n")[1:]:
                fa,en=lesson.split("@@@ fa\n",1)[1].split("@@@ en\n",1)
                for block in re.findall(r"\x60\x60\x60quiz\n([\s\S]*?)\n\x60\x60\x60",fa):
                    v=yaml.safe_load(block);keys[v["id"]]=v["answer"]
                expected_quizzes=18 if 'slug: "discrete-diagnostic-review"' in lesson.split("@@@ fa\n",1)[0] else 4 if 'slug: "discrete-cumulative-exam"' in lesson.split("@@@ fa\n",1)[0] else 5 if any(f'chapter: "ch{i}"' in lesson.split("@@@ fa\n",1)[0] for i in (5,6,7,8,9,10)) else 4
                self.assertEqual(fa.count("\x60\x60\x60quiz\n"),expected_quizzes)
                self.assertEqual(en.count("\x60\x60\x60quiz\n"),expected_quizzes)
                self.assertEqual(fa.count("\x60\x60\x60widget formula\n"),1)
                self.assertEqual(en.count("\x60\x60\x60widget formula\n"),1)
        self.assertEqual(len(keys),320)
        self.assertEqual(keys["ch1-l06-q3"],2*1*3+1+3)
        self.assertEqual(keys["ch1-l02-q1"],2**4)
        self.assertEqual(keys["ch1-l07-q2"],(-5)*(-4))
        self.assertEqual(keys['ch2-l01-q3'],2**3-1)
        self.assertEqual(keys['ch2-l02-q3'],8+6-2*3)
        self.assertEqual(keys['ch2-l03-q3'],2*3*4)
        self.assertEqual(keys['ch2-l04-q3'],len({n for n in range(-2,3) if n*n in {0,4}}))
        self.assertEqual(keys['ch2-l06-q3'],-3+7)
        self.assertEqual(keys['ch2-l07-q3'],2*4)
        self.assertEqual(keys['ch3-l01-q3'],sum(4*i-1 for i in range(1,6)))
        self.assertEqual(keys['ch3-l02-q3'],(15-3)//4)
        self.assertEqual(keys['ch3-l03-q3'],40//8)
        self.assertEqual(keys['ch3-l04-q3'],4+5*6)
        self.assertEqual(keys['ch3-l05-q3'],7+6)
        self.assertEqual(keys['ch3-l06-q3'],len(range(7)))
        expected_early={'ch1-l01-p1':False,'ch1-l01-q1':1,'ch1-l01-q2':1,'ch1-l01-q3':0,'ch1-l02-p1':True,'ch1-l02-q1':16,'ch1-l02-q2':2,'ch1-l02-q3':2,'ch1-l03-p1':False,'ch1-l03-q1':1,'ch1-l03-q2':1,'ch1-l03-q3':2,'ch1-l04-p1':True,'ch1-l04-q1':0,'ch1-l04-q2':2,'ch1-l04-q3':2,'ch1-l05-p1':False,'ch1-l05-q1':1,'ch1-l05-q2':3,'ch1-l05-q3':False,'ch1-l06-p1':False,'ch1-l06-q1':1,'ch1-l06-q2':6,'ch1-l06-q3':10,'ch1-l07-p1':True,'ch1-l07-q1':2,'ch1-l07-q2':20,'ch1-l07-q3':0,'ch2-l01-p1':True,'ch2-l01-q1':1,'ch2-l01-q2':16,'ch2-l01-q3':7,'ch2-l02-p1':False,'ch2-l02-q1':0,'ch2-l02-q2':11,'ch2-l02-q3':8,'ch2-l03-p1':False,'ch2-l03-q1':1,'ch2-l03-q2':15,'ch2-l03-q3':24,'ch2-l04-p1':True,'ch2-l04-q1':2,'ch2-l04-q2':0,'ch2-l04-q3':3,'ch2-l05-p1':False,'ch2-l05-q1':2,'ch2-l05-q2':3,'ch2-l05-q3':0,'ch2-l06-p1':True,'ch2-l06-q1':-5,'ch2-l06-q2':1,'ch2-l06-q3':4,'ch2-l07-p1':True,'ch2-l07-q1':1,'ch2-l07-q2':6,'ch2-l07-q3':8,'ch3-l01-p1':False,'ch3-l01-q1':1,'ch3-l01-q2':36,'ch3-l01-q3':55,'ch3-l02-p1':True,'ch3-l02-q1':2,'ch3-l02-q2':3,'ch3-l02-q3':3,'ch3-l03-p1':False,'ch3-l03-q1':0,'ch3-l03-q2':3,'ch3-l03-q3':5,'ch3-l04-p1':False,'ch3-l04-q1':22,'ch3-l04-q2':1,'ch3-l04-q3':34,'ch3-l05-p1':True,'ch3-l05-q1':6,'ch3-l05-q2':2,'ch3-l05-q3':13,'ch3-l06-p1':False,'ch3-l06-q1':1,'ch3-l06-q2':15,'ch3-l06-q3':7}
        self.assertEqual({k:v for k,v in keys.items() if k.startswith(('ch1-','ch2-','ch3-'))},expected_early)
        from math import gcd,isqrt
        expected={
            'ch4-l01-p1':False,'ch4-l01-q1':-23//6,'ch4-l01-q2':1,'ch4-l01-q3':-38%7,
            'ch4-l02-p1':True,'ch4-l02-q1':gcd(84,70),'ch4-l02-q2':1,'ch4-l02-q3':gcd(-96,60),
            'ch4-l03-p1':False,'ch4-l03-q1':17*(-5)+43*2,'ch4-l03-q2':2,'ch4-l03-q3':pow(3,-1,10),
            'ch4-l04-p1':False,'ch4-l04-q1':isqrt(127),'ch4-l04-q2':1,'ch4-l04-q3':gcd(126,90),
            'ch4-l05-p1':True,'ch4-l05-q1':17*19%7,'ch4-l05-q2':1,'ch4-l05-q3':pow(3,8,7),
            'ch4-l06-p1':False,'ch4-l06-q1':sum((8*x-4)%12==0 for x in range(12)),'ch4-l06-q2':1,'ch4-l06-q3':next(x for x in range(14) if (10*x-6)%14==0),
            'ch4-l07-p1':False,'ch4-l07-q1':5*7,'ch4-l07-q2':2,'ch4-l07-q3':next(x for x in range(12) if x%4==2 and x%6==4),
        }
        self.assertEqual({k:v for k,v in keys.items() if k.startswith('ch4-')},expected)
        from math import comb,perm,factorial
        from itertools import permutations
        expected5={
            'ch5-l01-p1':False,'ch5-l01-q1':4*6,'ch5-l01-q2':1,'ch5-l01-q3':3**4,'ch5-l01-q4':4*3+5,
            'ch5-l02-p1':True,'ch5-l02-q1':perm(6,3),'ch5-l02-q2':2,'ch5-l02-q3':5**4,'ch5-l02-q4':sum(p.index('A')<p.index('B') and abs(p.index('A')-p.index('B'))>1 for p in permutations('ABCDE')),
            'ch5-l03-p1':True,'ch5-l03-q1':comb(7,3),'ch5-l03-q2':1,'ch5-l03-q3':2**5,'ch5-l03-q4':comb(6,1)*comb(4,2),
            'ch5-l04-p1':False,'ch5-l04-q1':comb(6,3),'ch5-l04-q2':2,'ch5-l04-q3':factorial(4)//factorial(2),'ch5-l04-q4':comb(4,2)*3**2*2**2,
            'ch5-l05-p1':True,'ch5-l05-q1':(31+5)//6,'ch5-l05-q2':1,'ch5-l05-q3':(28+8)//9,'ch5-l05-q4':9*4+1,
            'ch5-l06-p1':True,'ch5-l06-q1':12+9-4,'ch5-l06-q2':2,'ch5-l06-q3':sum(all(i!=v for i,v in enumerate(p)) for p in permutations(range(4))),'ch5-l06-q4':sum(i%2!=0 and i%3!=0 for i in range(1,21)),
            'ch5-l07-p1':True,'ch5-l07-q1':comb(6,2),'ch5-l07-q2':1,'ch5-l07-q3':comb(5,2),'ch5-l07-q4':sum(1 for a in range(3) for b in range(6-a) if 5-a-b>=0),
        }
        self.assertEqual({k:v for k,v in keys.items() if k.startswith('ch5-')},expected5)
        from itertools import product
        expected6={
            'ch6-l01-p1':False,'ch6-l01-q1':2**6,'ch6-l01-q2':1,'ch6-l01-q3':3,'ch6-l01-q4':len({(a,c) for a,b in {(1,2),(1,3)} for d,c in {(2,4),(3,4)} if b==d}),
            'ch6-l02-p1':True,'ch6-l02-q1':2,'ch6-l02-q2':3,'ch6-l02-q3':False,'ch6-l02-q4':1,
            'ch6-l03-p1':True,'ch6-l03-q1':5,'ch6-l03-q2':2,'ch6-l03-q3':len({abs(i) for i in range(-3,4)}),'ch6-l03-q4':sum(i%3==0 for i in range(7)),
            'ch6-l04-p1':False,'ch6-l04-q1':5,'ch6-l04-q2':1,'ch6-l04-q3':3,'ch6-l04-q4':sum(s*s for s in (2,3,1)),
            'ch6-l05-p1':False,'ch6-l05-q1':sum(not any(b!=a and a%b==0 for b in (2,3,6,10,15)) for a in (2,3,6,10,15)),'ch6-l05-q2':1,'ch6-l05-q3':3,'ch6-l05-q4':2,
            'ch6-l06-p1':False,'ch6-l06-q1':7,'ch6-l06-q2':1,'ch6-l06-q3':3*2**2,'ch6-l06-q4':4,
            'ch6-l07-p1':False,'ch6-l07-q1':sum(i<j for i,j in product(range(4),repeat=2)),'ch6-l07-q2':1,'ch6-l07-q3':sum(i<=j for i,j in product(range(4),repeat=2)),'ch6-l07-q4':4,
        }
        self.assertEqual({k:v for k,v in keys.items() if k.startswith('ch6-')},expected6)
        expected7={
            'ch7-l01-p1':False,'ch7-l01-q1':comb(5,2),'ch7-l01-q2':1,'ch7-l01-q3':2**comb(4,2),'ch7-l01-q4':2+1,
            'ch7-l02-p1':True,'ch7-l02-q1':8*3//2,'ch7-l02-q2':2,'ch7-l02-q3':3,'ch7-l02-q4':18//2,
            'ch7-l03-p1':False,'ch7-l03-q1':5-1,'ch7-l03-q2':1,'ch7-l03-q3':2,'ch7-l03-q4':2,
            'ch7-l04-p1':True,'ch7-l04-q1':2,'ch7-l04-q2':0,'ch7-l04-q3':2,'ch7-l04-q4':1,
            'ch7-l05-p1':False,'ch7-l05-q1':9-1,'ch7-l05-q2':1,'ch7-l05-q3':1+2+3,'ch7-l05-q4':10-3,
            'ch7-l06-p1':False,'ch7-l06-q1':3*4,'ch7-l06-q2':2,'ch7-l06-q3':2,'ch7-l06-q4':min(3,5),
            'ch7-l07-p1':False,'ch7-l07-q1':2,'ch7-l07-q2':1,'ch7-l07-q3':6,'ch7-l07-q4':4,
            'ch7-l08-p1':False,'ch7-l08-q1':3,'ch7-l08-q2':1,'ch7-l08-q3':4,'ch7-l08-q4':2,
        }
        self.assertEqual({k:v for k,v in keys.items() if k.startswith('ch7-')},expected7)
        expected8={
            'ch8-l01-p1':False,'ch8-l01-q1':sum(range(1,7)),'ch8-l01-q2':1,'ch8-l01-q3':sum(2**k for k in range(5)),'ch8-l01-q4':sum(k*k-(k-1)**2 for k in range(2,6)),
            'ch8-l02-p1':True,'ch8-l02-q1':2,'ch8-l02-q2':0,'ch8-l02-q3':5*2**3-3,'ch8-l02-q4':2+3*4,
            'ch8-l03-p1':False,'ch8-l03-q1':1+sum(2*k for k in range(1,5)),'ch8-l03-q2':1,'ch8-l03-q3':2+3*4,'ch8-l03-q4':1+sum(range(1,8)),
            'ch8-l04-p1':True,'ch8-l04-q1':2,'ch8-l04-q2':1,'ch8-l04-q3':4*2**3,'ch8-l04-q4':5*5-6*2,
            'ch8-l05-p1':False,'ch8-l05-q1':sum(range(1,11)),'ch8-l05-q2':2,'ch8-l05-q3':True,'ch8-l05-q4':1,
            'ch8-l06-p1':False,'ch8-l06-q1':8*(1+3),'ch8-l06-q2':1,'ch8-l06-q3':4,'ch8-l06-q4':2,
            'ch8-l07-p1':False,'ch8-l07-q1':1,'ch8-l07-q2':2,'ch8-l07-q3':5,'ch8-l07-q4':3,
        }
        self.assertEqual({k:v for k,v in keys.items() if k.startswith('ch8-')},expected8)
        expected9={
            'ch9-l01-p1':False,'ch9-l01-q1':2**(2**2),'ch9-l01-q2':1,'ch9-l01-q3':1,'ch9-l01-q4':2,
            'ch9-l02-p1':True,'ch9-l02-q1':1^1,'ch9-l02-q2':2,'ch9-l02-q3':(1+1+1)%2,'ch9-l02-q4':(0+1+1)//2,
            'ch9-l03-p1':False,'ch9-l03-q1':3/6,'ch9-l03-q2':1,'ch9-l03-q3':0.7,'ch9-l03-q4':0.6,
            'ch9-l04-p1':False,'ch9-l04-q1':2/4,'ch9-l04-q2':2,'ch9-l04-q3':170/1000,'ch9-l04-q4':4/5,
            'ch9-l05-p1':False,'ch9-l05-q1':6/100,'ch9-l05-q2':1,'ch9-l05-q3':19/100,'ch9-l05-q4':7/8,
            'ch9-l06-p1':True,'ch9-l06-q1':14/10,'ch9-l06-q2':2,'ch9-l06-q3':1/4,'ch9-l06-q4':3**2,
            'ch9-l07-p1':False,'ch9-l07-q1':8/4,'ch9-l07-q2':1,'ch9-l07-q3':3/4,'ch9-l07-q4':comb(3,2)/comb(5,2),
        }
        self.assertEqual({k:v for k,v in keys.items() if k.startswith('ch9-')},expected9)
        expected10={'ch10-l01-p1':False,'ch10-l01-q1':0,'ch10-l01-q2':16,'ch10-l01-q3':False,'ch10-l01-q4':False,'ch10-l01-q5':16,'ch10-l01-q6':6,'ch10-l01-q7':4,'ch10-l01-q8':10,'ch10-l01-q9':3,'ch10-l01-q10':True,'ch10-l01-q11':3,'ch10-l01-q12':6,'ch10-l01-q13':False,'ch10-l01-q14':True,'ch10-l01-q15':4,'ch10-l01-q16':0,'ch10-l01-q17':0.25,'ch10-l02-p1':False,'ch10-l02-q1':15,'ch10-l02-q2':4,'ch10-l02-q3':0.5,'ch10-l03-p1':False,'ch10-l03-q1':3,'ch10-l03-q2':10,'ch10-l03-q3':1,'ch10-l03-q4':12,'ch10-l04-p1':False,'ch10-l04-q1':11,'ch10-l04-q2':9,'ch10-l04-q3':True,'ch10-l04-q4':0}
        self.assertEqual({k:v for k,v in keys.items() if k.startswith('ch10-')},expected10)
    def test_capstone_lab(self):
        runpy.run_path(str(C/'labs/capstone_lab.py'),run_name='__main__')
    def test_release_inventory_and_locale_parity(self):
        manifest=json.loads((C/'course.json').read_text(encoding='utf-8'))
        plan=json.loads((C/'curriculum.json').read_text(encoding='utf-8'))
        self.assertEqual(len(plan['chapters']),10)
        self.assertTrue(all(l['status']=='authored' for c in plan['chapters'] for l in c['lessons']))
        totals={'quiz':0,'cards':0,'formula':0,'diagram':0,'scene':0}
        quiz_ids=set()
        for path in manifest['files']:
            if not path.startswith('chapters/'): continue
            for lesson in (C/path).read_text(encoding='utf-8').split('@@@ lesson\n')[1:]:
                fa,en=lesson.split('@@@ fa\n',1)[1].split('@@@ en\n',1)
                def blocks(body,kind):
                    return [yaml.safe_load(s) for s in re.findall(r'^\x60\x60\x60'+kind+r'\n([\s\S]*?)^\x60\x60\x60\s*$',body,re.M)]
                for kind,pattern in (('quiz','quiz'),('formula','widget formula'),('diagram','diagram'),('scene','widget scene')):
                    f,e=blocks(fa,pattern),blocks(en,pattern)
                    self.assertEqual([x['id'] for x in f],[x['id'] for x in e])
                    totals[kind]+=len(f)
                    if kind=='quiz':
                        for x,y in zip(f,e):
                            self.assertNotIn(x['id'],quiz_ids)
                            quiz_ids.add(x['id'])
                            self.assertTrue(x.get('prompt') and y.get('prompt') and x.get('explain') and y.get('explain'))
                f,e=blocks(fa,'cards'),blocks(en,'cards')
                self.assertEqual(len(f),1)
                self.assertEqual(len(e),1)
                self.assertEqual([x['id'] for x in f[0]],[x['id'] for x in e[0]])
                totals['cards']+=len(f[0])
        self.assertEqual(totals,{'quiz':320,'cards':201,'formula':67,'diagram':19,'scene':15})
        glossary=(C/'glossary.lmd').read_text(encoding='utf-8')
        terms=re.findall(r'^  - slug: (.+)$',glossary,re.M)
        self.assertEqual(len(terms),261)
        self.assertEqual(len(set(terms)),261)
        for locale in ('fa','en'):
            count=0
            for chapter in range(1,11):
                qs=(C/f'assessments/CH{chapter:02}-QUESTIONS.{locale}.md').read_text(encoding='utf-8')
                ans=(C/f'assessments/CH{chapter:02}-ANSWERS.{locale}.md').read_text(encoding='utf-8')
                ids=lambda s:[int(x) for x in re.findall(r'^([0-9]+)\. ',s,re.M)]
                self.assertEqual(ids(qs),list(range(1,len(ids(qs))+1)))
                self.assertEqual(ids(qs),ids(ans))
                count+=len(ids(qs))
            self.assertEqual(count,106)
    def test_cumulative_paper(self):
        for locale in ('fa','en'):
            paper=(C/f'assessments/CH10-QUESTIONS.{locale}.md').read_text(encoding='utf-8')
            key=(C/f'assessments/CH10-ANSWERS.{locale}.md').read_text(encoding='utf-8')
            for doc in (paper,key):
                self.assertEqual([int(x) for x in re.findall(r'^([0-9]+)\. ',doc,re.M)],list(range(1,21)))
    def test_boolean_probability_lab(self):
        runpy.run_path(str(C/'labs/boolean_probability_lab.py'),run_name='__main__')
    def test_recurrences_lab(self):
        runpy.run_path(str(C/'labs/recurrences_lab.py'),run_name='__main__')
    def test_graphs_lab(self):
        runpy.run_path(str(C/'labs/graphs_lab.py'),run_name='__main__')
    def test_relations_lab(self):
        runpy.run_path(str(C/'labs/relations_lab.py'),run_name='__main__')
    def test_counting_lab(self):
        runpy.run_path(str(C/'labs/counting_lab.py'),run_name='__main__')
    def test_number_theory_lab(self):
        runpy.run_path(str(C/'labs/number_theory_lab.py'),run_name='__main__')
    def test_induction_lab(self):
        runpy.run_path(str(C/'labs/induction_recursion_lab.py'),run_name='__main__')
    def test_sets_lab(self):
        runpy.run_path(str(C/'labs/sets_functions_lab.py'),run_name='__main__')
    def test_logic_lab(self):
        runpy.run_path(str(C/"labs/logic_lab.py"),run_name="__main__")
