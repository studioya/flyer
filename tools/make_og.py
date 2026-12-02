#!/usr/bin/env python3
"""Link-preview images (1200×630) in the flyer's look: og-en.png and og-he.png.
White ground with grain, the test-plate mark, the headline, the title line, a
hand-ruled line, the call to action and the address; beside them an egg-shaped piece cut out of
the flyer page itself (the "Selected work" label, a project photo and titles), lying on the card with a
lift shadow. OG_SHAPE (any tray shape) and OG_REGION (work | tags) choose other cuts. Rendered with Playwright.
"""
import os, re, subprocess, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
page = open(os.path.join(ROOT, 'v13e', 'index.html')).read()
SHAPES = {m.group(1): m.group(2) for m in re.finditer(r'data-shape="(\w+)"[^>]*><svg[^>]*><path d="([^"]*)"', page)}
SHAPE = os.environ.get('OG_SHAPE', 'egg')
REGION = os.environ.get('OG_REGION', 'work')
ROSETTE = SHAPES[SHAPE]


def plate(r=13):
    g = r / 2; sp = [0.13 * r, 0.185 * r, 0.26 * r]; tw = 0.07 * r; op = [0.55, 0.8, 1]; w = 6 * r + 2 * g
    s = '<svg xmlns="http://www.w3.org/2000/svg" width="%g" height="%g" viewBox="0 0 %g %g"><defs>' % (w, w, w, w)
    for i, p in enumerate(sp):
        s += '<pattern id="h%d" patternUnits="userSpaceOnUse" width="%g" height="%g" patternTransform="rotate(45)"><rect width="%g" height="%g" fill="#262422"/></pattern>' % (i, p, p, p, tw)
    s += '</defs>'
    for j in range(3):
        for i in range(3):
            cx = r + i * (2 * r + g); cy = r + j * (2 * r + g)
            s += '<circle cx="%g" cy="%g" r="%g" fill="url(#h%d)" opacity="%g"/><circle cx="%g" cy="%g" r="%g" fill="none" stroke="#262422" stroke-width="%g" stroke-opacity=".6" opacity="%g"/>' % (cx, cy, r, i, op[j], cx, cy, r, 0.05 * r, op[j])
    return s + '</svg>'


RULE = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='400' height='4' preserveAspectRatio='none'%3E"
        "%3Cpath d='M0 2.1 C60 1.4 110 2.7 170 2 S290 1.3 330 2.3 S380 2.6 400 1.9' fill='none' stroke='%23262422' stroke-opacity='.5' stroke-width='1.1' stroke-linecap='round'/%3E%3C/svg%3E\")")
GRAIN = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/%3E"
         "%3CfeColorMatrix values='0 0 0 0 .15 0 0 0 0 .14 0 0 0 0 .13 0 0 0 .05 0'/%3E%3C/filter%3E%3Crect width='220' height='220' filter='url(%23n)'/%3E%3C/svg%3E\")")


def cut(mirror, k):
    # a piece cut out of the flyer itself (its own text, captured from the live page), lying on the card
    d = ROSETTE
    rot = -6 if mirror else 6
    return """<svg class="cut" viewBox="0 0 24 24" width="410" height="410" overflow="visible">
<defs><clipPath id="pc"><path d="%(d)s"/></clipPath>
<filter id="lift" x="-30%%" y="-30%%" width="160%%" height="170%%"><feDropShadow dx="0" dy=".55" stdDeviation=".7" flood-color="#262422" flood-opacity=".42"/></filter></defs>
<g transform="rotate(%(rot)g 12 12)">
<g filter="url(#lift)"><path d="%(d)s" fill="#FFFFFF"/></g>
<image href="piece-%(k)s.png" x="2.5" y="2.5" width="19" height="19" preserveAspectRatio="xMidYMid slice" clip-path="url(#pc)"/>
<path d="%(d)s" fill="none" stroke="rgba(92,52,20,.5)" stroke-width=".26" stroke-linejoin="round"/>
<path d="%(d)s" fill="none" stroke="#262422" stroke-width=".09" stroke-linejoin="round"/>
</g></svg>""" % dict(d=d, rot=rot, k=k)


TEXT = {
    'en': dict(dir='ltr', lang='en', tape='Laser-cut flyer', h=('Yarden Amir', 'is on a job hunt.'),
               title='<span class=nw>Designer</span>&nbsp;· <span class=nw>Making &amp; Fabrication Instructor</span>&nbsp;· <span class=nw>Craft Researcher</span>', cta='Cut up his resume →', url='job.yardenamir.com',
               serif="'EB Garamond', serif", mono="'IBM Plex Mono', monospace", size=(100, 30, 50)),
    'he': dict(dir='rtl', lang='he', tape='פלייר לחיתוך בלייזר', h=('ירדן עמיר', 'מחפש עבודה.'),
               title='<span class=nw>מעצב רב תחומי</span>&nbsp;· <span class=nw>מדריך מייקינג ופבריקציה</span>&nbsp;· <span class=nw>חוקר תהליכי מלאכה</span>', cta='תצרבו את קורות החיים שלו ←', url='job.yardenamir.com/he',
               serif="'David Libre', 'EB Garamond', serif", mono="'IBM Plex Sans Hebrew', 'IBM Plex Mono', monospace", size=(108, 32, 54)),
}


def html(k):
    t = TEXT[k]; H, T, C = t['size']
    return '''<!doctype html><html lang="%(lang)s" dir="%(dir)s"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:wght@400;500&family=IBM+Plex+Mono:wght@400;500;700&family=David+Libre:wght@400;500;700&family=IBM+Plex+Sans+Hebrew:wght@400;500;700&display=swap" rel="stylesheet">
<style>
html,body{margin:0;width:1200px;height:630px;overflow:hidden}
body{background:#FFFFFF %(grain)s;color:#262422;font-family:%(serif)s;position:relative;font-variant-numeric:oldstyle-nums}
.wrap{position:absolute;inset:48px 64px 44px 64px;display:flex;flex-direction:column}
.mark{margin-bottom:18px}
.mark svg{width:62px;height:62px}
.tape{align-self:flex-start;background:#262422;color:#fff;font:700 20px/1 %(mono)s;text-transform:uppercase;letter-spacing:%(ls)s;padding:9px 13px 8px;transform:rotate(-.6deg)}
h1{margin:0;font-weight:500;font-size:%(H)spx;line-height:1.02;letter-spacing:-.005em}
.title{margin-top:18px;max-width:700px;font:400 %(T)spx/1.4 %(mono)s;color:#5F5A52}
.foot{margin-top:auto;padding-top:22px;display:flex;justify-content:space-between;align-items:baseline;background:%(rule)s left top/100%% 4px no-repeat}
.cta{font-size:%(C)spx;font-weight:500}
.url{font:500 30px %(mono_latin)s;color:#262422}
.cut{position:absolute;top:30px;inset-inline-end:28px}
.nw{white-space:nowrap}
</style></head><body><div class="wrap">
<div class="mark">%(plate)s</div>
<h1>%(h0)s<br>%(h1)s</h1>
<div class="title">%(title)s</div>
<div class="foot"><span class="cta">%(cta)s</span><span class="url" dir="ltr">%(url)s</span></div>
</div>%(cut)s</body></html>''' % dict(t, H=H, T=T, C=C, grain=GRAIN, rule=RULE, plate=plate(13), h0=t['h'][0], h1=t['h'][1],
                                      cut=cut(k == 'he', k), ls='.01em' if k == 'en' else '0', mono_latin="'IBM Plex Mono', monospace")


if __name__ == '__main__':
    tmp = os.path.join(ROOT, 'tools', '_og')
    os.makedirs(tmp, exist_ok=True)
    for k in TEXT:
        open(os.path.join(tmp, k + '.html'), 'w').write(html(k))
    js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const SRC={en:'file://%s/index.html',he:'file://%s/he/index.html'};
for (const k of ['en','he']){const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:3});
await p.goto(SRC[k],{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.addStyleTag({content:'#dock{display:none!important}'});await p.waitForTimeout(200);
const r=await p.evaluate((reg)=>{const tapes=[...document.querySelectorAll('.sk-tape')];const sec=(reg==='work'?tapes[2]:tapes[0]).parentElement.getBoundingClientRect();
 const s=Math.min(sec.width,reg==='work'?215:230);const he=document.documentElement.lang==='he';const x=reg==='work'?(he?sec.right-s+22:sec.left-22):sec.left+(sec.width-s)*(document.documentElement.lang==='he'?1:0);return {x:Math.max(0,x-6),y:sec.top-8,width:s,height:s};},'%s');
await p.screenshot({path:'%s/piece-'+k+'.png',clip:r,fullPage:true});await p.close();}
for (const k of ['en','he']){const p=await b.newPage({viewport:{width:1200,height:630},deviceScaleFactor:1});
await p.goto('file://%s/'+k+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:'%s/og-'+k+(process.env.OG_OUT||'')+'.png'});}await b.close()})()""" % (ROOT, ROOT, REGION, tmp, tmp, ROOT)
    open(os.path.join(tmp, 'shot.js'), 'w').write(js)
    subprocess.run(['node', os.path.join(tmp, 'shot.js')], check=True)
    for k in TEXT: os.remove(os.path.join(tmp, k + '.html'))
    for f in ('shot.js', 'piece-en.png', 'piece-he.png'): os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)
    print('og-en.png and og-he.png written')
