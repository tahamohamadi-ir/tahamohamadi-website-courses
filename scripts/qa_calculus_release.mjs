// Read-only acceptance smoke test. Run from frontend checkout with Playwright installed.
import { createRequire } from 'node:module'
import { readFileSync, mkdirSync, writeFileSync } from 'node:fs'
import { resolve, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'
const require = createRequire(resolve(process.cwd(), 'package.json'))
const { chromium, request } = require('@playwright/test')
const site = process.env.LX_SITE_URL?.replace(/\/+$/, '')
if (!site || !/^https?:\/\//.test(site)) throw Error('Set LX_SITE_URL explicitly')
const course = resolve(dirname(fileURLToPath(import.meta.url)), '../courses/calculus')
const config = JSON.parse(readFileSync(resolve(course,'course.json'),'utf8'))
const lessons = config.files.filter(p => p.startsWith('chapters/')).flatMap(p =>
  [...readFileSync(resolve(course,p),'utf8').matchAll(/^@@@ lesson\nslug: "([^"]+)"/gm)].map(m=>m[1]))
if (lessons.length!==71 || new Set(lessons).size!==71) throw Error('Invalid source inventory')
const url = (locale,slug)=>site+'/'+locale+'/education/calculus/lessons/'+slug+'/'
const out = resolve(process.cwd(), 'calculus-release-qa-'+new Date().toISOString().replace(/[:.]/g,'-'))
mkdirSync(out,{recursive:true})
const report={site,at:new Date().toISOString(),http:[],browser:[],limitations:'Representative browser smoke test; manual visual/screen-reader review still required.'}
const targets=[
  ['limit-intuition','ch1-l04-s1','lx-plot'],
  ['riemann-sums','ch3-l01-s2','lx-plot'],
  ['multivariable-functions','ch5-l01-s2','lx-scene'],
  ['coordinate-change','ch5-l06-s2','lx-matrix2d'],
  ['space-curves','ch8-l05-s2','lx-scene'],
  ['surface-parametrization','ch10-l01-s3','lx-scene'],
  ['green-theorem-proof','ch10-l04-s2','lx-scene'],
  ['stokes-divergence-proofs','ch10-l05-s2','lx-scene'],
  ['calculus-cumulative-exam',null,null]
]
const locales=['fa','en']
const api=await request.newContext({timeout:30000})
try{
  // Bounded parallelism; verify lesson identity, not merely a generic 200.
  for(const locale of locales) for(let start=0;start<lessons.length;start+=5){
    await Promise.all(lessons.slice(start,start+5).map(async slug=>{
      try{
        const res=await api.get(url(locale,slug))
        const body=await res.text()
        const ok=res.ok() && body.includes('data-lx-lesson') &&
          body.includes('data-lesson="'+slug+'"') && body.includes('data-course="calculus"')
        report.http.push({locale,slug,status:res.status(),ok})
      }catch(e){report.http.push({locale,slug,ok:false,error:String(e)})}
    }))
  }
}finally{await api.dispose();writeFileSync(resolve(out,'report.json'),JSON.stringify(report,null,2))}
const browser=await chromium.launch()
try{
  for(const locale of locales)for(const mode of [
    {name:'desktop-light',viewport:{width:1440,height:900},colorScheme:'light'},
    {name:'desktop-dark',viewport:{width:1440,height:900},colorScheme:'dark'},
    {name:'mobile-light',viewport:{width:390,height:844},colorScheme:'light'},
    {name:'mobile-dark',viewport:{width:390,height:844},colorScheme:'dark'}
  ]){
    const context=await browser.newContext({viewport:mode.viewport,colorScheme:mode.colorScheme,reducedMotion:'reduce',locale:locale==='fa'?'fa-IR':'en-US'})
    try{
      for(const [slug,id,tag] of targets){
        const result={locale,mode:mode.name,slug,checks:[],errors:[]}
        if(!report.http.some(h=>h.locale===locale&&h.slug===slug&&h.ok)){
          result.errors.push('Blocked: public HTTP/lesson identity check failed')
          result.ok=false;report.browser.push(result);continue
        }
        const page=await context.newPage()
        page.on('pageerror',e=>result.errors.push(String(e)))
        const check=(name,ok)=>result.checks.push({name,ok:!!ok})
        try{
          const res=await page.goto(url(locale,slug),{waitUntil:'domcontentloaded',timeout:45000})
          check('http',res?.ok())
          await page.locator('[data-lx-lesson][data-lesson="'+slug+'"]').waitFor({timeout:15000})
          check('html lang',await page.locator('html').getAttribute('lang').then(x=>x?.startsWith(locale)))
          check('direction',await page.locator('html').getAttribute('dir').then(x=>x===(locale==='fa'?'rtl':'ltr')))
          await page.waitForFunction(theme=>document.documentElement.dataset.theme===theme,mode.colorScheme,{timeout:10000})
          check('actual resolved theme',(await page.locator('html').getAttribute('data-theme'))===mode.colorScheme)
          const full=page.locator('[data-mode="full"]').first()
          if(await full.isVisible())await full.click()
          if(id){
            const widget=page.locator(tag+'#lx-'+id).first()
            await widget.scrollIntoViewIfNeeded({timeout:15000})
            await widget.locator('svg').first().waitFor({state:'visible',timeout:15000})
            check('SVG accessible description',await widget.locator('svg').first().getAttribute('aria-label').then(Boolean))
            const slider=widget.locator('input[type="range"]').first()
            const expectsSlider=['limit-intuition','riemann-sums','multivariable-functions','space-curves','surface-parametrization','stokes-divergence-proofs'].includes(slug)
            if(expectsSlider) check('required slider exists',await slider.count()>0)
            if(await slider.count()){
              await slider.waitFor({state:'visible',timeout:15000})
              const old=await slider.inputValue()
              const svg=widget.locator('svg').first()
              const before=await svg.innerHTML()
              await slider.focus()
              await slider.press('ArrowRight')
              if(await slider.inputValue()===old)await slider.press('ArrowLeft')
              check('keyboard range changes',await slider.inputValue()!==old)
              // A new slider value without new geometry is not a working interactive.
              if(expectsSlider){
                await page.waitForFunction(({id,before})=>document.querySelector('#lx-'+id+' svg')?.innerHTML!==before,{id,before},{timeout:10000})
                check('SVG redraw after keyboard input',(await svg.innerHTML())!==before)
              }
            }
            if(tag==='lx-scene' && (slug==='green-theorem-proof'||slug==='stokes-divergence-proofs')){
              const play=widget.locator('button.lx-play')
              await play.waitFor({timeout:15000})
              check('reduced motion starts paused',(await play.getAttribute('aria-pressed'))==='false')
              await play.click()
              check('explicit play',(await play.getAttribute('aria-pressed'))==='true')
              await play.click()
              check('explicit pause',(await play.getAttribute('aria-pressed'))==='false')
            }
            await widget.screenshot({path:resolve(out,locale+'-'+mode.name+'-'+slug+'.png'),timeout:15000})
          }else{
            check('written question paper',await page.locator('a[href*="CH11-QUESTIONS.'+locale+'.md"]').count()>0)
            check('separate answer key',await page.locator('a[href*="CH11-ANSWERS.'+locale+'.md"]').count()>0)
            check('mini-check only',await page.locator('lx-quiz').count()===4)
            const exam=page.locator('lx-exam script[type="application/json"]').first()
            if(await exam.count()){
              const data=JSON.parse(await exam.textContent()||'{}')
              check('native exam has four items',data.quizzes?.length===4)
            }else check('native exam summary exists',false)
            await page.screenshot({path:resolve(out,locale+'-'+mode.name+'-'+slug+'.png')})
          }
          check('no KaTeX errors',await page.locator('.katex-error').count()===0)
          check('no horizontal page overflow',await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth+2))
        }catch(e){result.errors.push(String(e))}
        finally{result.ok=result.errors.length===0&&result.checks.every(c=>c.ok);report.browser.push(result);await page.close();writeFileSync(resolve(out,'report.json'),JSON.stringify(report,null,2))}
      }
    }finally{await context.close()}
  }
  for(const locale of locales){
    const context=await browser.newContext({javaScriptEnabled:false,viewport:{width:390,height:844},reducedMotion:'reduce'})
    const page=await context.newPage()
    const result={locale,mode:'no-js',slug:'multivariable-functions',checks:[],errors:[]}
    try{
      const res=await page.goto(url(locale,result.slug))
      const svg=page.locator('lx-scene#lx-ch5-l01-s2 svg').first()
      result.checks.push({name:'static SVG fallback',ok:!!res?.ok()&&await svg.count()>0&&!!await svg.getAttribute('aria-label')&&await svg.isVisible()})
    }catch(e){result.errors.push(String(e))}
    finally{result.ok=result.errors.length===0&&result.checks.every(c=>c.ok);report.browser.push(result);await context.close()}
  }
}finally{await browser.close();writeFileSync(resolve(out,'report.json'),JSON.stringify(report,null,2))}
const failures=[...report.http,...report.browser].filter(x=>!x.ok)
if(report.http.length!==142||report.browser.length!==74)throw Error('Incomplete QA run: '+JSON.stringify({http:report.http.length,browser:report.browser.length,out}))
console.log(JSON.stringify({out,http:report.http.length,browser:report.browser.length,failures:failures.length},null,2))
if(failures.length)process.exitCode=1
