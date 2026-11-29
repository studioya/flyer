#!/usr/bin/env python3
"""v10 = v9 plus: a warning-label intro card (press PLAY), a camera flash on share,
and an MP4 of the cut for Instagram stories (WebCodecs + mp4-muxer; PNG if the browser can't encode).

Reads v9/index.html (built by skin.py), writes v10/index.html.
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = open(os.path.join(ROOT, 'v9', 'index.html')).read()


def rep(old, new, count=1):
    global h
    assert h.count(old) == count, (old[:80], h.count(old))
    h = h.replace(old, new)


rep('job.yardenamir.com/v9/', 'job.yardenamir.com/v10/')

# ---------- the intro card: a machine warning label ----------
rep('''<div id="warn" role="button" tabindex="0" aria-label="Laser cutters are not a game. Tap the sheet to play. Pick a shape, place it on the flyer and press Cut; that piece of the flyer lifts out.">
<div class="w1">LASER CUTTERS<br>ARE NOT A GAME!</div>
<div class="w2">&#9654; tap the sheet to play</div>
<div class="w3">Pick a shape, tap the flyer to place it, drag it where you like. Press Cut, and that piece of the flyer lifts out.</div>
</div>''', '''<div id="warn" role="button" tabindex="0" aria-label="Warning: laser cutters are not a game. This one is. Press play. Pick a shape, tap the flyer to place it, and press Cut; that piece of the flyer lifts out.">
<div class="wh"><svg viewBox="0 0 40 36" width="34" height="31" aria-hidden="true"><path d="M20 2.5 L38 33.5 H2 Z" fill="#F2C200" stroke="#262422" stroke-width="2.4" stroke-linejoin="miter"/><circle cx="20" cy="23" r="2.6" fill="#262422"/><path d="M20 23 L14 15 M20 23 L27 17 M20 23 L20 12.5 M20 23 L29 25" stroke="#262422" stroke-width="1.6"/></svg><span><b>WARNING</b><small>Class 4 laser product</small></span></div>
<div class="w1">LASER CUTTERS<br>ARE NOT A GAME.</div>
<div class="w4">This one is.</div>
<div class="w2"><span class="tri">&#9654;</span> PRESS PLAY</div>
<ol class="w3"><li>Pick a shape.</li><li>Tap the flyer to place it; drag, turn, or resize it.</li><li>Press CUT, and that piece of the flyer lifts out.</li></ol>
</div>''')

WARN_CSS = '''
/* v10: the intro is a warning label off a real machine; the turn is that this one is a game */
#warn{background:#FFFFFF;color:#262422;border:1.5px solid #262422;box-shadow:0 18px 40px rgba(38,36,34,.28);padding:0 0 18px;text-align:left;width:min(330px,calc(100vw - 48px))}
#warn .wh{display:flex;align-items:center;gap:12px;padding:12px 16px 11px;border-bottom:1.5px solid #262422;
  background:repeating-linear-gradient(-45deg,#F2C200 0 10px,#262422 10px 20px) left bottom/100% 7px no-repeat,#F2C200;padding-bottom:18px}
#warn .wh span{display:flex;flex-direction:column;gap:2px}
#warn .wh b{font-weight:700;font-size:20px;letter-spacing:.06em;line-height:1}
#warn .wh small{font-size:10.5px;letter-spacing:.04em;text-transform:uppercase}
#warn .w1{font-weight:700;font-size:25px;line-height:1.12;letter-spacing:.01em;margin:18px 18px 0}
#warn .w4{font-family:'EB Garamond',Garamond,serif;font-style:italic;font-size:25px;line-height:1.1;margin:6px 18px 0;position:relative;display:inline-block}
#warn .w4::after{content:"";position:absolute;left:-2px;right:-4px;bottom:-3px;height:5px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 6' preserveAspectRatio='none'%3E%3Cpath d='M1 3.6 C25 2.2 55 4.6 99 2.6' fill='none' stroke='%23E5322B' stroke-width='1.6' stroke-linecap='round'/%3E%3C/svg%3E") 0 0/100% 100% no-repeat}
#warn .w2{display:flex;align-items:center;justify-content:center;gap:10px;margin:18px 18px 0;min-height:50px;background:#262422;color:#FFFFFF;font-weight:700;font-size:17px;letter-spacing:.12em;animation:none}
#warn .w2 .tri{color:#E5322B;font-size:15px;animation:ledblink 1.4s steps(2,jump-none) infinite}
#warn:hover .w2{background:repeating-linear-gradient(45deg,#262422 0 2.4px,#4a4642 2.4px 4.8px)}
#warn .w3{margin:16px 18px 0;padding:12px 0 0 20px;border-top:0;font-size:12.5px;line-height:1.5;
  background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='400' height='4' preserveAspectRatio='none'%3E%3Cpath d='M0 2.1 C60 1.4 110 2.7 170 2 S290 1.3 330 2.3 S380 2.6 400 1.9' fill='none' stroke='%23262422' stroke-opacity='.5' stroke-width='1.1' stroke-linecap='round'/%3E%3C/svg%3E") left top/100% 4px no-repeat}
#warn .w3 li{margin:0 0 3px}
#warn .w3 li::marker{font-weight:700}
#warn:focus-visible{outline:2px solid #262422;outline-offset:3px}
@media (prefers-reduced-motion: reduce){#warn .w2 .tri{animation:none}}
/* once the panel has landed, the laser sweeps its ruler once */
#panel{position:relative}
#panel:has(> #arm[style*="flex"])::after{content:"";position:absolute;left:0;top:-1px;width:56px;height:2px;pointer-events:none;
  background:linear-gradient(90deg,rgba(229,50,43,0),#E5322B 80%,#FFD2CC);box-shadow:0 0 8px 1px rgba(229,50,43,.55);opacity:0;animation:sweep 1.1s cubic-bezier(.4,0,.3,1) 2.1s 1 both}
@keyframes sweep{0%{opacity:0;transform:translateX(-40px)}12%{opacity:1}88%{opacity:1}100%{opacity:0;transform:translateX(calc(min(456px,100vw - 24px) - 40px))}}
@media (prefers-reduced-motion: reduce){#panel::after{display:none}}
/* camera flash on share */
#flash{position:fixed;inset:0;z-index:30;background:#FFFFFF;opacity:0;pointer-events:none}
'''
rep('</style>\n</head>', WARN_CSS + '</style>\n</head>')
rep('<div id="scrim"></div>', '<div id="scrim"></div>\n<div id="flash" aria-hidden="true"></div>')

# ---------- PLAY on the panel ----------
rep('<button id="arm" class="arm" aria-label="Arm the laser, cut a piece out of this flyer">', '<button id="arm" class="arm" aria-label="Press play: cut a piece out of this flyer">')
rep('<b>READY &middot; PRESS START</b>', '<b>READY &middot; PRESS PLAY</b>')
rep('<span class="klbl">START</span>', '<span class="klbl">PLAY</span>')
rep("if (mode === 'intro') hint = 'tap the warning to begin';", "if (mode === 'intro') hint = 'press play to begin';")

# ---------- share: flash, then the video (or image) ----------
rep("const sm = showAfter ? (g.storyBusy ? 'Preparing your image…' : (g.shareMsg || 'Shares a picture of your piece · the link is copied for a Link sticker')) : '';",
    "const sm = showAfter ? (g.storyBusy ? 'Filming your cut… ' + (g.storyPct || 0) + '%' : (g.shareMsg || (g.storyFile && g.storyFile.type === 'image/png' ? 'Shares a picture of your piece · the link is copied for a Link sticker' : 'Shares a video of your cut · the link is copied for a Link sticker'))) : '';")
rep("$('shareB').disabled = cutting;", "$('shareB').disabled = cutting || g.storyBusy;")

i0 = h.index('  async prepareStory() {')
i1 = h.index('  copyLink() {')
old = h[i0:i1]
# the drawing code between the placement maths and the PNG export becomes a scene with a clock
STORY = r'''  loadMuxer() {
    if (window.Mp4Muxer) return Promise.resolve();
    if (!this.muxP) this.muxP = new Promise((res, rej) => { const sc = document.createElement('script'); sc.src = MUXLIB; sc.onload = res; sc.onerror = rej; document.head.appendChild(sc); });
    return this.muxP;
  }
  async prepareStory() {
    if (this.storyBusy) { this.storyAgain = true; return; }
    const cuts = this.state.strokes.filter((s) => s.cut);
    if (!cuts.length) return;
    this.storyBusy = true; this.storyPct = 0; draw();
    try {
      const scene = await this.storyScene(cuts);
      const cv = document.createElement('canvas'); cv.width = scene.CW; cv.height = scene.CH;
      const ctx = cv.getContext('2d');
      let file = null;
      try { file = await this.encodeVideo(cv, ctx, scene); } catch (e) { file = null; }
      if (!file) {
        scene.frame(ctx, scene.D);
        const blob = await new Promise((r) => cv.toBlob(r, 'image/png'));
        file = new File([blob], 'yarden-amir-laser-cut.png', { type: 'image/png' });
      }
      this.storyFile = file;
      if (this.storyURL) URL.revokeObjectURL(this.storyURL);
      this.storyURL = URL.createObjectURL(file);
      this.shareMsg = '';
    } catch (e) {
      this.shareMsg = 'Could not film the cut; the link will still be copied';
    } finally {
      this.storyBusy = false; draw();
      if (this.storyAgain) { this.storyAgain = false; this.prepareStory(); }
    }
  }
  async encodeVideo(cv, ctx, scene) {
    if (!('VideoEncoder' in window) || !('VideoFrame' in window)) return null;
    const fps = 30, W = scene.CW, H = scene.CH;
    let cfg = null;
    for (const codec of ['avc1.640028', 'avc1.4d0028', 'avc1.42e028']) {
      const c = { codec, width: W, height: H, bitrate: 6e6, framerate: fps, avc: { format: 'avc' } };
      try { if ((await VideoEncoder.isConfigSupported(c)).supported) { cfg = c; break; } } catch (e) {}
    }
    if (!cfg) return null;
    await this.loadMuxer();
    const M = window.Mp4Muxer;
    const muxer = new M.Muxer({ target: new M.ArrayBufferTarget(), video: { codec: 'avc', width: W, height: H, frameRate: fps }, fastStart: 'in-memory' });
    let err = null;
    const enc = new VideoEncoder({ output: (chunk, meta) => muxer.addVideoChunk(chunk, meta), error: (e) => { err = e; } });
    enc.configure(cfg);
    const N = Math.round(scene.D * fps), us = 1e6 / fps;
    for (let i = 0; i < N; i++) {
      scene.frame(ctx, i / fps);
      const vf = new VideoFrame(cv, { timestamp: Math.round(i * us), duration: Math.round(us) });
      enc.encode(vf, { keyFrame: i % (fps * 2) === 0 }); vf.close();
      while (enc.encodeQueueSize > 4 && !err) await new Promise((r) => setTimeout(r, 4));
      if (err) throw err;
      if (i % 6 === 0) { this.storyPct = Math.round(100 * i / N); draw(); await new Promise((r) => setTimeout(r, 0)); }
    }
    await enc.flush(); enc.close();
    if (err) throw err;
    muxer.finalize();
    return new File([muxer.target.buffer], 'yarden-amir-laser-cut.mp4', { type: 'video/mp4' });
  }
  async storyScene(cuts) {
      let cap = null;
      try { cap = await this.capture(); } catch (e) { cap = null; }
      const plateImg = await this.svgImage(this.plateSVG(13));
      try { await Promise.all(['500 70px "EB Garamond"', '500 46px "EB Garamond"', '500 26px "IBM Plex Mono"', '400 30px "IBM Plex Mono"'].map((f) => document.fonts.load(f))); } catch (e) {}
      const CW = 1080, CH = 1920;
      const layer = () => { const c = document.createElement('canvas'); c.width = CW; c.height = CH; return c; };
      const serif = '"EB Garamond", Garamond, serif', mono = '"IBM Plex Mono", monospace';
      const parts = this.parts;
__PLACEMENT__
      const BG = '#FFFFFF', WX = 96, WW = 888, WY = 600, TB = 80, CY0 = WY + TB, WB = 1470;
      const k = WW / this.W;
      const visH = (WB - CY0) / k;
      const y0 = Math.max(0, Math.min(this.H - visH, (by0 + by1) / 2 - visH * 0.5));
      const rr = (x, y, w, h, r) => { const p = new Path2D(); p.moveTo(x + r, y); p.lineTo(x + w - r, y); p.quadraticCurveTo(x + w, y, x + w, y + r); p.lineTo(x + w, y + h); p.lineTo(x, y + h); p.lineTo(x, y + r); p.quadraticCurveTo(x, y, x + r, y); p.closePath(); return p; };
      const win = rr(WX, WY, WW, WB - WY + 60, 30);
      const toPage = (ctx) => { ctx.translate(WX, CY0); ctx.scale(k, k); ctx.translate(0, -y0); };
      const clipWin = (ctx) => { ctx.beginPath(); ctx.rect(WX, CY0, WW, WB - CY0 + 60); ctx.clip(); };
      const strokesPath = new Path2D(cuts.map((s) => 'M' + s.pts.map((p) => p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('L')).join(''));
      const partsD = parts.map((p) => polyD(p.pts)).join('');
      const kerf = (ctx, path) => {
        ctx.lineCap = 'round'; ctx.lineJoin = 'round';
        ctx.strokeStyle = 'rgba(92,52,20,0.36)'; ctx.lineWidth = 5; ctx.stroke(path);
        ctx.strokeStyle = '#262422'; ctx.lineWidth = 1.6; ctx.stroke(path);
      };
      // 1. ground, title, window and the intact flyer
      const base = layer(); {
        const ctx = base.getContext('2d');
        ctx.fillStyle = BG; ctx.fillRect(0, 0, CW, CH);
        ctx.save(); ctx.shadowColor = 'rgba(38,36,34,0.25)'; ctx.shadowBlur = 50; ctx.shadowOffsetY = 18; ctx.fillStyle = BG; ctx.fill(win); ctx.restore();
        ctx.save(); clipWin(ctx); toPage(ctx);
        if (cap) ctx.drawImage(cap.cv, 0, 0, cap.cv.width, cap.cv.height, 0, 0, this.W, this.H);
        ctx.fillStyle = 'rgba(255,255,255,0.1)'; ctx.fillRect(0, y0, this.W, visH + 40);
        ctx.restore();
        ctx.fillStyle = '#5F5A52'; ctx.font = '500 26px ' + mono;
        if ('letterSpacing' in ctx) ctx.letterSpacing = '2px';
        ctx.fillText('I LASER-CUT HIS WEBSITE', 110, 278);
        if ('letterSpacing' in ctx) ctx.letterSpacing = '0px';
        ctx.fillStyle = '#262422'; ctx.font = '500 70px ' + serif;
        ['Yarden Amir is on a job hunt.', 'He wants you to cut up', 'his resume.'].forEach((l, i) => ctx.fillText(l, 110, 370 + i * 76));
      }
      // 2. the laser bed seen through the holes
      const bed = layer(); {
        const ctx = bed.getContext('2d');
        clipWin(ctx); toPage(ctx);
        ctx.fillStyle = '#4B4A49'; ctx.fillRect(0, y0, this.W, visH + 40);
        ctx.strokeStyle = '#615F5C'; ctx.lineWidth = 1.1;
        const R = 7, HW = Math.sqrt(3) * R, x = 0, y = y0, w = this.W, hh = visH + 40;
        ctx.beginPath();
        for (let row = Math.floor(y / (1.5 * R)) - 1; row * 1.5 * R < y + hh + R; row++) for (let col = -1; col * HW < x + w + HW; col++) {
          const hx = col * HW + (Math.abs(row) % 2 ? HW / 2 : 0), hy = row * 1.5 * R;
          for (let q = 0; q < 6; q++) { const a = Math.PI / 6 + q * Math.PI / 3; ctx[q ? 'lineTo' : 'moveTo'](hx + R * Math.cos(a), hy + R * Math.sin(a)); }
          ctx.closePath();
        }
        ctx.stroke();
      }
      // 3. browser chrome over the page
      const chrome = layer(); {
        const ctx = chrome.getContext('2d');
        ctx.save(); ctx.clip(win);
        ctx.fillStyle = '#EFEDEA'; ctx.fillRect(WX, WY, WW, TB);
        ctx.fillStyle = 'rgba(38,36,34,0.18)'; ctx.fillRect(WX, CY0 - 2, WW, 2);
        ctx.fillStyle = '#FFFFFF'; ctx.fill(rr(WX + 26, WY + 17, WW - 52, 46, 23));
        ctx.strokeStyle = '#5F5A52'; ctx.fillStyle = '#5F5A52'; ctx.lineWidth = 2.6;
        ctx.beginPath(); ctx.arc(WX + 62, WY + 36, 6.5, Math.PI, 0); ctx.stroke();
        ctx.fillRect(WX + 53, WY + 36, 18, 13);
        ctx.font = '400 25px ' + mono; ctx.fillStyle = '#262422'; ctx.textBaseline = 'middle';
        ctx.fillText('job.yardenamir.com', WX + 86, WY + 41); ctx.textBaseline = 'alphabetic';
        ctx.restore();
        ctx.strokeStyle = 'rgba(38,36,34,0.55)'; ctx.lineWidth = 2; ctx.stroke(win);
      }
      // 4. the fade below the window, and the name
      const foot = layer(); {
        const ctx = foot.getContext('2d');
        const gr = ctx.createLinearGradient(0, 1240, 0, 1480);
        for (let q = 0; q <= 8; q++) { const t = q / 8, e = t * t * (3 - 2 * t); gr.addColorStop(t, 'rgba(255,255,255,' + e.toFixed(3) + ')'); }
        ctx.fillStyle = gr; ctx.fillRect(0, 1240, CW, 240);
        ctx.fillStyle = BG; ctx.fillRect(0, 1480, CW, CH - 1480);
        ctx.drawImage(plateImg, 110, 1664, 91, 91);
        ctx.fillStyle = '#262422'; ctx.font = '500 44px ' + serif; ctx.fillText('Yarden Amir', 223, 1704);
        ctx.fillStyle = '#5F5A52'; ctx.font = '400 19px ' + mono; ctx.fillText('Designer · Making & Fabrication Instructor · Craft Researcher', 223, 1742);
      }
      // the cut, as the head travels it: every stroke in order, by length
      const runs = cuts.map((s) => { const L = [0]; for (let i = 1; i < s.pts.length; i++) L.push(L[i - 1] + Math.hypot(s.pts[i][0] - s.pts[i - 1][0], s.pts[i][1] - s.pts[i - 1][1])); return { pts: s.pts, L }; });
      const total = runs.reduce((t, r) => t + r.L[r.L.length - 1], 0) || 1;
      const traced = (d) => {
        let p = '', head = null;
        for (const r of runs) {
          const len = r.L[r.L.length - 1];
          if (d <= 0) break;
          if (d >= len) { p += 'M' + r.pts.map((q) => q[0].toFixed(1) + ' ' + q[1].toFixed(1)).join('L'); head = r.pts[r.pts.length - 1]; d -= len; continue; }
          let i = 1; while (i < r.L.length && r.L[i] < d) i++;
          const a = r.pts[i - 1], b = r.pts[i], f = (d - r.L[i - 1]) / Math.max(1e-6, r.L[i] - r.L[i - 1]);
          head = [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f];
          p += 'M' + r.pts.slice(0, i).map((q) => q[0].toFixed(1) + ' ' + q[1].toFixed(1)).join('L') + 'L' + head[0].toFixed(1) + ' ' + head[1].toFixed(1);
          d = 0;
        }
        return { path: new Path2D(p || 'M0 0'), head };
      };
      const ease = (t) => t * t * (3 - 2 * t);
      const back = (t) => { const c = 1.6; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
      const clamp = (t) => Math.max(0, Math.min(1, t));
      // clock (seconds): still, the laser runs, the head parks, the pieces lift, the call to action
      const T0 = 0.6, TC = Math.min(4.6, Math.max(2.4, total / 260)), T1 = T0 + TC, TL = T1 + 0.45, TL1 = TL + 0.9, TA = TL1 + 0.2, D = TA + 2.8;
      const frame = (ctx, t) => {
        ctx.setTransform(1, 0, 0, 1, 0, 0);
        ctx.drawImage(base, 0, 0);
        const lift = clamp((t - TL) / (TL1 - TL));
        if (lift > 0) {
          ctx.save(); clipWin(ctx); toPage(ctx); ctx.clip(new Path2D(partsD), 'evenodd');
          ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(bed, 0, 0); ctx.restore();
        }
        const cut = traced(total * clamp((t - T0) / TC));
        ctx.save(); clipWin(ctx); toPage(ctx);
        if (lift > 0) ctx.clip(new Path2D('M-50 ' + (y0 - 50) + 'h' + (this.W + 100) + 'v' + (visH + 150) + 'h' + (-(this.W + 100)) + 'Z' + partsD), 'evenodd');
        kerf(ctx, lift > 0 ? strokesPath : cut.path);
        ctx.restore();
        // the gantry and head, drawn as a line drawing; it rides in, cuts, and parks off to the right
        const g = t < T0 ? ease(clamp(t / T0)) : t < T1 ? 1 : 1 - ease(clamp((t - T1) / 0.4));
        if (g > 0 && cut.head !== undefined) {
          const h0 = cut.head || (runs[0] && runs[0].pts[0]) || [this.W / 2, y0 + visH / 2];
          ctx.save(); clipWin(ctx);
          const hx = WX + h0[0] * k + (t >= T1 ? (1 - g) * WW : 0), hy = CY0 + (h0[1] - y0) * k;
          ctx.globalAlpha = Math.min(1, g * 1.5);
          ctx.strokeStyle = 'rgba(38,36,34,0.55)'; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.moveTo(WX, hy - 9); ctx.lineTo(WX + WW, hy - 9); ctx.moveTo(WX, hy + 9); ctx.lineTo(WX + WW, hy + 9); ctx.stroke();
          ctx.fillStyle = 'rgba(255,255,255,0.88)'; ctx.fillRect(hx - 17, hy - 17, 34, 34);
          ctx.strokeStyle = '#262422'; ctx.lineWidth = 2; ctx.strokeRect(hx - 17, hy - 17, 34, 34);
          const burning = t > T0 && t < T1;
          if (burning) {
            const gl = ctx.createRadialGradient(hx, hy, 0, hx, hy, 22);
            gl.addColorStop(0, 'rgba(255,120,90,0.9)'); gl.addColorStop(0.35, 'rgba(229,50,43,0.45)'); gl.addColorStop(1, 'rgba(229,50,43,0)');
            ctx.fillStyle = gl; ctx.beginPath(); ctx.arc(hx, hy, 22, 0, Math.PI * 2); ctx.fill();
          }
          ctx.fillStyle = burning ? '#FFF1EC' : '#E5322B'; ctx.beginPath(); ctx.arc(hx, hy, burning ? 3.4 : 4.5, 0, Math.PI * 2); ctx.fill();
          if (burning) { ctx.strokeStyle = '#E5322B'; ctx.lineWidth = 2; ctx.stroke(); }
          ctx.restore();
        }
        ctx.drawImage(chrome, 0, 0);
        if (lift > 0) {
          const e = back(lift), s = ease(lift);
          ctx.save(); toPage(ctx);
          parts.forEach((part, pi) => {
            const L = place[pi];
            const n = part.pts.length - 1;
            const cy = part.pts.slice(0, n).reduce((a, p) => a + p[1], 0) / n;
            if (cy + 80 < y0 || cy - 80 > y0 + visH) return;
            const path = new Path2D(polyD(part.pts));
            ctx.save();
            ctx.translate(L.ox + L.dx * e, L.oy + L.dy * e); ctx.rotate(L.rot * e * Math.PI / 180); ctx.translate(-L.ox, -L.oy);
            ctx.save();
            ctx.shadowColor = 'rgba(38,36,34,' + (0.42 * s).toFixed(3) + ')'; ctx.shadowBlur = 22 * s; ctx.shadowOffsetY = 12 * s;
            ctx.fillStyle = cap ? '#F1E9DC' : '#C79A5B'; ctx.fill(path);
            ctx.restore();
            ctx.save(); ctx.clip(path);
            if (cap) {
              const xs = part.pts.map((p) => p[0]), ys = part.pts.map((p) => p[1]);
              const px = Math.min(...xs) - 2, py = Math.min(...ys) - 2, pw = Math.max(...xs) - px + 4, ph = Math.max(...ys) - py + 4;
              ctx.drawImage(cap.cv, px * cap.sc, py * cap.sc, pw * cap.sc, ph * cap.sc, px, py, pw, ph);
            }
            kerf(ctx, strokesPath);
            ctx.restore();
            ctx.strokeStyle = 'rgba(92,52,20,0.5)'; ctx.lineWidth = 3.5; ctx.stroke(path);
            ctx.strokeStyle = '#262422'; ctx.lineWidth = 1.4; ctx.stroke(path);
            ctx.restore();
          });
          ctx.restore();
        }
        ctx.drawImage(foot, 0, 0);
        // "Your turn" runs out like tape, then the words land
        const a = ease(clamp((t - TA) / 0.45));
        if (a > 0) {
          ctx.fillStyle = '#262422'; ctx.fillRect(110, 1500, 860 * a, 124);
          const b = clamp((t - TA - 0.3) / 0.3);
          if (b > 0) {
            ctx.save(); ctx.globalAlpha = b;
            ctx.fillStyle = '#FFFFFF'; ctx.font = '500 66px ' + serif; ctx.fillText('Your turn →', 146, 1583);
            ctx.font = '500 26px ' + mono; ctx.textAlign = 'right'; ctx.fillText('job.yardenamir.com', 934, 1577); ctx.textAlign = 'left';
            ctx.restore();
          }
        }
      };
      return { CW, CH, D, frame };
  }
'''
# lift the placement maths (unchanged) out of the old method
pm0 = old.index('      // everything that was cut or lifted, in page coordinates')
pm1 = old.index('      // The flyer is shown as what it is')
STORY = STORY.replace('__PLACEMENT__', old[pm0:pm1].rstrip('\n'))
h = h[:i0] + STORY + h[i1:]
rep("const LIB = 'https://cdn.jsdelivr.net/npm/modern-screenshot@4.6.8/dist/index.js';",
    "const LIB = 'https://cdn.jsdelivr.net/npm/modern-screenshot@4.6.8/dist/index.js';\nconst MUXLIB = 'https://cdn.jsdelivr.net/npm/mp4-muxer@5.1.3/build/mp4-muxer.min.js';")

rep('''  onShare() {
    this.copyLink();''', '''  flash() {
    const f = $('flash'), calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    f.animate([{ opacity: 0 }, { opacity: calm ? 0.5 : 1, offset: 0.06 }, { opacity: calm ? 0.5 : 0.9, offset: 0.2 }, { opacity: 0 }], { duration: calm ? 300 : 700, easing: 'ease-out' });
  }
  onShare() {
    this.flash();
    this.copyLink();''')
rep("this.shareMsg = 'Image saved and link copied · post it to your story with a Link sticker';",
    "this.shareMsg = (f.type === 'video/mp4' ? 'Video' : 'Image') + ' saved and link copied · post it to your story with a Link sticker';")

os.makedirs(os.path.join(ROOT, 'v10'), exist_ok=True)
open(os.path.join(ROOT, 'v10', 'index.html'), 'w').write(h)
print('v10 written')
