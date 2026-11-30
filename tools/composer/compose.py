#!/usr/bin/env python3
"""PDF composer (experiment, not wired into anything).

Reads a project spec (JSON: pages of text, tables and images) and composes A4-landscape boards.
For each page it tries several arrangements and keeps the best-scoring one. The rules come from
Yarden's work:

- Never crop the work: every photo keeps its true proportions. Rows are justified so the images
  exactly fill the width, the way a catalogue sets plates.
- A test series is a matrix: same-size cells, like the test plate, labelled at the axes instead of
  under every photo.
- The surface is the skill's: tape labels, Title (year; materials) captions with the title in bold
  italic, photo credits in the image corner, no orphans, a machine folio ("sheet 02 of 10").

Usage: compose.py project.json out_dir
"""
import json, os, sys, math, itertools, subprocess, html as H
from PIL import Image

PW, PH = 1123, 794
M = dict(t=48, b=48, l=56, r=56)
HEAD = 22                       # running header band
BOX = (M['l'], M['t'] + HEAD + 14, PW - M['l'] - M['r'], PH - M['t'] - M['b'] - 2 * (HEAD + 14))
GAP = 16
CAP = 34                        # caption band under a plate (two short lines)
SERIF, MONO = "'EB Garamond', Garamond, serif", "'IBM Plex Mono', ui-monospace, monospace"


def text_height(t, w, size, lh=1.4):
    if not t: return 0
    per = max(8, int(w / (size * 0.47)))
    return math.ceil(len(t) / per) * size * lh


def block_height(pg, w):
    h = 22 + 12                                                  # tape + gap
    h += text_height(pg.get('title', ''), w, 34, 1.08) + 12
    h += text_height(pg.get('body', ''), w, 18, 1.45) + (14 if pg.get('body') else 0)
    if pg.get('rows'): h += 30 + 30 * len(pg['rows'])
    if pg.get('notes'): h += 20 * len(pg['notes'])
    return h


def justify(aspects, W, H, caps=True):
    """Best split of images (in order) into 1-3 justified rows inside W x H. Returns (score, rows)."""
    n = len(aspects); best = None
    for k in range(1, min(3, n) + 1):
        for cuts in itertools.combinations(range(1, n), k - 1):
            idx = [0, *cuts, n]; rows = []; total = 0
            for a, b in zip(idx, idx[1:]):
                asp = aspects[a:b]; h = (W - GAP * (len(asp) - 1)) / sum(asp)
                rows.append((list(range(a, b)), h)); total += h + (CAP if caps else 0)
            total += GAP * (k - 1)
            s = min(1, H / total)                               # shrink to fit, never crop
            rows = [(r, h * s) for r, h in rows]
            used = sum(h * (W - GAP * (len(r) - 1)) * s for r, h in rows) / (W * H)
            hs = [h for _, h in rows]
            even = min(hs) / max(hs)
            small = min(hs) < 150
            score = used + 0.25 * even - (0.5 if small else 0) - 0.04 * k
            if not best or score > best[0]: best = (score, rows, s)
    return best


def layouts(pg, imgs):
    asp = [i['aspect'] for i in imgs]
    X, Y, W, Hh = BOX
    out = []
    # text column beside the plates (either side)
    for side in ('left', 'right'):
        tw = 300 if max((len(r) for r in pg.get('rows', [[]])), default=0) <= 3 else 420
        bh = block_height(pg, tw)
        if bh > Hh: continue
        r = justify(asp, W - tw - 48, Hh)
        tx = X if side == 'left' else X + W - tw
        ix = X + tw + 48 if side == 'left' else X
        out.append(('side-' + side, r[0] + (0.02 if side == 'left' else 0), dict(text=(tx, Y, tw), plates=(ix, Y, W - tw - 48, Hh, r))))
    # text band above the plates
    bh = block_height(pg, min(W, 760))
    if bh < Hh * 0.45:
        r = justify(asp, W, Hh - bh - 24)
        out.append(('top', r[0] - 0.03, dict(text=(X, Y, min(W, 760)), plates=(X, Y + bh + 24, W, Hh - bh - 24, r))))
    # matrix: a test series in equal cells, labelled at the axes
    if pg.get('matrix'):
        rl, cl = pg['matrix']['rows'], pg['matrix']['cols']
        tw = 260; mw = W - tw - 48 - 110; cw = (mw - GAP * (len(cl) - 1)) / len(cl)
        a = sum(asp) / len(asp); ch = cw / a
        mh = 26 + len(rl) * ch + (len(rl) - 1) * GAP
        if mh > Hh: s = Hh / mh; cw *= s; ch *= s
        out.append(('matrix', 2.0, dict(text=(X, Y, tw), matrix=(X + tw + 48, Y, cw, ch, rl, cl))))
    return out


def caption(i):
    c = i.get('caption')
    if not c: return ''
    if isinstance(c, str): return '<div class="cap">%s</div>' % H.escape(c)
    t = '<b><i>%s</i></b>' % H.escape(c['title'])
    if c.get('year') or c.get('materials'):
        t += ' (%s; %s)' % (H.escape(c.get('year', '[year]')), H.escape(c.get('materials', '')))
    if c.get('note'): t += '<div class="note">%s</div>' % H.escape(c['note'])
    return '<div class="cap">%s</div>' % t


def plate(i, x, y, w, h):
    cr = '<span class="credit">%s</span>' % H.escape(i['credit']) if i.get('credit') else ''
    return ('<figure style="left:%.1fpx;top:%.1fpx;width:%.1fpx"><div class="img" style="height:%.1fpx">'
            '<img src="file://%s" alt="%s">%s</div>%s</figure>') % (x, y, w, h, i['path'], H.escape(i.get('alt', '')), cr, caption(i))


def text_block(pg, x, y, w, n):
    s = '<div class="text" style="left:%dpx;top:%dpx;width:%dpx">' % (x, y, w)
    s += '<div class="tape%s">%s</div>' % (' even' if n % 2 == 0 else '', H.escape(pg['label']))
    s += '<h2>%s</h2>' % H.escape(pg['title'])
    if pg.get('body'): s += '<p>%s</p>' % H.escape(pg['body'])
    if pg.get('rows'):
        s += '<table>' + ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % H.escape(c) for c in r) for r in pg['rows']) + '</table>'
    if pg.get('notes'): s += '<div class="notes">%s</div>' % '<br>'.join(H.escape(n) for n in pg['notes'])
    return s + '</div>'


def compose_page(pg, n, total, project):
    imgs = pg.get('images', [])
    if pg.get('cover'):
        return cover(pg, project, n, total)
    best = max(layouts(pg, imgs), key=lambda L: L[1])
    name, _, L = best
    body = text_block(pg, *L['text'], n)
    if 'plates' in L:
        X, Y, W, Hh, (score, rows, s) = L['plates']
        tot = sum(h + CAP for _, h in rows) + GAP * (len(rows) - 1)
        y = Y + max(0, (Hh - tot) / 2)
        for r, h in rows:
            ws = [imgs[k]['aspect'] * h for k in r]; rw = sum(ws) + GAP * (len(r) - 1)
            x = X + (W - rw) / 2
            for k, wk in zip(r, ws):
                body += plate(imgs[k], x, y, wk, h); x += wk + GAP
            y += h + CAP + GAP
        if pg.get('caption'):
            body += '<div class="groupcap" style="left:%.1fpx;top:%.1fpx">%s</div>' % (X + (W - rw) / 2, y - CAP - GAP + 8, caption({'caption': pg['caption']}))
    else:
        X, Y, cw, ch, rl, cl = L['matrix']
        body += ''.join('<div class="axis col" style="left:%.1fpx;top:%dpx;width:%.1fpx">%s</div>' % (X + 110 + j * (cw + GAP), Y, cw, H.escape(c)) for j, c in enumerate(cl))
        for i_, rlab in enumerate(rl):
            yy = Y + 26 + i_ * (ch + GAP)
            body += '<div class="axis row" style="left:%dpx;top:%.1fpx;height:%.1fpx">%s</div>' % (X, yy, ch, H.escape(rlab))
            for j in range(len(cl)):
                k = i_ * len(cl) + j
                if k < len(imgs):
                    i = imgs[k]
                    body += '<figure style="left:%.1fpx;top:%.1fpx;width:%.1fpx"><div class="img" style="height:%.1fpx"><img src="file://%s" alt="%s"></div></figure>' % (X + 110 + j * (cw + GAP), yy, cw, ch, i['path'], H.escape(i.get('alt', '')))
    return frame(body, project, n, total, name)


def cover(pg, project, n, total):
    i = pg['images'][0]
    X, Y, W, Hh = M['l'], M['t'], PW - M['l'] - M['r'], PH - M['t'] - M['b'] - HEAD - 14
    ih = Hh; iw = i['aspect'] * ih
    if iw > W * 0.62: iw = W * 0.62; ih = iw / i['aspect']
    body = plate(i, X + W - iw, Y + (Hh - ih - CAP) / 2, iw, ih)
    body += ('<div class="cover" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"><div class="tape">%s</div>'
             '<div><h1>%s</h1><p class="lead">%s</p></div><div><div class="toc">%s</div><div class="sig">%s<span>Yarden Amir</span></div></div></div>') % (
        X, Y, W - iw - 56, Hh, H.escape(pg['label']), pg['title'], H.escape(pg['body']),
        ''.join('<div><span>%s</span>%s</div>' % (H.escape(a), H.escape(b)) for a, b in pg.get('toc', [])), PLATE)
    return frame(body, project, n, total, 'cover', head=False)


def frame(body, project, n, total, name, head=True):
    hd = ('<div class="run top"><span>%s</span><span>YARDEN AMIR</span></div>' % H.escape(project['running'])) if head else ''
    return ('<section class="pg" data-layout="%s">%s%s<div class="run bot"><span>yardenamir.com</span>'
            '<span>sheet %02d of %02d</span></div></section>') % (name, hd, body, n, total)


def plate_svg(r=4.6):
    g = r / 2; sp = [.13 * r, .185 * r, .26 * r]; tw = .07 * r; op = [.55, .8, 1]; w = 6 * r + 2 * g
    s = '<svg width="%g" height="%g" viewBox="0 0 %g %g" aria-hidden="true"><defs>' % (w, w, w, w)
    for i, p in enumerate(sp):
        s += '<pattern id="h%d" patternUnits="userSpaceOnUse" width="%g" height="%g" patternTransform="rotate(45)"><rect width="%g" height="%g" fill="#262422"/></pattern>' % (i, p, p, p, tw)
    s += '</defs>'
    for j in range(3):
        for i in range(3):
            cx, cy = r + i * (2 * r + g), r + j * (2 * r + g)
            s += '<circle cx="%g" cy="%g" r="%g" fill="url(#h%d)" opacity="%g"/><circle cx="%g" cy="%g" r="%g" fill="none" stroke="#262422" stroke-width="%g" stroke-opacity=".6"/>' % (cx, cy, r, i, op[j], cx, cy, r, .05 * r)
    return s + '</svg>'


PLATE = plate_svg()

CSS = """
@page{size:{PW}px {PH}px;margin:0}html,body{margin:0}body{-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{position:relative;width:{PW}px;height:{PH}px;overflow:hidden;background:#fff;color:#262422;font-family:{SERIF};font-variant-numeric:oldstyle-nums;break-after:page}
.pg *{box-sizing:border-box}
.run{position:absolute;left:56px;right:56px;display:flex;justify-content:space-between;font:400 11px/1 {MONO};color:#5F5A52;letter-spacing:.02em}
.run.top{top:48px}.run.bot{bottom:48px}
.tape{display:inline-block;align-self:flex-start;background:#262422;color:#fff;font:700 13px/1 {MONO};text-transform:uppercase;letter-spacing:.01em;padding:6px 9px 5px;transform:rotate(-.6deg);white-space:nowrap}
.tape.even{transform:rotate(.5deg)}
.text{position:absolute;display:flex;flex-direction:column;gap:12px}
h1{margin:0;font-size:84px;line-height:.92;font-weight:500;letter-spacing:-.005em;text-wrap:balance}
h2{margin:0;font-size:34px;line-height:1.08;font-weight:500;letter-spacing:-.005em;text-wrap:balance}
p{margin:0;font-size:18px;line-height:1.45;text-wrap:pretty}p.lead{font-size:21px;line-height:1.35;margin-top:20px}
table{border-collapse:collapse;font:400 12.5px/1.3 {MONO};margin-top:6px}
td{padding:7px 14px 7px 0;border-top:1px solid rgba(38,36,34,.18)}tr:last-child td{border-bottom:1px solid rgba(38,36,34,.18)}
tr:first-child td{color:#5F5A52;font-size:11px;border-top:0;padding-top:0}
.notes{font:400 12px/1.55 {MONO};color:#5F5A52}
figure{position:absolute;margin:0}
.img{position:relative;overflow:hidden}.img img{display:block;width:100%;height:100%;object-fit:contain}
.credit{position:absolute;left:0;bottom:0;background:#fff;color:#262422;font:400 10px/1 {MONO};padding:4px 6px 3px}
.cap{margin-top:8px;font-size:14px;line-height:1.3;text-wrap:pretty}.cap .note{font:400 11px/1.4 {MONO};color:#5F5A52;margin-top:2px}
.axis{position:absolute;font:400 11px/1.3 {MONO};color:#5F5A52;text-transform:uppercase}
.axis.col{height:20px}.axis.row{width:100px;display:flex;align-items:center}
.cover{position:absolute;display:flex;flex-direction:column;justify-content:space-between}
.toc{font:400 12px/1.4 {MONO}}.toc div{display:flex;gap:14px;padding:7px 0;border-top:1px solid rgba(38,36,34,.18)}.toc div:last-child{border-bottom:1px solid rgba(38,36,34,.18)}
.toc span{color:#5F5A52;width:56px;flex:none}
.sig{display:flex;align-items:center;gap:10px;margin-top:22px;font-size:22px;font-weight:500;letter-spacing:-.005em}
.groupcap{position:absolute}
""".replace("{PW}", str(PW)).replace("{PH}", str(PH)).replace("{SERIF}", SERIF).replace("{MONO}", MONO)


def main(spec_path, out):
    spec = json.load(open(spec_path))
    base = os.path.dirname(os.path.abspath(spec_path))
    for pg in spec['pages']:
        for i in pg.get('images', []):
            i['path'] = os.path.join(base, i['src']) if not i['src'].startswith('/') else i['src']
            with Image.open(i['path']) as im: i['aspect'] = im.width / im.height
    for pg in spec['pages']:
        pass
    pages = [compose_page(pg, k + 1, len(spec['pages']), spec) for k, pg in enumerate(spec['pages'])]
    no_orph = open(os.path.join(os.path.dirname(__file__), 'no-orphans.js')).read()
    doc = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,600&family=IBM+Plex+Mono:wght@400;500;700&display=swap" rel="stylesheet">'
           '<style>%s</style></head><body>%s<script>%s</script></body></html>') % (CSS, ''.join(pages), no_orph.replace("'#app *'", "'.pg *'").replace(",#dock,#warn", ""))
    out = os.path.abspath(out); os.makedirs(out, exist_ok=True)
    hp = os.path.join(out, spec['slug'] + '.html'); open(hp, 'w').write(doc)
    js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:%d,height:%d}});
await p.goto('file://%s',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.pdf({path:'%s',width:'%dpx',height:'%dpx',printBackground:true,preferCSSPageSize:true});
const L=await p.evaluate(()=>[...document.querySelectorAll('.pg')].map(s=>s.dataset.layout));console.log(L.join(' '));
const n=await p.evaluate(()=>document.querySelectorAll('.pg').length);
for(let i=0;i<n;i++){const r=await p.evaluate(i=>{const e=document.querySelectorAll('.pg')[i].getBoundingClientRect();return {x:e.x,y:e.y+scrollY,width:e.width,height:e.height}},i);
 await p.screenshot({path:'%s/page-'+String(i+1).padStart(2,'0')+'.png',clip:r,fullPage:true});}
await b.close()})()""" % (PW, PH, hp, os.path.join(out, spec['slug'] + '.pdf'), PW, PH, out)
    open(os.path.join(out, 'render.js'), 'w').write(js)
    subprocess.run(['node', os.path.join(out, 'render.js')], check=True)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
