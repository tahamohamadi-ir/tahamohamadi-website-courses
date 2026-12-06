"""Numerical and structure checks for the released calculus source."""
import json,re,runpy,unittest
from math import sqrt,sin,pi,log
from pathlib import Path
from lmdkit import check_course,build
ROOT=Path(__file__).resolve().parents[1]
DRAFT=ROOT/"courses/calculus"
PLAN=ROOT/"curriculum/planned-courses/calculus"
class CalculusDraftTests(unittest.TestCase):
    def test_structure(self):
        self.assertEqual(check_course(DRAFT).errors,[])
        content=build(DRAFT)
        slugs=re.findall(r'^@@@ lesson\nslug: "([^"]+)"',content,re.M)
        self.assertEqual(len(slugs),71)
        outline=json.loads((PLAN/"lesson-outline.json").read_text(encoding="utf-8"))
        self.assertEqual(sum(len(c["lessons"]) for c in outline["chapters"]),71)
        self.assertEqual(slugs,[x["slug"] for x in [item for c in outline["chapters"] for item in c["lessons"] if item["status"]=="authored-draft"]])
        self.assertEqual(content.count("```quiz\n"),600)
        self.assertEqual(content.count("```widget plot\n"),146)
        self.assertEqual(content.count("```cards\n"),142)
        self.assertFalse((ROOT/"curriculum/drafts/calculus").exists())
    def test_examples(self):
        self.assertEqual(sqrt(9),3)
        self.assertEqual(2*3**2+1,19)
        self.assertEqual((9+6)/3,5)
        self.assertEqual(-2*(2-3)**2+4,2)
        self.assertEqual(3*5-1,14)
        self.assertAlmostEqual(3*sin(8*pi/16),3)
        self.assertAlmostEqual(12*pi/(2*pi),6)
        self.assertAlmostEqual(log(1),0)
        self.assertEqual((3**2-4)/(3-2),5)
        self.assertAlmostEqual(1/(sqrt(16)+4),.125)
        self.assertAlmostEqual(1/(sqrt(9)+3),1/6)
        self.assertEqual(8/2**3,1)
    def test_limit_lab(self):
        lab=runpy.run_path(str(DRAFT/"labs/limits_lab.py"))
        self.assertEqual(lab["bisect"](lambda x:x*x-3,1,2,2),(1.5,1.75))
        a,b=lab["bisect"](lambda x:x*x-5,2,3,8)
        self.assertLessEqual(a,sqrt(5)); self.assertLessEqual(sqrt(5),b)
        self.assertEqual((b-a)/2,1/512)
        self.assertAlmostEqual(lab["quadratic_delta"](3,.14),.02)
        for a in (-3,0,2,5):
            for eps in (.1,.001,5):
                delta=lab["quadratic_delta"](a,eps)
                for f in (-.99,-.5,.5,.99):
                    x=a+f*delta
                    self.assertLess(abs(x*x-a*a),eps)
        with self.assertRaises(ValueError): lab["bisect"](lambda x:x*x+1,-1,1,5)
        with self.assertRaises(ValueError): lab["quadratic_delta"](2,0)

    def test_derivatives(self):
        lab=runpy.run_path(str(DRAFT/"labs/derivatives_lab.py"))
        self.assertAlmostEqual(lab["difference"](lambda x:x*x+2*x,3,.01),8)
        self.assertEqual(9*2**2-4*2+3,31)
        self.assertEqual(3*3**2*2,54)
        self.assertEqual(2*(3*3-6)*3,18)
        self.assertAlmostEqual(-4/3,-1.3333333333333333)
        c=sqrt(7/3)
        self.assertTrue(1<c<2)
        self.assertAlmostEqual(3*c*c,7)
        self.assertEqual([x**3-3*x for x in (-2,-1,1,3)],[-2,2,-2,18])
        self.assertLessEqual(abs(sqrt(4.2)-2.05),.000625)
        self.assertAlmostEqual(6*.2**2/2,.12)
        h=lab["newton"](lambda x:x*x-2,lambda x:2*x,2,2)
        self.assertAlmostEqual(h[-1],17/12)
        self.assertAlmostEqual(lab["newton"](lambda x:x*x-9,lambda x:2*x,5,1)[-1],3.4)
        self.assertEqual(lab["gradient_quadratic"](7,3,.25,3),[7,5,4,3.5])
        self.assertEqual(lab["gradient_quadratic"](7,3,.5,1)[-1],3)
        self.assertEqual(lab["gradient_quadratic"](7,3,1,2),[7,-1,7])
        self.assertGreater(abs(lab["gradient_quadratic"](7,3,1.2,3)[-1]-3),4)
        with self.assertRaises(ValueError): lab["newton"](lambda x:x*x-2,lambda x:2*x,0)

    def test_integration(self):
        from math import exp, erf, pi, sqrt, log
        lab=runpy.run_path(str(DRAFT/"labs/integration_lab.py"))
        q=lab["quadrature"]; bound=lab["error_bound"]
        f=lambda x:x*x
        self.assertAlmostEqual(q(f,0,1,4,"left"),7/32)
        self.assertAlmostEqual(q(f,0,1,4,"right"),15/32)
        self.assertAlmostEqual(q(f,0,2,2,"midpoint"),2.5)
        self.assertAlmostEqual(q(f,0,1,2,"midpoint"),5/16)
        self.assertAlmostEqual(q(f,0,1,2,"trapezoid"),3/8)
        self.assertAlmostEqual(q(f,0,1,2,"simpson"),1/3)
        self.assertAlmostEqual(q(lambda x:x**3,0,2,2,"simpson"),4)
        for n in (2,4,8,16):
            for method in ("midpoint","trapezoid","simpson"):
                self.assertLessEqual(abs(q(f,0,1,n,method)-1/3),bound(0,1,n,method,0 if method=="simpson" else 2)+1e-14)
        self.assertAlmostEqual(q(lambda x:exp(-x*x),0,1,32,"simpson"),sqrt(pi)*erf(1)/2,places=6)
        self.assertAlmostEqual(lab["trapezoid_samples"]([0,.5,2],[0,1,4]),4)
        self.assertEqual((2**4-1)/4,15/4)
        self.assertEqual(3**3-2**3,19)
        self.assertAlmostEqual(q(lambda x:x*exp(x),0,1,64,"simpson"),1,places=7)
        self.assertAlmostEqual(q(lambda x:1/((x+1)*(x+2)),0,1,64,"simpson"),log(4/3),places=7)
        self.assertAlmostEqual(bound(0,2,4,"trapezoid",2),1/12)
        with self.assertRaises(ValueError): q(f,0,1,3,"simpson")
        with self.assertRaises(ValueError): lab["trapezoid_samples"]([0,0],[1,2])

    def test_series(self):
        from fractions import Fraction as F
        from math import exp, sin, factorial
        lab=runpy.run_path(str(DRAFT/"labs/series_lab.py"))
        self.assertAlmostEqual(lab["geometric"](3,.25,3),63/16)
        self.assertAlmostEqual(4-lab["geometric"](3,.25,3),1/16)
        self.assertEqual(sum(F(1,k*(k+1)) for k in range(1,100)),F(99,100))
        self.assertAlmostEqual(lab["exp_taylor"](.2,2),1.22)
        self.assertAlmostEqual(.5-.5**3/6,23/48)
        self.assertLessEqual(abs(sin(.5)-23/48),1/3840)
        self.assertAlmostEqual(lab["lagrange_bound"](.3,2,1),.0045)
        for x in (-1,-.5,.1,.5,1):
            for n in range(9):
                self.assertLessEqual(abs(exp(x)-lab["exp_taylor"](x,n)),lab["lagrange_bound"](x,n,exp(max(0,x)))+1e-14)
        n=lab["required_exp_degree"](.5,1e-6)
        self.assertLessEqual(lab["lagrange_bound"](.5,n,exp(.5)),1e-6)
        self.assertGreater(lab["lagrange_bound"](.5,n-1,exp(.5)),1e-6)
        with self.assertRaises(ValueError): lab["exp_taylor"](.5,-1)
        with self.assertRaises(ValueError): lab["required_exp_degree"](.5,0)

    def test_multivariable(self):
        from math import pi,cos,sin
        lab=runpy.run_path(str(DRAFT/"labs/multivariable_lab.py"))
        f=lambda x,y:x*x+3*y*y
        dx,dy=lab["partials"](f,1,2)
        self.assertAlmostEqual(dx,2,places=7)
        self.assertAlmostEqual(dy,12,places=7)
        self.assertAlmostEqual(f(1.1,1.9),12.04)
        self.assertAlmostEqual(13+2*.1+12*(-.1),12)
        self.assertAlmostEqual(lab["path_counterexample"](.01,.01**2),.5)
        self.assertLess(lab["path_counterexample"](.01,.01),.01)
        self.assertEqual(lab["det2"](2,0,0,3),6)
        for t in (0,.4,1.5):
            r=2
            self.assertAlmostEqual(lab["det2"](cos(t),-r*sin(t),sin(t),r*cos(t)),r)
        integ=lab["midpoint2"]
        self.assertAlmostEqual(integ(lambda x,y:x+y,0,1,lambda x:0,lambda x:1-x,200),1/3,places=5)
        self.assertAlmostEqual(integ(lambda r,t:r**3,0,1,lambda r:0,lambda r:2*pi,200),pi/2,places=4)
        work=lab["line_work"]
        F=lambda x,y:(2*x,2*y)
        self.assertAlmostEqual(work(F,lambda t:(t,2*t),lambda t:(1,2),0,1),5)
        self.assertAlmostEqual(work(F,lambda t:(t,2*t*t),lambda t:(1,4*t),0,1),5,places=5)
        self.assertAlmostEqual(work(lambda x,y:(-y,x),lambda t:(cos(t),sin(t)),lambda t:(-sin(t),cos(t)),0,2*pi),2*pi)
        self.assertAlmostEqual(work(lambda x,y:(-y,x),lambda t:(cos(t),-sin(t)),lambda t:(-sin(t),-cos(t)),0,2*pi),-2*pi)
        self.assertEqual((2+1+3)*2**3,48)
        with self.assertRaises(ValueError): lab["partials"](f,1,2,0)
        with self.assertRaises(ValueError): lab["path_counterexample"](0,0)
        with self.assertRaises(ValueError): integ(f,0,1,lambda x:1,lambda x:0)

    def test_optimization(self):
        lab=runpy.run_path(str(DRAFT/"labs/optimization_lab.py"))
        loss_grad=lab["network_loss_grad"]
        p=(0.,0.,2.)
        loss,g=loss_grad(p,2,0)
        self.assertEqual(loss,.5)
        self.assertEqual(g,(1,.5,.5))
        for params in (p,(.3,-.2,1.1),(-1,.7,-.5)):
            g=loss_grad(params,2,0)[1]
            numerical=lab["central_gradient"](lambda z:loss_grad(z,2,0)[0],params)
            for x,y in zip(g,numerical): self.assertAlmostEqual(x,y,places=7)
        net=lab["gradient_descent"](lambda z:loss_grad(z,2,0),p,.1,1)
        self.assertEqual(net[-1]["params"],(-.1,-.05,1.95))
        self.assertLess(net[-1]["loss"],net[0]["loss"])
        cal=lab["calibration_loss_grad"]
        self.assertEqual(cal((0,0))[1],(-4/3,-1))
        self.assertAlmostEqual(cal((0,0))[0],11/6)
        fit=lab["gradient_descent"](cal,(0.,0.),.5,60)
        self.assertAlmostEqual(fit[1]["loss"],155/216)
        for x,y in zip(fit[-1]["params"],(2,1)): self.assertAlmostEqual(x,y,places=9)
        self.assertTrue(all(b["loss"]<=a["loss"]+1e-14 for a,b in zip(fit,fit[1:])))
        for v in lab["heldout_metrics"](fit[-1]["params"]).values(): self.assertLess(v,1e-8)
        bad=lab["gradient_descent"](cal,(0.,0.),2.2,12)
        self.assertGreater(bad[-1]["loss"],bad[0]["loss"])
        self.assertEqual(lab["robot_jacobian"]((0,0)),((0.,0.),(2.,1.)))
        q=(.4,.7)
        for i,row in enumerate(lab["robot_jacobian"](q)):
            numerical=lab["central_gradient"](lambda z:lab["robot_tip"](z)[i],q)
            for a,b in zip(row,numerical): self.assertAlmostEqual(a,b,places=7)
        self.assertAlmostEqual(2*3/5+4*4/5,22/5)
        self.assertEqual(4*6-2**2,20)
        self.assertEqual(2*3**2,18)
        with self.assertRaises(ValueError): lab["gradient_descent"](cal,(0,0),0,1)
    def test_chapter_assessments(self):
        for ch,n in enumerate((7,8,8,6,8,7,7,5,6,5,20),1):
            for lang in ("fa","en"):
                for typ in ("QUESTIONS","ANSWERS"):
                    path=DRAFT/"assessments"/f"CH{ch:02d}-{typ}.{lang}.md"
                    self.assertEqual(len(re.findall(r"^\d+\. ",path.read_text(encoding="utf-8"),re.M)),n)

    def test_integration_applications(self):
        lab=runpy.run_path(str(DRAFT/"labs/applications_lab.py"))
        self.assertAlmostEqual(lab["area_between"](lambda x:x,lambda x:x*x,-1,1),1)
        self.assertAlmostEqual(lab["washer_volume"](lambda x:2,lambda x:x,0,2),16*pi/3)
        self.assertAlmostEqual(lab["shell_volume"](lambda x:x,lambda x:x,0,2),16*pi/3)
        self.assertAlmostEqual(lab["arc_length"](sqrt,0,3),14/3,places=7)
        self.assertAlmostEqual(lab["surface_revolution"](lambda x:x,lambda x:1,0,2),4*pi*sqrt(2))
        self.assertAlmostEqual(lab["hydro_force"](lambda d:2,1,3),78400)
        m,c=lab["rod_center"](lambda x:1+x,0,2)
        self.assertAlmostEqual(m,4)
        self.assertAlmostEqual(c,7/6)
        self.assertAlmostEqual(lab["shell_volume"](lambda x:x,lambda x:1,2,4),12*pi)
        self.assertAlmostEqual(80*.5**2/2,10)
        self.assertAlmostEqual(10000*lab["q"](lambda y:2-y,0,2,200,"simpson"),20000)
        with self.assertRaises(ValueError): lab["washer_volume"](lambda x:1,lambda x:2,0,1)
        with self.assertRaises(ValueError): lab["rod_center"](lambda x:0,0,1)
        with self.assertRaises(ValueError): lab["hydro_force"](lambda d:2,-1,1)

    def test_expanded_plan_folders(self):
        outline=json.loads((PLAN/"lesson-outline.json").read_text(encoding="utf-8"))
        self.assertEqual(len(outline["chapters"]),11)
        for c in outline["chapters"]:
            directory=PLAN/"chapters"/f'{c["position"]:02d}'
            cp=json.loads((directory/"chapter-plan.json").read_text(encoding="utf-8"))
            self.assertEqual([x["slug"] for x in cp["lessons"]],[x["slug"] for x in c["lessons"]])
            for l in c["lessons"]:
                self.assertTrue((directory/"lessons"/l["slug"]/"README.md").is_file())

    def test_curves(self):
        from math import cos,sin,atan2,log,hypot
        lab=runpy.run_path(str(DRAFT/"labs/curves_lab.py"))
        for r,t in ((2,0),(-2,pi/3),(3,-2)):
            x,y=lab["polar_to_cartesian"](r,t)
            R,T=lab["cartesian_to_polar"](x,y)
            self.assertAlmostEqual(R,abs(r))
            X,Y=lab["polar_to_cartesian"](R,T)
            self.assertAlmostEqual(x,X); self.assertAlmostEqual(y,Y)
        r=lambda t:2*cos(t); dr=lambda t:-2*sin(t)
        self.assertAlmostEqual(lab["polar_area"](r,-pi/2,pi/2),pi)
        self.assertAlmostEqual(lab["polar_area"](r,0,2*pi),2*pi)
        self.assertAlmostEqual(lab["polar_length"](r,dr,-pi/2,pi/2),2*pi)
        self.assertAlmostEqual(lab["polar_area"](lambda t:2*cos(2*t),-pi/4,pi/4),pi/2)
        self.assertAlmostEqual(lab["polar_area"](lambda t:1+cos(t),0,2*pi),3*pi/2)
        self.assertAlmostEqual(lab["parametric_length"](lambda t:(1,2*t),0,1),sqrt(5)/2+log(2+sqrt(5))/4,places=8)
        self.assertAlmostEqual(lab["parametric_length"](lambda t:(3,4),1,3),10)
        for t in (0,.4,1.7):
            v,a,j=lab["helix_derivatives"](t)
            self.assertAlmostEqual(hypot(*v),5)
            self.assertAlmostEqual(lab["curvature"](v,a),3/25)
            self.assertAlmostEqual(lab["torsion"](v,a,j),4/25)
            v,a,j=lab["helix_derivatives"](t,2,-1)
            self.assertAlmostEqual(lab["curvature"](v,a),2/5)
            self.assertAlmostEqual(lab["torsion"](v,a,j),-1/5)
        self.assertAlmostEqual(lab["parametric_length"](lambda t:lab["helix_derivatives"](t)[0],0,2*pi),10*pi)
        self.assertEqual(lab["curvature"]((1,0,0),(0,0,0)),0)
        self.assertEqual(len(lab["sample_path"](lambda t:(t,t*t),0,1,10)),11)
        with self.assertRaises(ValueError): lab["cartesian_to_polar"](0,0)
        with self.assertRaises(ValueError): lab["curvature"]((0,0,0),(1,0,0))
        with self.assertRaises(ValueError): lab["torsion"]((1,0,0),(0,0,0),(0,0,0))

    def test_odes(self):
        from math import exp, log2
        lab=runpy.run_path(str(DRAFT/"labs/ode_lab.py"))
        integrate=lab["integrate"]
        f=lambda t,y:(-y[0],)
        self.assertAlmostEqual(integrate(f,0,.5,(1,),1,"euler")[-1][1][0],.5)
        self.assertAlmostEqual(integrate(f,0,.5,(1,),1,"rk4")[-1][1][0],233/384)
        self.assertAlmostEqual(integrate(lambda t,y:(-4*y[0],),0,.25,(1,),1)[-1][1][0],3/8)
        self.assertAlmostEqual(integrate(lambda t,y:(2*y[0],),0,.2,(1,),2,"euler")[-1][1][0],1.44)
        for method,target in (("euler",1),("rk4",4)):
            e1,e2=lab["decay_errors"](20,method),lab["decay_errors"](40,method)
            self.assertLess(abs(log2(e1/e2)-target),.12)
        for h,R in ((.1,0),(.2,-1),(.3,-2)):
            self.assertAlmostEqual(lab["stability_factor"](-10*h,"euler"),R)
            y=integrate(lambda t,y:(-10*y[0],),0,10*h,(1,),10,"euler")[-1][1][0]
            self.assertAlmostEqual(y,R**10,places=7)
        self.assertGreater(abs(lab["stability_factor"](-4,"rk4")),1)
        self.assertAlmostEqual(lab["logistic"](0,1,10,1),1)
        self.assertEqual(lab["logistic"](3,0,10,1),0)
        self.assertAlmostEqual(integrate(lambda t,y:(y[0]*(1-y[0]/10),),0,3,(1,),300)[-1][1][0],lab["logistic"](3,1,10,1),places=7)
        state=integrate(lambda t,z:(z[1],-3*z[1]-2*z[0]),0,2,(1,0),200)[-1][1]
        self.assertAlmostEqual(state[0],2*exp(-2)-exp(-4),places=7)
        self.assertAlmostEqual(state[1],-2*exp(-2)+2*exp(-4),places=7)
        with self.assertRaises(ValueError): integrate(f,0,1,(1,),0)
        with self.assertRaises(ValueError): integrate(lambda t,y:(1,2),0,1,(1,),10)
        with self.assertRaises(ValueError): integrate(f,0,1,(1,),10,"invalid")

    def test_surface_integrals(self):
        from math import cos,sin,pi,sqrt
        lab=runpy.run_path(str(DRAFT/"labs/vector_calculus_lab.py"))
        r=lambda u,v:(u,v,2*u)
        ru=lambda u,v:(1,0,2); rv=lambda u,v:(0,1,0)
        self.assertEqual(lab["cross"](ru(0,0),rv(0,0)),(-2,0,1))
        self.assertAlmostEqual(lab["scalar_surface"](lambda x,y,z:1+x,r,ru,rv,0,1,0,1),3*sqrt(5)/2)
        F=lambda x,y,z:(0,0,2)
        self.assertAlmostEqual(lab["flux"](F,r,ru,rv,0,1,0,1),2)
        self.assertAlmostEqual(lab["flux"](F,r,ru,rv,0,1,0,1,orientation=-1),-2)
        self.assertAlmostEqual(lab["circle_circulation"](lambda x,y,z:(-y,x,0),2),8*pi)
        self.assertAlmostEqual(lab["circle_circulation"](lambda x,y,z:(-y/2,x/2,0)),pi)
        self.assertAlmostEqual(lab["cube_flux"](lambda x,y,z:(x,y,z),2),24)
        self.assertAlmostEqual(lab["cube_flux"](lambda x,y,z:(2*x,3*y,4*z)),9)
        self.assertAlmostEqual(lab["cube_flux"](lambda x,y,z:(1,2,3)),0)
        R=2
        sphere=lambda u,v:(R*sin(v)*cos(u),R*sin(v)*sin(u),R*cos(v))
        su=lambda u,v:(-R*sin(v)*sin(u),R*sin(v)*cos(u),0)
        sv=lambda u,v:(R*cos(v)*cos(u),R*cos(v)*sin(u),-R*sin(v))
        self.assertAlmostEqual(lab["scalar_surface"](lambda x,y,z:1,sphere,su,sv,0,2*pi,0,pi,n=80),16*pi,places=5)
        self.assertAlmostEqual(lab["flux"](lambda x,y,z:(x,y,z),sphere,su,sv,0,2*pi,0,pi,n=80,orientation=-1),32*pi,places=5)
        with self.assertRaises(ValueError): lab["flux"](F,r,ru,rv,0,1,0,1,orientation=0)
        with self.assertRaises(ValueError): lab["cube_flux"](F,0)

    def test_cumulative_projects(self):
        lab=runpy.run_path(str(DRAFT/"labs/cumulative_lab.py"))
        self.assertAlmostEqual(lab["cooling_time"](30),log(6)/.2)
        self.assertAlmostEqual(lab["heat"](10),500*(80-lab["temperature"](10)))
        for method in ("euler","rk4"):
            reports=[lab["report"](n,method) for n in (10,20,40)]
            self.assertGreater(reports[0]["terminal_error"],reports[1]["terminal_error"])
            self.assertGreater(reports[1]["terminal_error"],reports[2]["terminal_error"])
        for theta in ((0.,0.),(.8,1.),(-2.,3.)):
            for a,b in zip(lab["gradient"](theta,1.),lab["central_gradient"](theta,1.)):
                self.assertAlmostEqual(a,b,places=7)
        self.assertEqual(lab["optimum"](1.),(.8,1.))
        for a,b in zip(lab["fit"](1.,.5,60)[-1][0],(.8,1.)):
            self.assertAlmostEqual(a,b,places=9)
        self.assertGreater(lab["fit"](1.,1.5,20)[-1][1],lab["objective"]((0.,0.),1.))
        self.assertAlmostEqual(lab["mse"]((.8,1.),lab["VALID"]),5.76)
        self.assertAlmostEqual(lab["mse"](lab["optimum"](0.),lab["TEST"]),0.)
        self.assertAlmostEqual(lab["objective"]((2/3,1/2),1.),203/216)

    def test_scientific_audit_01(self):
        from math import exp,cos,pi
        chapter=(DRAFT/"chapters/11-cumulative-review.lmd").read_text(encoding="utf-8").split("@@@ lesson\n")[1]
        self.assertEqual(chapter.count("```quiz\n"),40)
        self.assertEqual(len(set(re.findall(r'id: "ch11-l01-(?:p|q)\d+"',chapter))),20)
        self.assertAlmostEqual(-(3/4)*.2,-.15)
        self.assertAlmostEqual(-(4/3)*.2,-4/15)
        for t in (0.,.5,1.2,pi):
            r=3/(1+.5*cos(t))
            x,y=r*cos(t),r*sin(t)
            self.assertAlmostEqual((x+2)**2/16+y*y/12,1.)
        self.assertAlmostEqual(30*(.3**2-.1**2),2.4)
        self.assertAlmostEqual(2*pi*9,18*pi)
        self.assertLessEqual(abs(exp(.2)-1.22),exp(.2)*.2**3/6)

    def test_native_scene_inventory(self):
        content=build(DRAFT)
        self.assertEqual(content.count("```widget planes3d\n"),6)
        self.assertEqual(content.count("```widget matrix2d\n"),4)
        self.assertEqual(content.count("```widget scene\n"),14)
        self.assertEqual(len(re.findall(r"^```widget [^\n]+$",content,re.M)),170)
        from math import exp
        from fractions import Fraction
        for n in (2,4,8,12):
            left=sum(Fraction(i*i,n**3) for i in range(n))
            right=sum(Fraction(i*i,n**3) for i in range(1,n+1))
            self.assertLess(left,Fraction(1,3))
            self.assertGreater(right,Fraction(1,3))
        self.assertEqual(sum(Fraction(i*i,64) for i in range(4)),Fraction(7,32))
        self.assertEqual(sum(Fraction(i*i,64) for i in range(1,5)),Fraction(15,32))
        self.assertEqual(4*2-3*1,5)
        # Overdamped solution: roots -1/2 and -2, same mass and stiffness.
        self.assertAlmostEqual(4/3-1/3,1)
        self.assertAlmostEqual(-.5*4/3+2/3,0)
        for t in (0.,.5,2.):
            a=4/3*exp(-.5*t)
            b=-1/3*exp(-2*t)
            self.assertAlmostEqual((.25*a+4*b)+2.5*(-.5*a-2*b)+a+b,0.)

    def test_projected_scene_geometry(self):
        from math import cos,sin,pi
        import yaml
        content=build(DRAFT)
        scenes=[yaml.safe_load(x) for x in re.findall(r"```widget scene\n([\s\S]*?)\n```",content)]
        self.assertEqual(len(scenes),14)
        ids={s["id"] for s in scenes}
        self.assertEqual(len(ids),7)
        for id in ids:
            pair=[s for s in scenes if s["id"]==id]
            self.assertEqual(len(pair),2)
            self.assertEqual(sum("items" in s for s in pair),1)
            self.assertTrue(all(s.get("alt") and s.get("caption") for s in pair))
            self.assertLessEqual(len(next(s["items"] for s in pair if "items" in s)),160)
        for yaw in (-pi,0,pi/3,pi):
            for pitch in (pi/18,pi/4,4*pi/9):
                x,y,z=1.,-2.,3.
                X=x*cos(yaw)-y*sin(yaw)
                Y=x*sin(yaw)+y*cos(yaw)
                V=Y*sin(pitch)-z*cos(pitch)
                D=Y*cos(pitch)+z*sin(pitch)
                self.assertAlmostEqual(X*X+V*V+D*D,x*x+y*y+z*z)
        self.assertAlmostEqual(6*4,3*8)
        self.assertAlmostEqual(2*pi*.5,pi)
