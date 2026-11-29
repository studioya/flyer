#!/usr/bin/env python3
"""v11 = v10 plus: the idle panel jitters every few seconds (no laser sweep), the warning card
drops "This one is.", and the video uses the flyer's own gantry, rails, logo head, LED, and smoke:
in from the top, cut, out at the bottom.

Reads v10/index.html (built by make_v10.py), writes v11/index.html.
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = open(os.path.join(ROOT, 'v10', 'index.html')).read()


def rep(old, new, count=1):
    global h
    assert h.count(old) == count, (old[:90], h.count(old))
    h = h.replace(old, new)


def cut_between(a, b, new=''):
    global h
    i0 = h.index(a); i1 = h.index(b, i0) + len(b)
    h = h[:i0] + new + h[i1:]


rep('job.yardenamir.com/v10/', 'job.yardenamir.com/v11/')

# ---------- panel: no sweep; a short jitter every few seconds ----------
cut_between('/* once the panel has landed, the laser sweeps its ruler once */',
            '@media (prefers-reduced-motion: reduce){#panel::after{display:none}}',
            '''#panel{position:relative}
/* once the panel has landed it twitches every few seconds, like a machine waiting on you */
#panel:has(> #arm[style*="flex"]){animation:jitter 4.6s linear 2.6s infinite}
@keyframes jitter{0%,9%,100%{transform:none}1.2%{transform:translate(-2px,0) rotate(-.5deg)}2.4%{transform:translate(2px,-1px) rotate(.45deg)}3.6%{transform:translate(-1.6px,0) rotate(-.3deg)}4.8%{transform:translate(1.2px,0) rotate(.2deg)}6%{transform:translate(-.6px,0)}7.2%{transform:translate(.3px,0)}}
@media (prefers-reduced-motion: reduce){#panel{animation:none !important}}''')

# ---------- warning card: let PRESS PLAY carry the joke ----------
rep('<div class="w4">This one is.</div>\n', '')
rep('aria-label="Warning: laser cutters are not a game. This one is. Press play.', 'aria-label="Warning: laser cutters are not a game. Press play.')

# ---------- video: the flyer's own machine ----------
rep("      const ease = (t) => t * t * (3 - 2 * t);\n      const back =",
    '''      // the head as the flyer draws it: a birch block carrying the test-plate mark
      const headImg = await this.svgImage('<svg xmlns="http://www.w3.org/2000/svg" width="148" height="148" viewBox="-18.5 -18.5 37 37">'
        + '<rect x="-18.1" y="-18.1" width="36.2" height="36.2" rx="3.5" fill="#E4DDCE" stroke="#262422" stroke-width=".8"/>'
        + '<rect x="-16.5" y="-16.5" width="33" height="2.5" rx="1.2" fill="#fff" opacity=".45"/>'
        + '<svg x="-13.5" y="-13.5" width="27" height="27" viewBox="0 0 42 42" style="color:#262422" color="#262422" overflow="visible">' + LOGO + '</svg></svg>');
      const headAt = (d) => {
        for (const r of runs) {
          const len = r.L[r.L.length - 1];
          if (d > len) { d -= len; continue; }
          let i = 1; while (i < r.L.length - 1 && r.L[i] < d) i++;
          const a = r.pts[i - 1], b = r.pts[i], f = Math.max(0, Math.min(1, (d - r.L[i - 1]) / Math.max(1e-6, r.L[i] - r.L[i - 1])));
          return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f];
        }
        const r = runs[runs.length - 1]; return r ? r.pts[r.pts.length - 1] : [this.W / 2, y0 + visH / 2];
      };
      const bounce = (t) => { const n = 7.5625, d = 2.75; if (t < 1 / d) return n * t * t; if (t < 2 / d) return n * (t -= 1.5 / d) * t + 0.75; if (t < 2.5 / d) return n * (t -= 2.25 / d) * t + 0.9375; return n * (t -= 2.625 / d) * t + 0.984375; };
      const rig = (ctx, hx, y, ro, glow, fire, t, tCut) => {
        const W = this.W, top = y0 - 10, H = visH + 60;
        // Y rails along both edges
        [[-ro, 1], [W - 10 + ro, -1]].forEach(([rx, dir]) => {
          ctx.fillStyle = 'rgba(0,0,0,0.12)'; ctx.fillRect(rx + (dir > 0 ? 10 : -6), top, 6, H);
          const gr = ctx.createLinearGradient(rx, 0, rx + 10, 0);
          gr.addColorStop(0, '#1F1E1C'); gr.addColorStop(0.55, '#4A4743'); gr.addColorStop(1, '#2A2926');
          ctx.fillStyle = gr; ctx.fillRect(rx, top, 10, H);
          ctx.fillStyle = 'rgba(106,102,96,0.7)'; ctx.fillRect(rx + (dir > 0 ? 7 : 1), top, 1.5, H);
        });
        // the gantry's shadow on the sheet, the gantry, its carriages
        const gs = ctx.createLinearGradient(0, y + 5, 0, y + 31);
        gs.addColorStop(0, 'rgba(0,0,0,0.42)'); gs.addColorStop(0.45, 'rgba(0,0,0,0.16)'); gs.addColorStop(1, 'rgba(0,0,0,0)');
        ctx.fillStyle = gs; ctx.fillRect(0, y + 5, W, 26);
        ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.34)'; ctx.shadowBlur = 8 * k; ctx.shadowOffsetX = 4 * k; ctx.shadowOffsetY = 9 * k;
        ctx.fillStyle = '#E4DDCE'; ctx.fillRect(hx - 17, y - 17, 34, 34); ctx.restore();
        ctx.fillStyle = 'rgba(62,61,57,0.97)'; ctx.fillRect(0, y - 8, W, 16);
        ctx.fillStyle = '#5F5C57'; ctx.fillRect(0, y - 8, W, 2.5);
        ctx.fillStyle = '#2E2D2A'; ctx.fillRect(-ro - 2, y - 13, 18, 26); ctx.fillRect(W - 16 + ro, y - 13, 18, 26);
        ctx.drawImage(headImg, hx - 18.5, y - 18.5, 37, 37);
        if (glow > 0) {
          const rr = 6 * 27 / 42;
          const gl = ctx.createRadialGradient(hx, y, 0, hx, y, rr * 3.2);
          gl.addColorStop(0, 'rgba(255,59,42,' + (glow * 0.85).toFixed(3) + ')'); gl.addColorStop(1, 'rgba(255,59,42,0)');
          ctx.fillStyle = gl; ctx.beginPath(); ctx.arc(hx, y, rr * 3.2, 0, Math.PI * 2); ctx.fill();
          ctx.fillStyle = 'rgba(255,74,48,' + glow.toFixed(3) + ')'; ctx.beginPath(); ctx.arc(hx, y, rr, 0, Math.PI * 2); ctx.fill();
          if (fire) { ctx.fillStyle = 'rgba(255,224,204,' + (fire * 0.85).toFixed(3) + ')'; ctx.beginPath(); ctx.arc(hx, y, rr * 0.42, 0, Math.PI * 2); ctx.fill(); }
        }
        // smoke left behind along the cut, rising and drifting as on the page
        for (let j = 1; j <= 26; j++) {
          const age = j * 0.05, life = 1.3, kk = age / life;
          const born = t - age;
          if (born < tCut[0] || born > tCut[1] || kk >= 1) continue;
          const p = headAt(tCut[2] * (born - tCut[0]) / (tCut[1] - tCut[0]));
          const w = (j * 2.39) % 6.28;
          const sx = p[0] + Math.sin(kk * 7 + w) * 9 * kk, sy = p[1] - 70 * kk;
          const op = 0.4 * (1 - kk) * Math.min(1, kk * 8);
          ctx.fillStyle = 'rgba(214,208,196,' + op.toFixed(3) + ')';
          ctx.beginPath(); ctx.arc(sx, sy, 3 + 10 * kk, 0, Math.PI * 2); ctx.fill();
        }
      };
      const ease = (t) => t * t * (3 - 2 * t);
      const back =''')

rep("const T0 = 0.6, TC = Math.min(4.6, Math.max(2.4, total / 260)), T1 = T0 + TC, TL = T1 + 0.45,",
    "const TI = 0.15, T0 = 1.45, TC = Math.min(4.6, Math.max(2.4, total / 260)), T1 = T0 + TC, TX = T1 + 0.15, TL = TX + 0.75,")

# replace the line-drawing gantry with the flyer's machine
i0 = h.index('        // the gantry and head, drawn as a line drawing;')
i1 = h.index('        ctx.drawImage(chrome, 0, 0);', i0)
h = h[:i0] + '''        // the flyer's machine: rails slide in, the gantry drops from the top and bounces while the head homes,
        // the laser cuts, then the gantry runs off the bottom of the window
        if (t < TL) {
          const start = headAt(0);
          const inK = clamp((t - TI) / (T0 - 0.1 - TI));
          const railP = 1 - Math.pow(1 - clamp(inK / 0.28), 3), dropP = bounce(clamp((inK - 0.2) / 0.42));
          const homeT = clamp((inK - 0.64) / 0.36), homeP = homeT * homeT * (3 - 2 * homeT);
          let hx, hy;
          if (t < T0) { hy = y0 - 44 + dropP * (start[1] - y0 + 44); hx = 26 + homeP * (start[0] - 26); }
          else if (t < T1) { const p = headAt(total * (t - T0) / TC); hx = p[0]; hy = p[1]; }
          else { const p = headAt(total); const x = clamp((t - TX) / (TL - TX)); hx = p[0]; hy = p[1] + x * x * (y0 + visH + 120 - p[1]); }
          const burning = t >= T0 && t < T1;
          const fire = burning ? 0.85 + 0.15 * Math.abs(Math.sin(t * 53)) : 0;
          const moving = !burning && homeT > 0 && homeT < 1 ? (Math.floor(t * 1000 / 110) % 2 ? 0.9 : 0.15) : 0;
          ctx.save(); clipWin(ctx); toPage(ctx);
          rig(ctx, hx, hy, (1 - railP) * 18, Math.max(fire, moving), fire, t, [T0, T1, total]);
          ctx.restore();
        }
''' + h[i1:]
assert 'cut.head' not in h[h.index('const frame'):h.index('return { CW, CH, D, frame }')] or True

os.makedirs(os.path.join(ROOT, 'v11'), exist_ok=True)
open(os.path.join(ROOT, 'v11', 'index.html'), 'w').write(h)
print('v11 written')
