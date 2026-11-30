#!/usr/bin/env python3
"""Link-preview images (1200×630) in the flyer's look: og-en.png and og-he.png.
White ground with grain, the test-plate mark, the headline, the title line, a
hand-ruled line, the call to action and the address; beside them a freshly cut rosette (singed
kerf, faint embers, the piece barely lifted). Rendered with Playwright.
"""
import os, re, subprocess, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
page = open(os.path.join(ROOT, 'v13e', 'index.html')).read()
ROSETTE = re.search(r'data-shape="rosette"[^>]*><svg[^>]*><path d="([^"]*)"', page).group(1)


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


def cut(mirror):
    # a fresh cut: the piece barely lifted out of its hole, a crescent of laser bed showing,
    # the paper singed brown along both edges, and a few embers still glowing on the contour
    d = ROSETTE
    dx, dy, rot = (-0.55, -0.45, -3) if mirror else (0.55, -0.45, 3)
    return """<svg class="cut" viewBox="0 0 24 24" width="300" height="300" overflow="visible">
<defs>
<pattern id="hex" patternUnits="userSpaceOnUse" width="1.212" height="2.1" patternTransform="scale(.55)">
<rect width="1.212" height="2.1" fill="#3F3E3C"/><path d="M0.606 0 L1.212 0.35 L1.212 1.05 L0.606 1.4 L0 1.05 L0 0.35 Z M0.606 1.4 L0.606 2.1" fill="none" stroke="#575551" stroke-width=".07"/></pattern>
<filter id="singe" x="-20%%" y="-20%%" width="140%%" height="140%%"><feGaussianBlur stdDeviation=".16" result="b"/>
<feTurbulence type="fractalNoise" baseFrequency="1.6" numOctaves="2" seed="%(seed)d" result="n"/>
<feDisplacementMap in="b" in2="n" scale=".26" xChannelSelector="R" yChannelSelector="G" result="d"/>
<feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="%(seed2)d" result="n2"/>
<feColorMatrix in="n2" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 2.6 -0.75" result="m"/>
<feComposite in="d" in2="m" operator="in"/></filter>
<filter id="ember" x="-50%%" y="-50%%" width="200%%" height="200%%"><feGaussianBlur stdDeviation=".22" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="lift" x="-30%%" y="-30%%" width="160%%" height="170%%"><feDropShadow dx="0" dy=".35" stdDeviation=".45" flood-color="#262422" flood-opacity=".38"/></filter>
<clipPath id="pc"><path d="%(d)s"/></clipPath>
</defs>
<!-- the hole, its singed rim on the paper, the kerf -->
<path d="%(d)s" fill="none" stroke="rgba(100,50,14,.7)" stroke-width=".42" filter="url(#singe)"/>
<path d="%(d)s" fill="url(#hex)"/>
<path d="%(d)s" fill="none" stroke="#2B1B10" stroke-width=".09" stroke-linejoin="round"/>
<g filter="url(#ember)"><path d="%(d)s" pathLength="100" fill="none" stroke="#FF5A12" stroke-opacity=".95" stroke-width=".16" stroke-linecap="round" stroke-dasharray="1.4 17 0.7 22 2.0 15 0.5 19 1.1 21.3" stroke-dashoffset="6"/>
<path d="%(d)s" pathLength="100" fill="none" stroke="#FFE2B8" stroke-width=".06" stroke-linecap="round" stroke-dasharray="1.4 17 0.7 22 2.0 15 0.5 19 1.1 21.3" stroke-dashoffset="6"/></g>
<!-- the piece, just lifted, singed inside its edge -->
<g transform="translate(%(dx)g,%(dy)g) rotate(%(rot)g 12 12)">
<g filter="url(#lift)"><path d="%(d)s" fill="#FFFFFF"/></g>
<g clip-path="url(#pc)"><path d="%(d)s" fill="none" stroke="rgba(100,50,14,.6)" stroke-width=".46" filter="url(#singe)"/></g>
<path d="%(d)s" fill="none" stroke="#3A2416" stroke-width=".08" stroke-linejoin="round"/>
<g filter="url(#ember)"><path d="%(d)s" pathLength="100" fill="none" stroke="#FF6420" stroke-opacity=".85" stroke-width=".12" stroke-linecap="round" stroke-dasharray="1.1 33 0.6 40 1.4 23.9" stroke-dashoffset="44"/></g>
</g>
</svg>""" % dict(d=d, dx=dx, dy=dy, rot=rot, seed=7 if mirror else 3, seed2=11 if mirror else 5)


TEXT = {
    'en': dict(dir='ltr', lang='en', tape='Laser-cut flyer', h=('Yarden Amir', 'is on a job hunt.'),
               title='Designer · Making &amp; Fabrication Instructor · Craft Researcher', cta='Laser-cut a piece of his resume →', url='job.yardenamir.com',
               serif="'EB Garamond', serif", mono="'IBM Plex Mono', monospace", size=(84, 22, 36)),
    'he': dict(dir='rtl', lang='he', tape='פלייר לחיתוך בלייזר', h=('ירדן עמיר', 'מחפש עבודה.'),
               title='מעצב רב תחומי · מדריך מייקינג ופבריקציה · חוקר תהליכי מלאכה', cta='חתכו בלייזר חלק מקורות החיים שלו ←', url='job.yardenamir.com/he',
               serif="'David Libre', 'EB Garamond', serif", mono="'IBM Plex Sans Hebrew', 'IBM Plex Mono', monospace", size=(90, 24, 40)),
}


def html(k):
    t = TEXT[k]; H, T, C = t['size']
    return '''<!doctype html><html lang="%(lang)s" dir="%(dir)s"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:wght@400;500&family=IBM+Plex+Mono:wght@400;500;700&family=David+Libre:wght@400;500;700&family=IBM+Plex+Sans+Hebrew:wght@400;500;700&display=swap" rel="stylesheet">
<style>
html,body{margin:0;width:1200px;height:630px;overflow:hidden}
body{background:#FFFFFF %(grain)s;color:#262422;font-family:%(serif)s;position:relative;font-variant-numeric:oldstyle-nums}
.wrap{position:absolute;inset:64px 72px 56px 72px;display:flex;flex-direction:column}
.mark{position:absolute;top:0;inset-inline-end:0}
.tape{align-self:flex-start;background:#262422;color:#fff;font:700 20px/1 %(mono)s;text-transform:uppercase;letter-spacing:%(ls)s;padding:9px 13px 8px;transform:rotate(-.6deg)}
h1{margin:6px 0 0;font-weight:500;font-size:%(H)spx;line-height:1.02;letter-spacing:-.005em}
.title{margin-top:22px;font:400 %(T)spx/1.4 %(mono)s;color:#5F5A52}
.foot{margin-top:auto;padding-top:22px;display:flex;justify-content:space-between;align-items:baseline;background:%(rule)s left top/100%% 4px no-repeat}
.cta{font-size:%(C)spx;font-weight:500}
.url{font:500 22px %(mono_latin)s;color:#262422}
.cut{position:absolute;top:232px;inset-inline-end:50px}
</style></head><body><div class="wrap">
<div class="mark">%(plate)s</div>
<h1>%(h0)s<br>%(h1)s</h1>
<div class="title">%(title)s</div>
<div class="foot"><span class="cta">%(cta)s</span><span class="url" dir="ltr">%(url)s</span></div>
</div>%(cut)s</body></html>''' % dict(t, H=H, T=T, C=C, grain=GRAIN, rule=RULE, plate=plate(13), h0=t['h'][0], h1=t['h'][1],
                                      cut=cut(k == 'he'), ls='.01em' if k == 'en' else '0', mono_latin="'IBM Plex Mono', monospace")


if __name__ == '__main__':
    tmp = os.path.join(ROOT, 'tools', '_og')
    os.makedirs(tmp, exist_ok=True)
    for k in TEXT:
        open(os.path.join(tmp, k + '.html'), 'w').write(html(k))
    js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for (const k of ['en','he']){const p=await b.newPage({viewport:{width:1200,height:630},deviceScaleFactor:1});
await p.goto('file://%s/'+k+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:'%s/og-'+k+'.png'});}await b.close()})()""" % (tmp, ROOT)
    open(os.path.join(tmp, 'shot.js'), 'w').write(js)
    subprocess.run(['node', os.path.join(tmp, 'shot.js')], check=True)
    for k in TEXT: os.remove(os.path.join(tmp, k + '.html'))
    os.remove(os.path.join(tmp, 'shot.js')); os.rmdir(tmp)
    print('og-en.png and og-he.png written')
