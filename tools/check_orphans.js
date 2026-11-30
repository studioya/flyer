// report orphans: last line with one word, and a tag list whose last row has one tag
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for (const v of process.argv.slice(2)) for (const w of [320,360,375,390,414,430,600,768,1024,1440]){const p=await b.newPage({viewport:{width:w,height:900}});
await p.goto('http://localhost:8765/'+v+'/',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const r=await p.evaluate(()=>{const out=[];const root=document.querySelector('#app > div:not(#lighten)')||document.getElementById('app');
 const blocks=[...root.querySelectorAll('h1,p,li,div,span,a')].filter(e=>{const t=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim().length>1);return t&&!e.closest('.sk-tag,.sk-tape')&&getComputedStyle(e).display!=='inline'});
 for(const el of blocks){const rg=document.createRange();const words=[];const tw=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);let n;
  while(n=tw.nextNode()){const re=/\S+/g;let m;while(m=re.exec(n.textContent)){rg.setStart(n,m.index);rg.setEnd(n,m.index+m[0].length);const rs=rg.getClientRects();if(rs.length)words.push([rs[rs.length-1].bottom,m[0]]);}}
  if(!words.length)continue;const mb=Math.max(...words.map(x=>x[0]));const last=words.filter(x=>mb-x[0]<8);if(last.length===words.length)continue;
  const real=last.filter(x=>/[\p{L}\d]{2,}/u.test(x[1]));if(real.length===1&&last.length<=2)out.push('word: '+last.map(x=>x[1]).join(' ')+' | '+el.textContent.trim().slice(0,40));}
 document.querySelectorAll('.sk-tag').forEach((t,i,a)=>{});const groups=new Set([...document.querySelectorAll('.sk-tag')].map(t=>t.parentElement));
 groups.forEach(g=>{const tops=[...g.children].map(c=>Math.round(c.getBoundingClientRect().top));const lastTop=Math.max(...tops);if(tops.filter(t=>t===lastTop).length===1&&new Set(tops).size>1)out.push('tag: '+[...g.children].find((c,i)=>tops[i]===lastTop).textContent);});
 return out;});
console.log(v,w,r.length?r:'ok');await p.close();}
await b.close()})()
