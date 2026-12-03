#!/usr/bin/env python3
"""Flyer v14, CV links: the Hebrew flyer links the Hebrew CV PDF, and on a phone the CV button opens the CV
as a web page (studioya.github.io/cv/, /cv/he/) instead of a PDF, and its WhatsApp and Instagram buttons read in Hebrew. The portfolio PDFs still go to their
-mobile copies on a phone. Edits v14e/index.html and v14h/index.html in place; run make_live.py after.
Safe to run again: each change is made only if it is not there yet."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = 'a.href = a.href.replace(/\\.pdf$/, "-mobile.pdf");'
NEW = ('a.href = /\\/cv-yarden-amir(-he)?\\.pdf$/.test(a.href) ? "https://studioya.github.io/cv/" + (/-he\\.pdf$/.test(a.href) ? "he/" : "")'
       ' : a.href.replace(/\\.pdf$/, "-mobile.pdf");')

for lang in ('e', 'h'):
    f = os.path.join(ROOT, 'v14' + lang, 'index.html'); h = open(f).read()
    if OLD in h:
        assert h.count(OLD) == 1; h = h.replace(OLD, NEW)
    assert h.count(NEW) == 1
    if lang == 'h' and 'pdf/cv-yarden-amir.pdf' in h:
        assert h.count('pdf/cv-yarden-amir.pdf') == 1; h = h.replace('pdf/cv-yarden-amir.pdf', 'pdf/cv-yarden-amir-he.pdf')
    if lang == 'h':  # the contact buttons in Hebrew
        for en, he in (('>WhatsApp</a>', '>וואטסאפ</a>'), ('>Instagram</a>', '>אינסטגרם</a>')):
            if en in h:
                assert h.count(en) == 1; h = h.replace(en, he)
    open(f, 'w').write(h)
    print('v14' + lang, 'ok')
