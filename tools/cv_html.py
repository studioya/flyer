#!/usr/bin/env python3
"""The CV as a web page for phones: studioya.github.io/cv/ (English) and /cv/he/ (Hebrew).

It takes the phone layout that mobile.py builds (out/cv-yarden-amir[-he]-mobile.html), lets its layout
script run in Chromium, keeps the finished markup and styles without the script, and adds a bar at the
top and the bottom: back to the flyer, and the desktop CV as a PDF to download.

Usage: cv_html.py <mobile.py out folder> <studioya.github.io checkout>"""
import json, os, re, subprocess, sys

OUT, SITE = sys.argv[1], sys.argv[2]
PAGES = {
    'cv-yarden-amir': dict(path='cv', lang='en', dir='ltr', title='Yarden Amir — CV',
                           flyer='https://job.yardenamir.com/', back='Back to the flyer',
                           pdf='../pdf/cv-yarden-amir.pdf', get='Download the PDF'),
    'cv-yarden-amir-he': dict(path='cv/he', lang='he', dir='rtl', title='ירדן עמיר — קורות חיים',
                              flyer='https://job.yardenamir.com/he/', back='חזרה לפלייר',
                              pdf='../../pdf/cv-yarden-amir-he.pdf', get='הורדת קורות החיים (<bdi>PDF</bdi>)'),
}

CAPTURE = r"""
const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch(), out = {};
  for (const d of JSON.parse(process.argv[2])) {
    const pg = await b.newPage({viewport: {width: 420, height: 900}});
    await pg.goto('file://' + process.argv[1] + '/' + d + '-mobile.html');
    await pg.waitForFunction(() => document.body.dataset.ready === '1');
    await pg.evaluate(() => document.fonts.ready);
    out[d] = await pg.evaluate(() => ({
      css: [...document.querySelectorAll('style')].map((s) => s.textContent).join('\n'),
      fonts: [...document.querySelectorAll('link[rel=stylesheet]')].map((l) => l.href),
      body: [...document.querySelectorAll('section.pg')].map((s) => s.outerHTML).join('')}));
  }
  console.log(JSON.stringify(out)); await b.close();
})();
"""

# the bar: two plain ink-outlined links, square corners, a 44px touch height
BAR_CSS = """
body { max-width: 560px; margin: 0 auto !important; }
.cvbar { display: flex; flex-wrap: wrap; gap: 10px; justify-content: flex-end; padding: 16px 22px; }
/* the CV a point larger than the PDF's phone layout: everything in it scales together */
section.pg { zoom: 1.09; }
section.pg .cvroles { white-space: nowrap !important; margin-bottom: 12px; }
.cvbar a { display: inline-flex; align-items: center; min-height: 44px; box-sizing: border-box; padding: 0 14px;
  border: 1px solid #262422; color: #262422; text-decoration: none; font: 500 13px/1.2 'IBM Plex Mono', 'IBM Plex Sans Hebrew', ui-monospace, Menlo, monospace; }
.cvbar a.get { background: #262422; color: #FFFFFF; }
.cvbar a:focus-visible { outline: 2px solid #262422; outline-offset: 2px; }
@media (hover: hover) { .cvbar a.get:hover { background: repeating-linear-gradient(45deg, #262422 0 2.4px, #4a4642 2.4px 4.8px); } }
"""

# shrink the descriptor line, from its own size down, until it fits the column on one line
FIT_JS = """
(function () {
  function fit() {
    document.querySelectorAll('.cvroles').forEach(function (e) {
      var sec = e.closest('section'), cs = getComputedStyle(sec);
      var room = sec.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
      var s = 14; e.style.setProperty('font-size', s + 'px', 'important');
      while (e.scrollWidth > room && s > 8) { s -= 0.25; e.style.setProperty('font-size', s + 'px', 'important'); }
    });
  }
  fit();
  if (document.fonts) document.fonts.ready.then(fit);
  addEventListener('resize', fit);
})();
"""

if __name__ == '__main__':
    js = subprocess.run(['node', '-e', CAPTURE, OUT, json.dumps(list(PAGES))], capture_output=True, text=True, check=True,
                        cwd='/tmp').stdout
    got = json.loads(js)
    for d, p in PAGES.items():
        m = got[d]
        # the descriptor line (Designer · …) stays on one line: it is marked here and fitted to the column below
        roles = re.search(r'<div style="[^"]*">(Designer · Making[^<]*|מעצב רב תחומי[^<]*)</div>', m['body'])
        assert roles, d
        m['body'] = m['body'].replace(roles.group(0), roles.group(0).replace('<div ', '<div class="cvroles" ', 1), 1)
        bar = ('<nav class="cvbar" aria-label="%s"><a href="%s">%s</a><a class="get" href="%s" download>%s</a></nav>'
               % ('קישורים' if p['lang'] == 'he' else 'Links', p['flyer'], p['back'], p['pdf'], p['get']))
        html = ('<!doctype html>\n<html lang="%s" dir="%s">\n<head>\n<meta charset="utf-8">\n'
                '<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>%s</title>\n'
                '%s\n<style>%s\n%s</style>\n</head>\n<body>\n%s\n%s\n%s\n<script>%s</script>\n</body>\n</html>\n') % (
            p['lang'], p['dir'], p['title'],
            '\n'.join('<link href="%s" rel="stylesheet">' % f.replace('&', '&amp;') for f in m['fonts']),
            m['css'].replace('100%%', '100%'), BAR_CSS, bar, m['body'], bar, FIT_JS)
        dest = os.path.join(SITE, p['path'])
        os.makedirs(dest, exist_ok=True)
        open(os.path.join(dest, 'index.html'), 'w').write(html)
        print(d, '->', os.path.join(p['path'], 'index.html'), len(html))
