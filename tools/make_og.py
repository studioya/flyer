#!/usr/bin/env python3
"""Link-preview images (1200×630) in the flyer's look: og-en.png and og-he.png.
White ground with grain, the test-plate mark, a tape label, the headline, the title line, a
hand-ruled line, the call to action and the address; on the right, a rosette cut out of the sheet
(the laser bed showing through) with the piece lifted beside it. Rendered with Playwright.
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
    # the rosette as cut: a hole showing the honeycomb laser bed, and the piece lifted out beside it
    d = ROSETTE
    dx, rot = (-52, -9) if mirror else (52, 9)
    return '''<svg class="cut" viewBox="0 0 24 24" width="250" height="250" overflow="visible">
<defs><pattern id="hex" patternUnits="userSpaceOnUse" width="1.212" height="2.1" patternTransform="scale(.6)">
<rect width="1.212" height="2.1" fill="#4B4A49"/><path d="M0.606 0 L1.212 0.35 L1.212 1.05 L0.606 1.4 L0 1.05 L0 0.35 Z M0.606 1.4 L0.606 2.1 M0 1.05 L-0.606 1.4 M1.212 1.05 L1.818 1.4" fill="none" stroke="#615F5C" stroke-width=".07"/></pattern>
<filter id="lift" x="-30%%" y="-30%%" width="160%%" height="170%%"><feDropShadow dx="0" dy=".7" stdDeviation=".75" flood-color="#262422" flood-opacity=".42"/></filter></defs>
<path d="%s" fill="url(#hex)"/>
<path d="%s" fill="none" stroke="rgba(92,52,20,.36)" stroke-width=".32" stroke-linejoin="round"/>
<path d="%s" fill="none" stroke="#262422" stroke-width=".11" stroke-linejoin="round"/>
<g transform="translate(%g,-2.2) rotate(%g 12 12)" filter="url(#lift)"><path d="%s" fill="#FFFFFF" stroke="#262422" stroke-width=".1" stroke-linejoin="round"/>
<path d="%s" fill="none" stroke="rgba(92,52,20,.45)" stroke-width=".22" stroke-linejoin="round" transform="translate(0 0)"/></g>
</svg>''' % (d, d, d, dx / 250 * 24, rot, d, d)


TEXT = {
    'en': dict(dir='ltr', lang='en', tape='Laser-cut flyer', h=('Yarden Amir', 'is on a job hunt.'),
               title='Designer · Making &amp; Fabrication Instructor · Craft Researcher', cta='Give it a go →', url='job.yardenamir.com',
               serif="'EB Garamond', serif", mono="'IBM Plex Mono', monospace", size=(84, 22, 36)),
    'he': dict(dir='rtl', lang='he', tape='פלייר לחיתוך בלייזר', h=('ירדן עמיר', 'מחפש עבודה.'),
               title='מעצב רב תחומי · מדריך מייקינג ופבריקציה · חוקר תהליכי מלאכה', cta='נסו בעצמכם.ן', url='job.yardenamir.com/he',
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
h1{margin:34px 0 0;font-weight:500;font-size:%(H)spx;line-height:1.02;letter-spacing:-.005em}
.title{margin-top:22px;font:400 %(T)spx/1.4 %(mono)s;color:#5F5A52}
.foot{margin-top:auto;padding-top:22px;display:flex;justify-content:space-between;align-items:baseline;background:%(rule)s left top/100%% 4px no-repeat}
.cta{font-size:%(C)spx;font-weight:500}
.url{font:500 22px %(mono_latin)s;color:#262422}
.cut{position:absolute;top:236px;inset-inline-end:60px}
</style></head><body><div class="wrap">
<div class="mark">%(plate)s</div>
<div class="tape">%(tape)s</div>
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
