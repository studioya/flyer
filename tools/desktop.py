#!/usr/bin/env python3
"""Export the canvas pages as desktop PDFs (A4 landscape boards, A4 portrait CV), exactly as laid out."""
import glob, os, re, subprocess, sys, json
NO_ORPHANS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'no-orphans.js')).read().replace("'#app *'", "'section.pg *'").replace(',#dock,#warn', '')
WRAP = 'section.pg :is(p,li,div,span,figcaption,td){text-wrap:pretty}section.pg :is(h1,h2,h3){text-wrap:balance}'
S = '/tmp/claude-0/-home-user/de665114-9855-5d3e-a296-c68bfd085cac/scratchpad/'
SRC = os.environ.get('PDF_SRC', S + 'flyer/project/'); OUT = S + 'pdfm/out/'
DOCS = {'lasers-ceramics': (['Ceramics%02d' % i for i in range(1, 11)], 1123, 794),
        'lasers-ceramics-he': (['CeramicsHe%02d' % i for i in range(1, 11)], 1123, 794),
        'parametric-objects': (['Parametric%02d' % i for i in range(1, 18)], 1123, 794),
        'parametric-objects-he': (['ParametricHe%02d' % i for i in range(1, 18)], 1123, 794),
        'aumbry-2.0': (['Aumbry%02d' % i for i in (1, 2, 3, 4, 6)], 1123, 794),
        'aumbry-2.0-he': (['AumbryHe%02d' % i for i in (1, 2, 3, 4, 6)], 1123, 794),
        'cv-yarden-amir': (['CV'], 794, 1123),
        'cv-yarden-amir-he': (['CVHe'], 794, 1123)}
blob = {os.path.basename(p).split('.')[0]: p for p in glob.glob(S + 'pdfm/blob/*')}
def page(fn):
    h = open(SRC + fn + '.dc.html').read()
    inner = re.sub(r'<helmet>[\s\S]*?</helmet>', '', h.split('<x-dc>', 1)[1].split('</x-dc>', 1)[0]).strip()
    return '<section class="pg">' + re.sub(r'/_blob/([0-9a-f]{32})', lambda m: 'file://' + blob[m.group(1)], inner) + '</section>'
only = sys.argv[1:] or list(DOCS)
jobs = {}
for d in only:
    files, W, H = DOCS[d]
    html = ('<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=IBM+Plex+Mono:wght@400;500;700&family=David+Libre:wght@400;500;700&family=IBM+Plex+Sans+Hebrew:wght@400;500;700&display=swap" rel="stylesheet">'
            '<style>@page{size:%dpx %dpx;margin:0}html,body{margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}section.pg{width:%dpx;height:%dpx;overflow:hidden;break-after:page}a{color:#262422;text-decoration:underline;text-underline-offset:2px}' % (W, H, W, H) + WRAP + '</style></head><body>'
            + ''.join(page(f) for f in files) + '<script>' + NO_ORPHANS + '</script></body></html>')
    p = OUT + d + '-desktop.html'; open(p, 'w').write(html); jobs[d] = [p, W, H]
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for (const [d,[p,W,H]] of Object.entries(%s)) { const pg=await b.newPage({viewport:{width:W,height:H}});
 await pg.goto('file://'+p,{waitUntil:'networkidle'});await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(500);
 await pg.pdf({path:'%s'+d+'.pdf',width:W+'px',height:H+'px',printBackground:true,preferCSSPageSize:true});await pg.close();console.log('pdf',d);}
await b.close()})()""" % (json.dumps(jobs), OUT)
open(OUT + 'print_desktop.js', 'w').write(js)
subprocess.run(['node', OUT + 'print_desktop.js'], check=True)
