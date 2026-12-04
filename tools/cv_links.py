#!/usr/bin/env python3
"""Flyer v14, CV links: the Hebrew flyer links the Hebrew CV PDF, and on a phone the CV and portfolio buttons open
web pages (studioya.github.io/cv/, /lasers-ceramics/, ...; /he/ under each) instead of PDFs, and its WhatsApp and Instagram buttons read in Hebrew. Edits v14e/index.html and v14h/index.html in place; run make_live.py after.
Safe to run again: each change is made only if it is not there yet."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = 'a.href = a.href.replace(/\\.pdf$/, "-mobile.pdf");'
NEW = ('var m = a.href.match(/\\/pdf\\/(.+?)(-he)?\\.pdf$/); '
       'if (m) a.href = "https://studioya.github.io/" + (m[1] === "cv-yarden-amir" ? "cv" : m[1]) + "/" + (m[2] ? "he/" : "");')
# the earlier rule: the CV to its page, the portfolios to their -mobile PDFs
MID = ('a.href = /\\/cv-yarden-amir(-he)?\\.pdf$/.test(a.href) ? "https://studioya.github.io/cv/" + (/-he\\.pdf$/.test(a.href) ? "he/" : "")'
       ' : a.href.replace(/\\.pdf$/, "-mobile.pdf");')

for lang in ('e', 'h'):
    f = os.path.join(ROOT, 'v14' + lang, 'index.html'); h = open(f).read()
    for old in (OLD, MID):  # either earlier rule becomes the current one
        if old in h:
            assert h.count(old) == 1; h = h.replace(old, NEW)
    assert h.count(NEW) == 1
    if lang == 'h' and 'pdf/cv-yarden-amir.pdf' in h:
        assert h.count('pdf/cv-yarden-amir.pdf') == 1; h = h.replace('pdf/cv-yarden-amir.pdf', 'pdf/cv-yarden-amir-he.pdf')
    if lang == 'h':  # the contact buttons in Hebrew
        for en, he in (('>WhatsApp</a>', '>וואטסאפ</a>'), ('>Instagram</a>', '>אינסטגרם</a>')):
            if en in h:
                assert h.count(en) == 1; h = h.replace(en, he)
    open(f, 'w').write(h)
    print('v14' + lang, 'ok')
