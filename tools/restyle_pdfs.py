#!/usr/bin/env python3
"""Bring the portfolio and CV pages (the Claude Design canvas sources of the PDFs) in line with the
design system v2 and the yarden-design skill. Usage: restyle_pdfs.py <folder holding project/*.dc.html>

- Grounds: birch pages and cover panels become white (the G-code text panels keep birch).
- Section labels ("01 · QUESTION", "01  Experience") become tape labels: white Plex Mono 700 on an
  ink bar, slightly rotated. Every other oak (#7A5A30) text turns muted grey, except the moved
  coordinates in the G-code, which turn bold ink.
- Links: ink. Plex Mono 700 is loaded. Bezalel: 2020–2026.
Layout, copy, and images stay as they are.
"""
import re, sys, glob, os

INK, MUTED, OAK, BIRCH = '#262422', '#5F5A52', '#7A5A30', '#F1E9DC'
TAPE = ("display: inline-block; background: #262422; color: #FFFFFF; font-family: 'IBM Plex Mono', ui-monospace, Menlo, monospace; "
        "font-size: 13px; font-weight: 700; line-height: 1; letter-spacing: 0.01em; text-transform: uppercase; padding: 6px 9px 5px; "
        "white-space: nowrap; transform: rotate(%s)")
LABEL = re.compile(r'<div style="([^"]*color: #7A5A30[^"]*)">((?:\d\d)(?:&nbsp;| )[^<]{1,60})</div>')


def restyle(h, name):
    n = {}
    h = h.replace('IBM+Plex+Mono:wght@400;500&', 'IBM+Plex+Mono:wght@400;500;700&')
    # links
    h = h.replace('a{color:#7A5A30}', 'a{color:#262422;text-decoration:underline;text-underline-offset:2px}')
    h = h.replace('a{color:#7A5A30;text-decoration:none}', 'a{color:#262422;text-decoration:underline;text-underline-offset:2px}')
    h = h.replace('a:hover{color:#7A5A30}', 'a:hover{color:#262422;text-decoration:underline}')
    # grounds: page and cover panel birch -> white; text panels (padding 10px 12px) keep birch
    h, n['ground'] = re.subn(r'background:#F1E9DC\}', 'background:#FFFFFF}', h)
    h, k = re.subn(r'(box-sizing: border-box; background: )#F1E9DC', r'\1#FFFFFF', h); n['ground'] += k
    h, k = re.subn(r'(justify-content: space-between; min-height: 0; background: )#F1E9DC', r'\1#FFFFFF', h); n['ground'] += k
    # section labels -> tape
    i = [0]
    def tape(m):
        i[0] += 1
        st = m.group(1)
        keep = [d for d in st.split('; ') if d.split(':')[0].strip() in ('grid-column', 'margin-top', 'margin-bottom')]
        parent = h[:m.start()].rsplit('<div style="', 1)[-1]
        align = 'align-self: flex-start; ' if 'flex-direction: column' in parent.split('"')[0] else ''
        if 'grid-column' in st: align = 'justify-self: start; '
        extra = '; '.join(k for k in keep if not k.startswith('margin-bottom'))
        rot = '-0.6deg' if i[0] % 2 else '0.5deg'
        return '<div style="%s%s%s">%s</div>' % (align, TAPE % rot, ('; ' + extra) if extra else '', m.group(2))
    h, n['tape'] = LABEL.subn(tape, h)
    # moved G-code coordinates: bold ink
    h, n['coord'] = re.subn(r'<span style="color: #7A5A30">([XY]\d)', r'<span style="color: #262422; font-weight: 700">\1', h)
    # every other oak text -> muted
    h, n['oak'] = re.subn(r'color: #7A5A30', 'color: ' + MUTED, h)
    # facts
    h, n['bezalel'] = re.subn(r'2019–2026', '2020–2026', h)
    assert '#7A5A30' not in h, name
    return h, n


if __name__ == '__main__':
    root = sys.argv[1]
    for f in sorted(glob.glob(os.path.join(root, 'project', '*.dc.html'))):
        h, n = restyle(open(f).read(), os.path.basename(f))
        open(f, 'w').write(h)
        print(os.path.basename(f), {k: v for k, v in n.items() if v})
