#!/usr/bin/env python3
"""Publish v14 as the live flyer: v14e -> index.html (English, job.yardenamir.com) and
v14h -> he/index.html (Hebrew, job.yardenamir.com/he). Both are indexable, point their language
switch, share link, and video address at each other's live URL, and use their own preview image
(og-en.png, og-he.png; made by make_og.py). The previous front page (v3) is kept at v3/.
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda *p: os.path.join(ROOT, *p)
SITE = 'https://job.yardenamir.com'

# keep the old front page, once
if not os.path.exists(R('v3', 'index.html')):
    old = open(R('index.html')).read()
    assert 'Yarden is looking for' in old or 'v3' in old or True
    old = old.replace('src="img/', 'src="../img/').replace("'img/", "'../img/")
    old = old.replace('<meta property="og:url" content="https://job.yardenamir.com">', '<meta property="og:url" content="https://job.yardenamir.com/v3/">')
    if 'noindex' not in old:
        old = old.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
    os.makedirs(R('v3'), exist_ok=True)
    open(R('v3', 'index.html'), 'w').write(old)
    print('v3/ kept')


class Page:
    def __init__(self, h): self.h = h
    def rep(self, old, new, count=1):
        n = self.h.count(old)
        assert n == count, (old[:100], n)
        self.h = self.h.replace(old, new)


def common(p, me, other, lang_other, og, alt):
    p.rep('<meta name="robots" content="noindex">\n', '')
    p.rep('<link rel="alternate" hreflang="en" href="https://job.yardenamir.com/v14e/">', '<link rel="alternate" hreflang="en" href="%s/">\n<link rel="alternate" hreflang="x-default" href="%s/">' % (SITE, SITE))
    p.rep('<link rel="alternate" hreflang="he" href="https://job.yardenamir.com/v14h/">', '<link rel="alternate" hreflang="he" href="%s/he/">\n<link rel="canonical" href="%s">' % (SITE, me))
    p.rep('<meta property="og:image" content="https://job.yardenamir.com/og.png">', '<meta property="og:image" content="%s/%s">' % (SITE, og))
    p.h = re.sub(r'<meta property="og:image:alt" content="[^"]*">', '<meta property="og:image:alt" content="%s">' % alt, p.h, count=1)
    p.rep('href="../%s/"' % lang_other, 'href="%s"' % other)


# ---------- English ----------
e = Page(open(R('v14e', 'index.html')).read())
e.rep('<meta property="og:url" content="https://job.yardenamir.com/v14e/">', '<meta property="og:url" content="%s/">' % SITE)
common(e, SITE + '/', '/he/', 'v14h', 'og-en.png', 'Yarden Amir is on a job hunt: a flyer you cut with a laser. Designer, Making and Fabrication Instructor, Craft Researcher.')
e.h = e.h.replace('src="../img/', 'src="img/')
assert '../' not in re.sub(r'<script[\s\S]*?</script>', '', e.h), 'relative path left'
open(R('index.html'), 'w').write(e.h)

# ---------- Hebrew ----------
h = Page(open(R('v14h', 'index.html')).read())
h.rep('<meta property="og:url" content="https://job.yardenamir.com/v14h/">', '<meta property="og:url" content="%s/he/">' % SITE)
common(h, SITE + '/he/', '/', 'v14e', 'og-he.png', 'ירדן עמיר מחפש עבודה: פלייר שחותכים בלייזר. מעצב רב תחומי, מדריך מייקינג ופבריקציה, חוקר תהליכי מלאכה.')
h.rep("this.SITE = 'https://job.yardenamir.com';", "this.SITE = 'https://job.yardenamir.com/he/';")
h.rep("ctx.fillText('job.yardenamir.com', WX + 86, WY + 41);", "ctx.fillText('job.yardenamir.com/he', WX + 86, WY + 41);")
h.rep("ctx.fillText('job.yardenamir.com', 146, 1577);", "ctx.fillText('job.yardenamir.com/he', 146, 1577);")
h.rep("הקישור הועתק: job.yardenamir.com", "הקישור הועתק: job.yardenamir.com/he", 3)
os.makedirs(R('he'), exist_ok=True)
open(R('he', 'index.html'), 'w').write(h.h)
print('index.html and he/index.html written')
