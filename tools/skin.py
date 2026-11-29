#!/usr/bin/env python3
"""Apply Yarden's skin to the v6 flyer: v6/index.html in, v8b/ (birch) and v8w/ (white) out.

Only surface styles change. Every component, its order, and its copy stay as v6 has them.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'v6', 'index.html')
INK, MUTED = '#262422', '#5F5A52'
HAIR = 'border-bottom: 1px solid rgba(38, 36, 34, 0.18); '

GRAIN = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E"
         "%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/%3E"
         "%3CfeColorMatrix values='0 0 0 0 .15 0 0 0 0 .14 0 0 0 0 .13 0 0 0 .07 0'/%3E%3C/filter%3E"
         "%3Crect width='220' height='220' filter='url(%23n)'/%3E%3C/svg%3E\")")
RULE = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='400' height='4' preserveAspectRatio='none'%3E"
        "%3Cpath d='M0 2.1 C60 1.4 110 2.7 170 2 S290 1.3 330 2.3 S380 2.6 400 1.9' fill='none' stroke='%23262422' "
        "stroke-opacity='.5' stroke-width='1.1' stroke-linecap='round'/%3E%3C/svg%3E\")")

SKIN = """
/* paper grain: v6's own pass, kept as is (a data-URL override here broke the story capture) */
.sk-tape{display:inline-block;align-self:flex-start;background:%(ink)s;color:#fff;
  font:700 13px/1 'IBM Plex Mono',ui-monospace,monospace;text-transform:uppercase;letter-spacing:.01em;
  padding:6px 9px 5px;transform:rotate(-.6deg)}
.sk-tape.even{transform:rotate(.5deg)}
.sk-tag{position:relative;border:1px solid %(ink)s !important;border-radius:0 !important;padding:6px 12px 6px 24px !important}
.sk-tag::before{content:"";position:absolute;left:9px;top:50%%;width:6px;height:6px;margin-top:-3px;
  border-radius:50%%;border:1px solid %(ink)s;background:%(ground)s}
#stage .sk-row{border-bottom:0 !important;background:%(rule)s left bottom/100%% 4px no-repeat !important}
#stage .sk-rule-top{border-top:0 !important;background:%(rule)s left top/100%% 4px no-repeat !important}
.sk-primary{background:%(ink)s !important;color:#fff !important}
.sk-primary:hover{background:repeating-linear-gradient(45deg,%(ink)s 0 2.4px,#4a4642 2.4px 4.8px) !important}
a:focus-visible,button:focus-visible{outline:2px solid %(ink)s;outline-offset:2px}
/* dock: terracotta leaves the UI; the dark bed takes birch buttons with an engraved hover */
.btn.primary{background:#F1E9DC;border-color:#F1E9DC;color:%(ink)s}
.btn.primary:hover:not(:disabled){background:repeating-linear-gradient(45deg,#F1E9DC 0 2.4px,#D9CFBF 2.4px 4.8px)}
.shp[aria-checked="true"]{background:#F1E9DC;border-color:#F1E9DC}
.btn:focus-visible,.arm:focus-visible,#warn:focus-visible{outline-color:#F1E9DC}
/* the START cap is the machine's red, not the brand's */
#dock .arm .cap::after{background:radial-gradient(circle at 38%% 30%%,#FF8A7A 0,#F0473A 24%%,#D42A20 58%%,#8A140E 100%%);box-shadow:0 3px 0 #5E0D08,0 4px 6px rgba(0,0,0,.45),inset 0 -2px 3px rgba(0,0,0,.25)}
#dock .arm:active .cap::after{box-shadow:0 0 0 #5E0D08,0 1px 2px rgba(0,0,0,.45),inset 0 -1px 2px rgba(0,0,0,.25)}
.arm .lz i{background:#E5322B}
"""


def skin(html, ground, folder):
    head, rest = html.split('<div id="app"', 1)
    app, tail = rest.split('<script', 1)
    app = '<div id="app"' + app
    n = {}

    def sub(pat, rep, s, key, count=0):
        s2, k = re.subn(pat, rep, s, count=count)
        n[key] = k
        return s2

    # section labels -> tape
    i = [0]
    def tape(m):
        i[0] += 1
        return '<div class="sk-tape%s">' % (' even' if i[0] % 2 == 0 else '')
    app = sub(r'<div style="font-family: \'IBM Plex Mono\'[^"]*letter-spacing: 0\.08em[^"]*border-bottom: 1px solid #262422">', tape, app, 'tape')
    # chips -> hang tags
    app = sub(r'style="(border: 1px solid rgba\(38, 36, 34, 0\.18\); border-radius: 2px; padding: 6px 12px;[^"]*)"',
              lambda m: 'class="sk-tag" style="' + m.group(1).replace('rgba(38, 36, 34, 0.18)', INK) + '"', app, 'tag')
    # hairline rows -> hand-ruled
    app = sub(r'(<(?:li|a)\b[^>]*?)style="([^"]*?)' + re.escape(HAIR), r'\1class="sk-row" style="\2', app, 'row')
    app = sub(r'style="([^"]*?)border-top: 1px solid rgba\(38, 36, 34, 0\.18\);?\s*', r'class="sk-rule-top" style="\1', app, 'top')
    # primary CTA -> ink
    app = sub(r'style="([^"]*?)background: #B4593A; ', r'class="sk-primary" style="\1', app, 'primary')
    # oak text -> muted; accent links -> ink
    app = sub(r'color: #7A5A30; text-decoration: underline', 'color: %s; text-decoration: underline' % INK, app, 'link')
    app = sub(r'color: #7A5A30', 'color: ' + MUTED, app, 'oak')
    if ground != '#F1E9DC':
        app = app.replace('background: #F1E9DC', 'background: ' + ground, 1)

    expect = {'tape': 4, 'tag': 11, 'row': 8, 'top': 1, 'primary': 1}
    for k, v in expect.items():
        assert n[k] == v, (k, n[k], v)

    head = head.replace('IBM+Plex+Mono:wght@400;500', 'IBM+Plex+Mono:wght@400;500;700')
    head = head.replace('job.yardenamir.com/v6/', 'job.yardenamir.com/%s/' % folder)
    head = head.replace('</head>', '<style id="skin">%s</style>\n</head>' % (SKIN % dict(ink=INK, ground=ground, grain=GRAIN, rule=RULE)), 1)
    assert 'noindex' in head
    # script: the story image and the START cap lose terracotta; colour comes from the machine
    s = '<script' + tail
    s = s.replace("ctx.fillStyle = '#B4593A'; ctx.fillRect(110, 1500, 860, 124);", "ctx.fillStyle = '%s'; ctx.fillRect(110, 1500, 860, 124);" % INK)
    s = s.replace("ctx.fillStyle = '#7A5A30'; ctx.font = '500 26px '", "ctx.fillStyle = '%s'; ctx.font = '500 26px '" % MUTED)
    if ground != '#F1E9DC':
        s = s.replace("const BG = '#F1E9DC'", "const BG = '%s'" % ground)
        s = s.replace("backgroundColor: '#F1E9DC'", "backgroundColor: '%s'" % ground)
        s = s.replace("'rgba(241,233,220,'", "'rgba(255,255,255,'")
        head = head.replace('#stage{background:#F1E9DC}', '#stage{background:%s}' % ground)
    return head + app + s, n


if __name__ == '__main__':
    html = open(SRC).read()
    for folder, ground in (('v8b', '#F1E9DC'), ('v8w', '#FFFFFF')):
        out, n = skin(html, ground, folder)
        os.makedirs(os.path.join(ROOT, folder), exist_ok=True)
        open(os.path.join(ROOT, folder, 'index.html'), 'w').write(out)
        print(folder, n)
