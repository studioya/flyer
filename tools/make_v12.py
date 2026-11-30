#!/usr/bin/env python3
"""v12 = v11 plus: one shape at a time (no merging; a tray tap swaps the shape in place), "Give it a go" on the video,
"... PRESS TO PLAY" on the warning, the video starts filming the moment Cut is pressed,
Share is live as soon as the cut animation ends (a progress bar shows only if it's tapped
while the video is still being made), and the panel's first jitter comes a few seconds after it lands.

Reads v11/index.html (built by make_v11.py), writes v12/index.html.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = open(os.path.join(ROOT, 'v11', 'index.html')).read()


def rep(old, new, count=1):
    global h
    assert h.count(old) == count, (old[:90], h.count(old))
    h = h.replace(old, new)


rep('job.yardenamir.com/v11/', 'job.yardenamir.com/v12/')

# ---------- jitter: first one a few seconds after the panel lands ----------
rep('@keyframes jitter{0%,9%,100%{transform:none}1.2%{transform:translate(-2px,0) rotate(-.5deg)}2.4%{transform:translate(2px,-1px) rotate(.45deg)}3.6%{transform:translate(-1.6px,0) rotate(-.3deg)}4.8%{transform:translate(1.2px,0) rotate(.2deg)}6%{transform:translate(-.6px,0)}7.2%{transform:translate(.3px,0)}}',
    '@keyframes jitter{0%,90%,100%{transform:none}91.2%{transform:translate(-2px,0) rotate(-.5deg)}92.4%{transform:translate(2px,-1px) rotate(.45deg)}93.6%{transform:translate(-1.6px,0) rotate(-.3deg)}94.8%{transform:translate(1.2px,0) rotate(.2deg)}96%{transform:translate(-.6px,0)}97.2%{transform:translate(.3px,0)}}')

# ---------- warning: three dots, no blinking ----------
rep('<div class="w2"><span class="tri">&#9654;</span> PRESS PLAY</div>', '<div class="w2"><span class="dots">...</span>&nbsp;PRESS TO PLAY</div>')
rep('aria-label="Warning: laser cutters are not a game. Press play.', 'aria-label="Warning: laser cutters are not a game. Press to play.')
rep('#warn .w2 .tri{color:#E5322B;font-size:15px;animation:ledblink 1.4s steps(2,jump-none) infinite}', '#warn .w2 .dots{letter-spacing:.08em}')

# ---------- one shape at a time ----------
rep("  onUp() { if (this.state.cur) return this.freeUp(); const d = this.drag; this.drag = null; if (d) { this.mergeOverlaps(d.gid); draw(); } }",
    "  onUp() { if (this.state.cur) return this.freeUp(); const d = this.drag; this.drag = null; if (d) draw(); }")
rep('''    const gid = ++this.gseq;
    this.groups[gid] = {''', '''    // one shape at a time: placing a new one takes the old one off the sheet
    this.state.strokes = this.state.strokes.filter((s) => s.cut);
    Object.keys(this.groups).forEach((k) => { if (!this.groupBox(Number(k))) delete this.groups[k]; });
    const gid = ++this.gseq;
    this.groups[gid] = {''')
rep('''  g.sel = b.dataset.shape;
  g.active = null;  // the next tap on the flyer places this shape
  draw();''', '''  g.sel = b.dataset.shape;
  // a shape already on the sheet is swapped for this one, where it stands; otherwise the next tap places it
  const gid = g.active && g.groups && g.groups[g.active] && g.groupBox(g.active) ? g.active : null;
  if (gid && g.mode === 'draw') {
    const gr = g.groups[gid];
    gr.type = g.sel; gr.s = ({ tracery: 56, mark: 50, medallion: 60, egg: 46, honeycomb: 58, dovetail: 62 })[g.sel] || 52; gr.rot = 0; delete gr.base;
    g.setGroup(gid);
  } else g.active = null;
  draw();''')
rep("'drag · top knob turns · corner sizes · overlaps merge'", "'drag · top knob turns · corner sizes'")

# ---------- film from the moment Cut is pressed ----------
rep('''    this.job = job;
    this.runJob(job.map((si) => strokes[si].pts), false);''', '''    this.job = job;
    this.runJob(job.map((si) => strokes[si].pts), false);
    // what the cut will free, worked out now so the video can be made while the laser runs
    const cutSet = strokes.map((s, si) => (s.cut || job.indexOf(si) >= 0) ? si : -1).filter((si) => si >= 0);
    const parts = this.parts.slice();
    this.computeFaces(cutSet.map((si) => strokes[si].pts)).sort((a, b) => b.area - a.area).forEach((f) => {
      const n = f.pts.length - 1;
      const c = [f.pts.slice(0, n).reduce((t, p) => t + p[0], 0) / n, f.pts.slice(0, n).reduce((t, p) => t + p[1], 0) / n];
      if (parts.some((p) => f.area <= p.area * 1.03 && this.inPoly(c, p.pts))) return;
      parts.push({ pts: f.pts, area: f.area });
    });
    this.shareMsg = '';
    this.prepareStory({ cuts: cutSet.map((si) => strokes[si]), parts, start: this.parts.length });''')
# finishJob no longer resets or restarts the film
rep('''    applyHoles();
    this.mode = 'opening'; draw();
    this.storyFile = null; this.shareMsg = '';''', '''    applyHoles();
    this.mode = 'opening'; draw();''')
rep('''      fresh.forEach((p, i) => this.liftPiece(p, i, els[i]));
      this.prepareStory();
      draw();''', '''      fresh.forEach((p, i) => this.liftPiece(p, i, els[i]));
      draw();''')
rep('''    this.storyFile = null; this.shareMsg = '';
    piecesEl.innerHTML = '';''', '''    this.storyGen = (this.storyGen || 0) + 1; this.storyBusy = false; this.shareWanted = false;
    this.storyFile = null; this.shareMsg = '';
    piecesEl.innerHTML = '';''')

# prepareStory: one film per cut; a newer cut (or a reload) abandons the old one
rep('''  async prepareStory() {
    if (this.storyBusy) { this.storyAgain = true; return; }
    const cuts = this.state.strokes.filter((s) => s.cut);
    if (!cuts.length) return;
    this.storyBusy = true; this.storyPct = 0; draw();
    try {
      const scene = await this.storyScene(cuts);''', '''  async prepareStory(opt) {
    const cuts = opt.cuts;
    if (!cuts.length) return;
    const gen = this.storyGen = (this.storyGen || 0) + 1;
    this.storyBusy = true; this.storyPct = 0; this.storyFile = null; draw();
    try {
      const scene = await this.storyScene(cuts, opt);
      if (gen !== this.storyGen) return;''')
rep('''      try { file = await this.encodeVideo(cv, ctx, scene); } catch (e) { file = null; }''',
    '''      try { file = await this.encodeVideo(cv, ctx, scene, gen); } catch (e) { if (gen !== this.storyGen) return; file = null; }
      if (gen !== this.storyGen) return;''')
rep('''      this.storyFile = file;
      if (this.storyURL) URL.revokeObjectURL(this.storyURL);
      this.storyURL = URL.createObjectURL(file);
      this.shareMsg = '';
    } catch (e) {
      this.shareMsg = 'Could not film the cut; the link will still be copied';
    } finally {
      this.storyBusy = false; draw();
      if (this.storyAgain) { this.storyAgain = false; this.prepareStory(); }
    }''', '''      this.storyFile = file;
      if (this.storyURL) URL.revokeObjectURL(this.storyURL);
      this.storyURL = URL.createObjectURL(file);
    } catch (e) {
      if (gen === this.storyGen) this.shareMsg = 'Could not film the cut; the link will still be copied';
    } finally {
      if (gen === this.storyGen) {
        this.storyBusy = false;
        // they pressed Share while it was filming: share now (or ask for one more tap if the browser wants it)
        if (this.shareWanted) { this.shareWanted = false; this.onShare(true); }
        draw();
      }
    }''')
rep('  async encodeVideo(cv, ctx, scene) {', '  async encodeVideo(cv, ctx, scene, gen) {')
rep('''      if (err) throw err;
      if (i % 6 === 0) { this.storyPct = Math.round(100 * i / N); draw(); await new Promise((r) => setTimeout(r, 0)); }''',
    '''      if (err) throw err;
      if (gen !== this.storyGen) throw new Error('stale');
      // while the laser animation runs, give it the main thread after every frame
      const busy = this.mode === 'cutting' || this.mode === 'opening' || this.mode === 'tracing';
      if (busy || i % 6 === 0) { const p = Math.round(100 * i / N); if (p !== this.storyPct) { this.storyPct = p; if (this.shareWanted) draw(); } await new Promise((r) => setTimeout(r, 0)); }''')
rep('''    await enc.flush(); enc.close();''', '''    await enc.flush(); enc.close();
    if (gen !== this.storyGen) throw new Error('stale');''')

# storyScene takes the parts worked out at Cut
rep('  async storyScene(cuts) {', '  async storyScene(cuts, opt) {')
rep('      const parts = this.parts;\n      // everything that was cut', '      const parts = opt.parts;\n      // everything that was cut')
rep("const freshIdx = parts.map((p, i) => i).filter((i) => i >= (this.lastJob ? this.lastJob.start : 0));",
    "const freshIdx = parts.map((p, i) => i).filter((i) => i >= opt.start);")
rep("        if (c.idx.length === 2 && parts[c.idx[0]].lift && parts[c.idx[1]].lift) { c.idx.forEach((i) => { place[i] = Object.assign({}, parts[i].lift); }); return; }",
    '''        if (c.idx.length === 2) {
          // two pieces that share a cut part ways, as on the page
          const cen = c.idx.map((i) => { const q = parts[i].pts, n = q.length - 1; return [q.slice(0, n).reduce((t, p) => t + p[0], 0) / n, q.slice(0, n).reduce((t, p) => t + p[1], 0) / n]; });
          let ux = cen[1][0] - cen[0][0], uy = cen[1][1] - cen[0][1]; const m = Math.hypot(ux, uy) || 1; ux /= m; uy /= m;
          const side = c.cx < this.W / 2 ? 1 : -1;
          c.idx.forEach((i, j) => { const sg = j ? 1 : -1; place[i] = { dx: sg * ux * 20 + side * 4, dy: sg * uy * 20 - 6, rot: sg * 4, ox: cen[j][0], oy: cen[j][1] }; });
          return;
        }''')

# ---------- share: live after the animation; progress only once tapped ----------
rep("$('shareB').disabled = cutting || g.storyBusy;", '''$('shareB').disabled = cutting;
    const filming = !!(g.shareWanted && g.storyBusy);
    $('shareB').classList.toggle('filming', filming);
    $('shareB').style.setProperty('--p', (g.storyPct || 0) + '%');
    $('shareB').textContent = filming ? 'FILMING… ' + (g.storyPct || 0) + '%' : 'SHARE YOUR CUT \\u2197';''')
rep("const sm = showAfter ? (g.storyBusy ? 'Filming your cut… ' + (g.storyPct || 0) + '%' : (g.shareMsg ||",
    "const sm = showAfter ? (filming ? 'Making your video · it shares the moment it’s done' : (g.shareMsg ||")
rep("(g.storyFile && g.storyFile.type === 'image/png' ?", "(g.storyFile && g.storyFile.type === 'image/png' ?")
rep('''  onShare() {
    this.flash();
    this.copyLink();''', '''  onShare(auto) {
    if (this.storyBusy) { this.shareWanted = true; this.copyLink(); draw(); return; }
    this.flash();
    this.copyLink();''')
rep("navigator.share({ files: [f], text }).then(() => { this.shareMsg = 'Shared · the link is copied: add it with a Link sticker'; draw(); }).catch(() => {});",
    "navigator.share({ files: [f], text }).then(() => { this.shareMsg = 'Shared · the link is copied: add it with a Link sticker'; draw(); }).catch((e) => { if (auto && e && e.name === 'NotAllowedError') { this.shareMsg = 'Your video is ready · tap Share'; draw(); } });")
rep('#flash{position:fixed;inset:0;z-index:30;background:#FFFFFF;opacity:0;pointer-events:none}',
    '''#flash{position:fixed;inset:0;z-index:30;background:#FFFFFF;opacity:0;pointer-events:none}
/* Share, tapped while the video is still being made: the button fills as it films */
#shareB.filming{background:linear-gradient(90deg,#F1E9DC var(--p,0%),rgba(241,233,220,.62) var(--p,0%));color:#262422;border-color:#F1E9DC}''')

# ---------- the video's call to action ----------
rep("ctx.fillText('Your turn \u2192', 146, 1583)", "ctx.fillText('Give it a go \u2192', 146, 1583)")
rep('// "Your turn" runs out like tape', '// "Give it a go" runs out like tape')


# ---------- video: kept at 1080×1920 (720p measured slower: scaling each frame costs more than it saves); shorter end hold ----------
rep("const c = { codec, width: W, height: H, bitrate: 6e6, framerate: fps, avc: { format: 'avc' } };",
    "const c = { codec, width: W, height: H, bitrate: 6e6, framerate: fps, avc: { format: 'avc' } };")
rep("        ctx.setTransform(1, 0, 0, 1, 0, 0);\n        ctx.drawImage(base, 0, 0);", "        ctx.setTransform(OS, 0, 0, OS, 0, 0);\n        ctx.drawImage(base, 0, 0);")
rep("ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(bed, 0, 0); ctx.restore();", "ctx.setTransform(OS, 0, 0, OS, 0, 0); ctx.drawImage(bed, 0, 0); ctx.restore();")
rep("      return { CW, CH, D, frame };", "      const OS = 1;\n      return { CW, CH, D, frame };")
rep("TA = TL1 + 0.2, D = TA + 2.8;", "TA = TL1 + 0.2, D = TA + 2.4;")

# ---------- one flash per share, however many taps it takes ----------
rep('''  onShare(auto) {
    if (this.storyBusy) { this.shareWanted = true; this.copyLink(); draw(); return; }
    this.flash();
    this.copyLink();''', '''  onShare(auto) {
    // the flash is the camera going off: once, when they first press Share, not again when it actually shares
    if (this.storyBusy) { if (!this.flashed) this.flash(); this.flashed = true; this.shareWanted = true; this.copyLink(); draw(); return; }
    const skip = this.flashed;
    if (!auto) this.flashed = false;
    if (!skip) this.flash();
    this.copyLink();''')

os.makedirs(os.path.join(ROOT, 'v12'), exist_ok=True)
open(os.path.join(ROOT, 'v12', 'index.html'), 'w').write(h)
print('v12 written')
