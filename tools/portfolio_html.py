#!/usr/bin/env python3
"""The three portfolios as web pages for phones, in English and Hebrew, the way cv_html.py makes the CV:
studioya.github.io/lasers-ceramics/, /parametric-objects/, /aumbry-2.0/ (and /he/ under each).

Each takes the phone layout that mobile.py builds (out/<doc>-mobile.html), lets its layout script run in Chromium,
keeps the finished markup and styles without the script, and adds a bar at the top and the bottom: back to the
flyer, and the desktop PDF to download. Pictures go to /img/ on the site (shared by both languages), loaded lazily.

Usage: portfolio_html.py <mobile.py out folder> <blob_m folder> <studioya.github.io checkout>"""
import json, os, re, shutil, subprocess, sys

OUT, BLOBS, SITE = sys.argv[1], sys.argv[2], sys.argv[3]
TITLES = {'lasers-ceramics': ('Lasers × Ceramics', 'לייזר × קרמיקה'),
          'parametric-objects': ('Parametric Objects', 'חפצים פרמטריים'),
          'aumbry-2.0': ('Aumbry 2.0', 'אמברי 2.0')}
PAGES = {}
for doc, (en, he) in TITLES.items():
    PAGES[doc] = dict(path=doc, lang='en', dir='ltr', title='Yarden Amir — ' + en, flyer='https://job.yardenamir.com/',
                      back='Back to the flyer', pdf='../pdf/%s.pdf' % doc, get='Download the PDF')
    PAGES[doc + '-he'] = dict(path=doc + '/he', lang='he', dir='rtl', title='ירדן עמיר — ' + he, flyer='https://job.yardenamir.com/he/',
                              back='חזרה לפלייר', pdf='../../pdf/%s-he.pdf' % doc, get='הורדת <bdi>PDF</bdi>')

CAPTURE = r"""
const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch(), out = {};
  for (const d of JSON.parse(process.argv[2])) {
    const pg = await b.newPage({viewport: {width: 420, height: 900}});
    await pg.goto('file://' + process.argv[1] + '/' + d + '-mobile.html');
    await pg.waitForFunction(() => document.body.dataset.ready === '1', null, {timeout: 60000});
    out[d] = await pg.evaluate(() => ({
      css: [...document.querySelectorAll('style')].map((s) => s.textContent).join('\n'),
      fonts: [...document.querySelectorAll('link[rel=stylesheet]')].map((l) => l.href),
      body: [...document.querySelectorAll('section.pg')].map((s) => s.outerHTML).join('\n')}));
  }
  console.log(JSON.stringify(out)); await b.close();
})();
"""

# the same bar as the CV page: two ink-outlined links, square corners, a 44px touch height, at the end of the line
BAR_CSS = """
body { max-width: 560px; margin: 0 auto !important; }
.cvbar { display: flex; flex-wrap: wrap; gap: 10px; justify-content: flex-end; padding: 16px 22px; }
.cvbar a { display: inline-flex; align-items: center; min-height: 44px; box-sizing: border-box; padding: 0 14px;
  border: 1px solid #262422; color: #262422; text-decoration: none; font: 500 13px/1.2 'IBM Plex Mono', 'IBM Plex Sans Hebrew', ui-monospace, Menlo, monospace; }
.cvbar a.get { background: #262422; color: #FFFFFF; }
.cvbar a:focus-visible { outline: 2px solid #262422; outline-offset: 2px; }
@media (hover: hover) { .cvbar a.get:hover { background: repeating-linear-gradient(45deg, #262422 0 2.4px, #4a4642 2.4px 4.8px); } }
/* the PDF's pages follow one another on the web page, a hairline between them */
section.pg + section.pg { border-top: 1px solid rgba(38, 36, 34, 0.18); }
"""

if __name__ == '__main__':
    got = json.loads(subprocess.run(['node', '-e', CAPTURE, OUT, json.dumps(list(PAGES))], capture_output=True,
                                    text=True, check=True, cwd='/tmp').stdout)
    os.makedirs(os.path.join(SITE, 'img'), exist_ok=True)
    used = set()
    for d, p in PAGES.items():
        m = got[d]
        body = m['body']
        for name in set(re.findall(r'file://[^"\')\s]*/blob_m/([0-9a-f]{32}\.[A-Za-z0-9]+)', body)):
            shutil.copy(os.path.join(BLOBS, name), os.path.join(SITE, 'img', name)); used.add(name)
        body = re.sub(r'file://[^"\')\s]*/blob_m/([0-9a-f]{32}\.[A-Za-z0-9]+)', r'/img/\1', body)
        body = body.replace('<img ', '<img loading="lazy" decoding="async" ')
        assert 'file://' not in body, d
        bar = ('<nav class="cvbar" aria-label="%s"><a href="%s">%s</a><a class="get" href="%s" download>%s</a></nav>'
               % ('קישורים' if p['lang'] == 'he' else 'Links', p['flyer'], p['back'], p['pdf'], p['get']))
        html = ('<!doctype html>\n<html lang="%s" dir="%s">\n<head>\n<meta charset="utf-8">\n'
                '<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>%s</title>\n'
                '%s\n<style>%s\n%s</style>\n</head>\n<body>\n%s\n%s\n%s\n</body>\n</html>\n') % (
            p['lang'], p['dir'], p['title'],
            '\n'.join('<link href="%s" rel="stylesheet">' % f.replace('&', '&amp;') for f in m['fonts']),
            m['css'], BAR_CSS, bar, body, bar)
        dest = os.path.join(SITE, p['path'])
        os.makedirs(dest, exist_ok=True)
        open(os.path.join(dest, 'index.html'), 'w').write(html)
        print(d, '->', p['path'] + '/index.html', len(html))
    print(len(used), 'pictures in img/')
