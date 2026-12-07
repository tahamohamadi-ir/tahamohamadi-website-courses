// Run inside the pinned frontend checkout.
import { readFileSync, writeFileSync } from 'node:fs'
import { expect, it } from 'vitest'
import { compileLmd } from './lmd'
type RecordIn={slug:string;locale:'fa'|'en';body:string;widgets:{type:string;id:string;vectors:number}[]}
it('compiles every localized discrete-mathematics lesson',()=>{
  const rows=JSON.parse(readFileSync(process.env.LX_COMPILE_INPUT!,'utf8')) as RecordIn[]
  const results=rows.map(({slug,locale,body,widgets})=>{
    const out=compileLmd(body,{locale,glossaryHref:'/'+locale+'/education/discrete-mathematics/glossary/'})
    const html=out.introHtml+out.steps.map(s=>s.html+s.stageHtml).join('')
    const missing=widgets.filter(w=>!html.includes('id="lx-'+w.id+'"'))
    const expectedArrows=widgets.reduce((sum,w)=>sum+w.vectors,0)
    const actualArrows=(html.match(/class="lx-dg__vec /g)||[]).length
    const arrowsOk=actualArrows===expectedArrows
    const expectedScenes=widgets.filter(w=>w.type==='widget scene').length
    const actualScenes=(html.match(/class="lx-sc__svg"/g)||[]).length
    const scenesOk=expectedScenes===actualScenes
    const mathErrors=(html.match(/class="katex-error"/g)||[]).length
    return {slug,locale,expectedWidgets:widgets.length,missing,mathErrors,expectedArrows,actualArrows,expectedScenes,actualScenes,issues:out.issues,
      ok:scenesOk&&arrowsOk&&missing.length===0&&mathErrors===0&&out.issues.length===0}
  })
  writeFileSync(process.env.LX_COMPILE_REPORT!,JSON.stringify(results,null,2))
  const failed=results.filter(r=>!r.ok)
  console.log(JSON.stringify({lessons:results.length,passed:results.length-failed.length,
    failed:failed.map(r=>({slug:r.slug,locale:r.locale,missing:r.missing,mathErrors:r.mathErrors,issues:r.issues}))},null,2))
  expect(rows).toHaveLength(134)
  expect(failed).toEqual([])
})
