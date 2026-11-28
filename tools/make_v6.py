#!/usr/bin/env python3
"""Derive build_v6.py (shape picker instead of free drawing) from build_v5.py."""
D = '/tmp/claude-0/-home-user/de665114-9855-5d3e-a296-c68bfd085cac/scratchpad/v5/'
s = open(D + 'build_v5.py').read()

def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:100])
    s = s.replace(old, new)

rep("OUT = '/home/user/flyer/v5/index.html'", "OUT = '/home/user/flyer/v6/index.html'")
rep('<meta property="og:url" content="https://job.yardenamir.com/v5/">', '<meta property="og:url" content="https://job.yardenamir.com/v6/">')

# ---- brief
rep('aria-label="Laser cutters are not a game. Tap the sheet to play. Draw on the flyer, close a shape and press Cut; that piece of the flyer lifts out."',
    'aria-label="Laser cutters are not a game. Tap the sheet to play. Pick a shape, place it on the flyer and press Cut; that piece of the flyer lifts out."')
rep('<div class="w3">Draw on the flyer with your finger. Close a shape, press Cut, and that piece of the flyer lifts out.</div>',
    '<div class="w3">Pick a shape, tap the flyer to place it, drag it where you like. Press Cut, and that piece of the flyer lifts out.</div>')

# ---- tray of shapes in the dock
import json as _j
TRAY_ICONS = _j.load(open(D + '../motif/icons.json'))
TRAY_NAMES = {'rosette': 'Mashrabiya rosette', 'carvedStar': 'Carved Gothic star', 'tracery': 'Lancet tracery', 'quatrefoil': 'Quatrefoil', 'trefoil': 'Trefoil', 'ogee': 'Ogee arch', 'egg': 'Egg', 'mark': 'Test-plate mark'}
TRAY_ICONS = {k: TRAY_ICONS[k] for k in TRAY_NAMES}
tray = '<div id="tray" role="radiogroup" aria-label="Shapes">' + ''.join(
    f'<button class="shp" data-shape="{k}" role="radio" aria-label="{TRAY_NAMES[k]}" title="{TRAY_NAMES[k]}"><svg viewBox="0 0 24 24" width="24" height="24">{v}</svg></button>'
    for k, v in TRAY_ICONS.items()) + '</div>\n'
rep('<div id="armedRow" class="row row3">', tray + '<div id="armedRow" class="row row3">')
rep(".row{{display:grid;gap:8px}}",
    ".row{{display:grid;gap:8px}}\n"
    "#tray{{display:none;grid-template-columns:repeat(8,1fr);grid-auto-rows:38px;gap:6px}}\n"
    ".shp{{height:38px;border:1px solid rgba(241,233,220,.35);background:transparent;color:#F1E9DC;display:grid;place-items:center;cursor:pointer;padding:0;border-radius:0;-webkit-tap-highlight-color:transparent}}\n"
    ".shp svg{{fill:none;stroke:currentColor;stroke-width:1.3;stroke-linejoin:round;stroke-linecap:round}}\n"
    ".shp[aria-checked=\"true\"]{{background:#C79A5B;border-color:#C79A5B;color:#262422}}")

# ---- input: place, move and resize shapes instead of free drawing
i = s.index('  onDown(e) {', s.index('JS = r"""')); j = s.index('  onClear() {', i)
FREE = s[i:j].replace('  onDown(e) {', '  freeDown(e) {').replace('  onMove(e) {', '  freeMove(e) {').replace('  onUp() {', '  freeUp() {')
s = s[:i] + FREE + r'''  // ---------- shapes ----------
  unitShape(type) {
    // a traced shape, centred on its bounding box, longer side 2 units
    this.units = this.units || {};
    if (!this.units[type]) {
      const paths = window.CUT_SHAPES[type]();
      const all = [].concat(...paths.map((q) => q.pts));
      const x0 = Math.min(...all.map((p) => p[0])), x1 = Math.max(...all.map((p) => p[0])), y0 = Math.min(...all.map((p) => p[1])), y1 = Math.max(...all.map((p) => p[1]));
      const k = 2 / Math.max(x1 - x0, y1 - y0), mx = (x0 + x1) / 2, my = (y0 + y1) / 2;
      this.units[type] = paths.map((q) => ({ pts: q.pts.map((p) => [(p[0] - mx) * k, (p[1] - my) * k]), closed: q.closed }));
    }
    return this.units[type];
  }
  groupPaths(gr) {
    const base = gr.base || this.unitShape(gr.type), c = Math.cos(gr.rot || 0), sn = Math.sin(gr.rot || 0), k = gr.s;
    return base.map((q) => {
      const pts = q.pts.map((p) => this.clampP([gr.cx + (p[0] * c - p[1] * sn) * k, gr.cy + (p[0] * sn + p[1] * c) * k]));
      if (q.closed) pts.push(pts[0]);
      return { pts, closed: q.closed };
    });
  }
  setGroup(gid) {
    const gr = this.groups[gid];
    const keep = this.state.strokes.filter((s) => s.gid !== gid || s.cut);
    const fresh = this.groupPaths(gr).map((q) => ({ pts: q.pts, closed: q.closed, nodes: [], cut: false, gid }));
    this.state.strokes = keep.concat(fresh);
  }
  // shapes that overlap are welded into one outline, one shape from then on
  mergeOverlaps(gid) {
    const PC = window.polygonClipping;
    if (!PC || !this.groups[gid]) return;
    const rings = (g) => this.groupPaths(this.groups[g]).filter((q) => q.closed).map((q) => [q.pts]);
    let merged = true;
    while (merged) {
      merged = false;
      for (const k of Object.keys(this.groups).map(Number)) {
        if (k === gid || !this.groupBox(k)) continue;
        const A = rings(gid), B = rings(k);
        let hit = [];
        try { hit = PC.intersection(A, B); } catch (e) { hit = []; }
        if (!hit.length) continue;
        let U; try { U = PC.union(A, B); } catch (e) { continue; }
        const outl = []; U.forEach((poly) => poly.forEach((ring) => outl.push(ring.slice(0, -1))));
        const all = [].concat(...outl), cx = (Math.min(...all.map((p) => p[0])) + Math.max(...all.map((p) => p[0]))) / 2, cy = (Math.min(...all.map((p) => p[1])) + Math.max(...all.map((p) => p[1]))) / 2;
        this.groups[gid] = { type: 'merged', base: outl.map((r) => ({ pts: r.map((p) => [p[0] - cx, p[1] - cy]), closed: true })), cx, cy, s: 1, rot: 0 };
        this.state.strokes = this.state.strokes.filter((st) => st.gid !== k || st.cut);
        delete this.groups[k];
        this.setGroup(gid);
        merged = true;
        break;
      }
    }
  }
  rotHandle(b) { return [(b[0] + b[2]) / 2, b[1] - 26]; }
  groupBox(gid) {
    const pts = [].concat(...this.state.strokes.filter((s) => s.gid === gid && !s.cut).map((s) => s.pts));
    if (!pts.length) return null;
    return [Math.min(...pts.map((p) => p[0])), Math.min(...pts.map((p) => p[1])), Math.max(...pts.map((p) => p[0])), Math.max(...pts.map((p) => p[1]))];
  }
  onDown(e) {
    if (this.mode !== 'draw') return;
    if (this.sel === 'free') { this.active = null; return this.freeDown(e); }
    e.preventDefault();
    try { ov.setPointerCapture(e.pointerId); } catch (err) {}
    this.groups = this.groups || {}; this.gseq = this.gseq || 0;
    const p = this.pt(e);
    const live = Object.keys(this.groups).map(Number).filter((gid) => this.groupBox(gid)).reverse();
    if (this.active && this.groupBox(this.active)) live.unshift(this.active);
    for (const gid of live) {
      const b = this.groupBox(gid), gr = this.groups[gid];
      const rh = this.rotHandle(b);
      if (gid === this.active && Math.hypot(p[0] - rh[0], p[1] - rh[1]) < 20) { this.drag = { gid, kind: 'rot', a0: Math.atan2(p[1] - gr.cy, p[0] - gr.cx), r0: gr.rot || 0 }; return; }
      if (gid === this.active && Math.hypot(p[0] - b[2], p[1] - b[3]) < 26) { this.drag = { gid, kind: 'size', d0: Math.hypot(p[0] - gr.cx, p[1] - gr.cy), s0: gr.s }; return; }
      if (p[0] > b[0] - 8 && p[0] < b[2] + 8 && p[1] > b[1] - 8 && p[1] < b[3] + 8) { this.active = gid; this.drag = { gid, kind: 'move', ox: p[0] - gr.cx, oy: p[1] - gr.cy }; draw(); return; }
    }
    const gid = ++this.gseq;
    this.groups[gid] = { type: this.sel || 'rosette', cx: p[0], cy: p[1], s: ({ tracery: 56, mark: 50, medallion: 60, egg: 46, honeycomb: 58, dovetail: 62 })[this.sel || 'rosette'] || 52, rot: 0 };
    this.active = gid; this.setGroup(gid);
    this.drag = { gid, kind: 'move', ox: 0, oy: 0 };
    draw();
  }
  onMove(e) {
    if (this.state.cur) return this.freeMove(e);
    const d = this.drag;
    if (!d) return;
    const p = this.pt(e), gr = this.groups[d.gid];
    if (d.kind === 'move') { gr.cx = p[0] - d.ox; gr.cy = p[1] - d.oy; }
    else if (d.kind === 'rot') gr.rot = d.r0 + Math.atan2(p[1] - gr.cy, p[0] - gr.cx) - d.a0;
    else { const f = Math.hypot(p[0] - gr.cx, p[1] - gr.cy) / Math.max(10, d.d0); const lim = gr.type === 'merged' ? [0.3, 3] : [18, 150]; gr.s = gr.type === 'merged' ? Math.max(lim[0], Math.min(lim[1], d.s0 * f)) : Math.max(lim[0], Math.min(lim[1], d.s0 * f)); }
    this.setGroup(d.gid); draw();
  }
  onUp() { if (this.state.cur) return this.freeUp(); const d = this.drag; this.drag = null; if (d) { this.mergeOverlaps(d.gid); draw(); } }
''' + s[j:]
rep("    this.setState({ cur: null, strokes: this.state.strokes.filter((s) => s.cut) });",
    "    this.active = null;\n    this.setState({ cur: null, strokes: this.state.strokes.filter((s) => s.cut) });")

# ---- draw(): resize handle on the active shape, tray visibility, hints
rep("    uncut.forEach((s) => s.nodes.forEach((n) => { o += '<rect x=\"' + (n[0] - 3).toFixed(1) + '\" y=\"' + (n[1] - 3).toFixed(1) + '\" width=\"6\" height=\"6\" fill=\"#C79A5B\" stroke=\"#262422\" stroke-width=\"1\"/>'; }));",
    "    const ab = g.active && mode === 'draw' ? g.groupBox(g.active) : null;\n"
    "    if (ab) o += '<rect x=\"' + (ab[0] - 6).toFixed(1) + '\" y=\"' + (ab[1] - 6).toFixed(1) + '\" width=\"' + (ab[2] - ab[0] + 12).toFixed(1) + '\" height=\"' + (ab[3] - ab[1] + 12).toFixed(1) + '\" fill=\"none\" stroke=\"#262422\" stroke-width=\".8\" stroke-dasharray=\"2 4\" opacity=\".5\"/>'\n"
    "      + '<g transform=\"translate(' + ab[2].toFixed(1) + ',' + ab[3].toFixed(1) + ')\"><circle r=\"11\" fill=\"#C79A5B\" stroke=\"#262422\" stroke-width=\"1.2\"/><path d=\"M-4 -4 L4 4 M4 -1 V4 H-1 M-4 1 V-4 H1\" fill=\"none\" stroke=\"#262422\" stroke-width=\"1.4\"/></g>'\n"
    "      + (() => { const h = g.rotHandle(ab); return '<line x1=\"' + h[0].toFixed(1) + '\" y1=\"' + (ab[1] - 6).toFixed(1) + '\" x2=\"' + h[0].toFixed(1) + '\" y2=\"' + (h[1] + 11).toFixed(1) + '\" stroke=\"#262422\" stroke-width=\".8\" opacity=\".6\"/><g transform=\"translate(' + h[0].toFixed(1) + ',' + h[1].toFixed(1) + ')\"><circle r=\"11\" fill=\"#C79A5B\" stroke=\"#262422\" stroke-width=\"1.2\"/><path d=\"M4.6 -2.2 A5 5 0 1 0 4.4 2.8 M4.6 -2.2 L4.8 -6 M4.6 -2.2 L1 -2.6\" fill=\"none\" stroke=\"#262422\" stroke-width=\"1.4\" stroke-linecap=\"round\"/></g>'; })();")
rep("      if (n) hint = n + (n === 1 ? ' path' : ' paths') + ' ready · add more, or press Cut';",
    "      if (n) hint = (g.sel || 'rosette') === 'free' ? 'draw more, or press Cut' : 'drag · top knob turns · corner sizes · overlaps merge';")
rep("      else hint = 'draw on the flyer · close a shape · press Cut';",
    "      else hint = (g.sel || 'rosette') === 'free' ? 'draw on the flyer · close a shape · press Cut' : 'pick a shape · tap the flyer to place it';")
rep("    $('armedRow').style.display = (mode === 'draw' || cutting || mode === 'parking') ? 'grid' : 'none';",
    "    $('armedRow').style.display = (mode === 'draw' || cutting || mode === 'parking') ? 'grid' : 'none';\n"
    "    $('tray').style.display = mode === 'draw' ? 'grid' : 'none';\n"
    "    document.querySelectorAll('.shp').forEach((b) => b.setAttribute('aria-checked', String(b.dataset.shape === (g.sel || 'rosette'))));")
rep("$('cutB').addEventListener('click', () => g.onCut());",
    "$('cutB').addEventListener('click', () => g.onCut());\n"
    "document.querySelectorAll('.shp').forEach((b) => b.addEventListener('click', () => {\n"
    "  g.sel = b.dataset.shape;\n"
    "  g.active = null;  // the next tap on the flyer places this shape\n"
    "  draw();\n"
    "}));")
rep('<meta name="robots" content="noindex">', '<meta name="robots" content="noindex">\\n<script src="https://cdn.jsdelivr.net/npm/polygon-clipping@0.15.7/dist/polygon-clipping.umd.min.js"></script>')
rep("const LOGO = __LOGO__;", "const LOGO = __LOGO__;\n" + open(D + '../motif/shapes.js').read().replace('\\\\', '\\\\\\\\'))
rep('#app{{position:relative;z-index:1;max-width:none}}', '#app{{position:relative;z-index:1;max-width:none}}' + '\n/* hand-ruled lines: the straight hairlines are drawn as slightly uneven pen lines */\n#app [style*="border-bottom: 1px solid #262422"]{{border-bottom-color:transparent !important;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20viewBox%3D%220%200%20600%203.2%22%20preserveAspectRatio%3D%22none%22%3E%3Cpath%20d%3D%22M0%201.52%20L12%201.56%20L24%201.53%20L36%201.58%20L48%201.63%20L60%201.48%20L72%201.36%20L84%201.54%20L96%201.48%20L108%201.43%20L120%201.64%20L132%201.62%20L144%201.72%20L156%201.68%20L168%201.70%20L180%201.56%20L192%201.61%20L204%201.73%20L216%201.70%20L228%201.74%20L240%201.76%20L252%201.57%20L264%201.66%20L276%201.67%20L288%201.59%20L300%201.44%20L312%201.61%20L324%201.60%20L336%201.67%20L348%201.77%20L360%201.79%20L372%201.86%20L384%201.75%20L396%201.80%20L408%201.72%20L420%201.83%20L432%201.88%20L444%201.67%20L456%201.53%20L468%201.46%20L480%201.65%20L492%201.62%20L504%201.65%20L516%201.57%20L528%201.58%20L540%201.55%20L552%201.52%20L564%201.57%20L576%201.61%20L588%201.73%20L600%201.75%22%20fill%3D%22none%22%20stroke%3D%22%23262422%22%20stroke-opacity%3D%221%22%20stroke-width%3D%221%22%20vector-effect%3D%22non-scaling-stroke%22/%3E%3Cpath%20d%3D%22M0%201.62%20L12%201.64%20L24%201.65%20L36%201.62%20L48%201.55%20L60%201.57%20L72%201.47%20L84%201.64%20L96%201.50%20L108%201.48%20L120%201.57%20L132%201.70%20L144%201.74%20L156%201.63%20L168%201.59%20L180%201.64%20L192%201.73%20L204%201.63%20L216%201.77%20L228%201.72%20L240%201.67%20L252%201.52%20L264%201.73%20L276%201.76%20L288%201.48%20L300%201.47%20L312%201.50%20L324%201.65%20L336%201.63%20L348%201.86%20L360%201.90%20L372%201.87%20L384%201.87%20L396%201.76%20L408%201.62%20L420%201.85%20L432%201.77%20L444%201.59%20L456%201.51%20L468%201.49%20L480%201.57%20L492%201.51%20L504%201.74%20L516%201.53%20L528%201.69%20L540%201.65%20L552%201.49%20L564%201.56%20L576%201.61%20L588%201.77%20L600%201.77%22%20fill%3D%22none%22%20stroke%3D%22%23262422%22%20stroke-opacity%3D%220.35%22%20stroke-width%3D%220.6%22%20vector-effect%3D%22non-scaling-stroke%22/%3E%3C/svg%3E") left bottom/100% 3px no-repeat}}\n#app div:nth-of-type(even) > [style*="border-bottom: 1px solid #262422"]{{background-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20viewBox%3D%220%200%20600%203.2%22%20preserveAspectRatio%3D%22none%22%3E%3Cpath%20d%3D%22M0%201.51%20L12%201.69%20L24%201.54%20L36%201.62%20L48%201.48%20L60%201.44%20L72%201.65%20L84%201.54%20L96%201.60%20L108%201.59%20L120%201.58%20L132%201.58%20L144%201.49%20L156%201.63%20L168%201.49%20L180%201.44%20L192%201.33%20L204%201.34%20L216%201.39%20L228%201.58%20L240%201.55%20L252%201.44%20L264%201.41%20L276%201.62%20L288%201.48%20L300%201.55%20L312%201.53%20L324%201.60%20L336%201.55%20L348%201.63%20L360%201.62%20L372%201.66%20L384%201.77%20L396%201.75%20L408%201.59%20L420%201.45%20L432%201.64%20L444%201.62%20L456%201.52%20L468%201.69%20L480%201.69%20L492%201.73%20L504%201.81%20L516%201.68%20L528%201.61%20L540%201.73%20L552%201.57%20L564%201.67%20L576%201.52%20L588%201.60%20L600%201.67%22%20fill%3D%22none%22%20stroke%3D%22%23262422%22%20stroke-opacity%3D%221%22%20stroke-width%3D%221%22%20vector-effect%3D%22non-scaling-stroke%22/%3E%3Cpath%20d%3D%22M0%201.62%20L12%201.77%20L24%201.54%20L36%201.55%20L48%201.40%20L60%201.45%20L72%201.65%20L84%201.44%20L96%201.70%20L108%201.59%20L120%201.63%20L132%201.52%20L144%201.43%20L156%201.51%20L168%201.45%20L180%201.38%20L192%201.31%20L204%201.31%20L216%201.47%20L228%201.67%20L240%201.47%20L252%201.41%20L264%201.33%20L276%201.66%20L288%201.59%20L300%201.48%20L312%201.59%20L324%201.55%20L336%201.43%20L348%201.69%20L360%201.58%20L372%201.58%20L384%201.75%20L396%201.68%20L408%201.57%20L420%201.44%20L432%201.62%20L444%201.64%20L456%201.47%20L468%201.59%20L480%201.59%20L492%201.64%20L504%201.82%20L516%201.65%20L528%201.69%20L540%201.73%20L552%201.62%20L564%201.78%20L576%201.41%20L588%201.49%20L600%201.58%22%20fill%3D%22none%22%20stroke%3D%22%23262422%22%20stroke-opacity%3D%220.35%22%20stroke-width%3D%220.6%22%20vector-effect%3D%22non-scaling-stroke%22/%3E%3C/svg%3E")}}\n#app [style*="border-bottom: 1px solid rgba(38, 36, 34, 0.18)"]{{border-bottom-color:transparent !important;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20viewBox%3D%220%200%20600%203.2%22%20preserveAspectRatio%3D%22none%22%3E%3Cpath%20d%3D%22M0%201.64%20L12%201.70%20L24%201.77%20L36%201.86%20L48%201.86%20L60%201.92%20L72%201.67%20L84%201.64%20L96%201.77%20L108%201.77%20L120%201.84%20L132%201.65%20L144%201.62%20L156%201.54%20L168%201.57%20L180%201.60%20L192%201.45%20L204%201.40%20L216%201.39%20L228%201.59%20L240%201.68%20L252%201.54%20L264%201.66%20L276%201.52%20L288%201.58%20L300%201.47%20L312%201.35%20L324%201.54%20L336%201.47%20L348%201.42%20L360%201.63%20L372%201.74%20L384%201.63%20L396%201.77%20L408%201.73%20L420%201.75%20L432%201.61%20L444%201.75%20L456%201.76%20L468%201.86%20L480%201.91%20L492%201.75%20L504%201.66%20L516%201.54%20L528%201.44%20L540%201.35%20L552%201.36%20L564%201.47%20L576%201.35%20L588%201.48%20L600%201.46%22%20fill%3D%22none%22%20stroke%3D%22%23262422%22%20stroke-opacity%3D%220.22%22%20stroke-width%3D%221%22%20vector-effect%3D%22non-scaling-stroke%22/%3E%3Cpath%20d%3D%22M0%201.59%20L12%201.78%20L24%201.76%20L36%201.81%20L48%201.85%20L60%201.96%20L72%201.56%20L84%201.75%20L96%201.65%20L108%201.83%20L120%201.93%20L132%201.53%20L144%201.69%20L156%201.50%20L168%201.59%20L180%201.48%20L192%201.34%20L204%201.32%20L216%201.50%20L228%201.51%20L240%201.74%20L252%201.65%20L264%201.76%20L276%201.49%20L288%201.55%20L300%201.48%20L312%201.42%20L324%201.45%20L336%201.53%20L348%201.49%20L360%201.71%20L372%201.63%20L384%201.74%20L396%201.67%20L408%201.69%20L420%201.77%20L432%201.71%20L444%201.71%20L456%201.87%20L468%201.88%20L480%201.87%20L492%201.71%20L504%201.59%20L516%201.44%20L528%201.36%20L540%201.40%20L552%201.48%20L564%201.39%20L576%201.24%20L588%201.60%20L600%201.47%22%20fill%3D%22none%22%20stroke%3D%22%23262422%22%20stroke-opacity%3D%220.077%22%20stroke-width%3D%220.6%22%20vector-effect%3D%22non-scaling-stroke%22/%3E%3C/svg%3E") left bottom/100% 3px no-repeat}}\n#app [style*="border-bottom: 1px solid rgba(38, 36, 34, 0.18)"]:nth-child(3n+2){{background-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20viewBox%3D%220%200%20600%203.2%22%20preserveAspectRatio%3D%22none%22%3E%3Cpath%20d%3D%22M0%201.58%20L12%201.61%20L24%201.74%20L36%201.69%20L48%201.66%20L60%201.67%20L72%201.55%20L84%201.57%20L96%201.62%20L108%201.71%20L120%201.55%20L132%201.50%20L144%201.40%20L156%201.56%20L168%201.63%20L180%201.48%20L192%201.67%20L204%201.80%20L216%201.79%20L228%201.77%20L240%201.61%20L252%201.45%20L264%201.50%20L276%201.39%20L288%201.36%20L300%201.35%20L312%201.27%20L324%201.36%20L336%201.41%20L348%201.58%20L360%201.59%20L372%201.64%20L384%201.63%20L396%201.67%20L408%201.64%20L420%201.55%20L432%201.73%20L444%201.85%20L456%201.88%20L468%201.86%20L480%201.73%20L492%201.60%20L504%201.53%20L516%201.42%20L528%201.56%20L540%201.54%20L552%201.67%20L564%201.61%20L576%201.75%20L588%201.82%20L600%201.59%22%20fill%3D%22none%22%20stroke%3D%22%23262422%22%20stroke-opacity%3D%220.22%22%20stroke-width%3D%221%22%20vector-effect%3D%22non-scaling-stroke%22/%3E%3Cpath%20d%3D%22M0%201.52%20L12%201.71%20L24%201.73%20L36%201.80%20L48%201.64%20L60%201.57%20L72%201.58%20L84%201.64%20L96%201.56%20L108%201.61%20L120%201.51%20L132%201.61%20L144%201.46%20L156%201.47%20L168%201.57%20L180%201.38%20L192%201.56%20L204%201.87%20L216%201.71%20L228%201.78%20L240%201.60%20L252%201.38%20L264%201.56%20L276%201.30%20L288%201.39%20L300%201.25%20L312%201.25%20L324%201.29%20L336%201.36%20L348%201.69%20L360%201.66%20L372%201.59%20L384%201.72%20L396%201.60%20L408%201.61%20L420%201.64%20L432%201.76%20L444%201.75%20L456%202.00%20L468%201.80%20L480%201.67%20L492%201.67%20L504%201.49%20L516%201.37%20L528%201.45%20L540%201.44%20L552%201.69%20L564%201.55%20L576%201.78%20L588%201.79%20L600%201.58%22%20fill%3D%22none%22%20stroke%3D%22%23262422%22%20stroke-opacity%3D%220.077%22%20stroke-width%3D%220.6%22%20vector-effect%3D%22non-scaling-stroke%22/%3E%3C/svg%3E")}}\n#app [style*="border-bottom: 1px solid rgba(38, 36, 34, 0.18)"]:nth-child(3n){{background-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20viewBox%3D%220%200%20600%203.2%22%20preserveAspectRatio%3D%22none%22%3E%3Cpath%20d%3D%22M0%201.61%20L12%201.70%20L24%201.82%20L36%201.69%20L48%201.75%20L60%201.77%20L72%201.77%20L84%201.59%20L96%201.44%20L108%201.45%20L120%201.58%20L132%201.50%20L144%201.53%20L156%201.50%20L168%201.64%20L180%201.77%20L192%201.69%20L204%201.82%20L216%201.61%20L228%201.71%20L240%201.80%20L252%201.63%20L264%201.68%20L276%201.68%20L288%201.80%20L300%201.65%20L312%201.65%20L324%201.75%20L336%201.75%20L348%201.65%20L360%201.50%20L372%201.67%20L384%201.64%20L396%201.79%20L408%201.62%20L420%201.71%20L432%201.78%20L444%201.86%20L456%201.63%20L468%201.58%20L480%201.44%20L492%201.57%20L504%201.53%20L516%201.70%20L528%201.63%20L540%201.71%20L552%201.79%20L564%201.65%20L576%201.65%20L588%201.78%20L600%201.74%22%20fill%3D%22none%22%20stroke%3D%22%23262422%22%20stroke-opacity%3D%220.22%22%20stroke-width%3D%221%22%20vector-effect%3D%22non-scaling-stroke%22/%3E%3Cpath%20d%3D%22M0%201.57%20L12%201.65%20L24%201.89%20L36%201.61%20L48%201.77%20L60%201.78%20L72%201.78%20L84%201.50%20L96%201.48%20L108%201.55%20L120%201.53%20L132%201.46%20L144%201.63%20L156%201.51%20L168%201.58%20L180%201.65%20L192%201.75%20L204%201.78%20L216%201.61%20L228%201.66%20L240%201.83%20L252%201.68%20L264%201.64%20L276%201.58%20L288%201.92%20L300%201.75%20L312%201.53%20L324%201.77%20L336%201.80%20L348%201.62%20L360%201.55%20L372%201.78%20L384%201.66%20L396%201.76%20L408%201.54%20L420%201.65%20L432%201.69%20L444%201.77%20L456%201.56%20L468%201.66%20L480%201.45%20L492%201.64%20L504%201.63%20L516%201.77%20L528%201.52%20L540%201.81%20L552%201.70%20L564%201.72%20L576%201.74%20L588%201.82%20L600%201.71%22%20fill%3D%22none%22%20stroke%3D%22%23262422%22%20stroke-opacity%3D%220.077%22%20stroke-width%3D%220.6%22%20vector-effect%3D%22non-scaling-stroke%22/%3E%3C/svg%3E")}}\n#app [style*="border-top: 1px solid rgba(38, 36, 34, 0.18)"]{{border-top-color:transparent !important;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20viewBox%3D%220%200%20600%203.2%22%20preserveAspectRatio%3D%22none%22%3E%3Cpath%20d%3D%22M0%201.58%20L12%201.61%20L24%201.74%20L36%201.69%20L48%201.66%20L60%201.67%20L72%201.55%20L84%201.57%20L96%201.62%20L108%201.71%20L120%201.55%20L132%201.50%20L144%201.40%20L156%201.56%20L168%201.63%20L180%201.48%20L192%201.67%20L204%201.80%20L216%201.79%20L228%201.77%20L240%201.61%20L252%201.45%20L264%201.50%20L276%201.39%20L288%201.36%20L300%201.35%20L312%201.27%20L324%201.36%20L336%201.41%20L348%201.58%20L360%201.59%20L372%201.64%20L384%201.63%20L396%201.67%20L408%201.64%20L420%201.55%20L432%201.73%20L444%201.85%20L456%201.88%20L468%201.86%20L480%201.73%20L492%201.60%20L504%201.53%20L516%201.42%20L528%201.56%20L540%201.54%20L552%201.67%20L564%201.61%20L576%201.75%20L588%201.82%20L600%201.59%22%20fill%3D%22none%22%20stroke%3D%22%23262422%22%20stroke-opacity%3D%220.22%22%20stroke-width%3D%221%22%20vector-effect%3D%22non-scaling-stroke%22/%3E%3Cpath%20d%3D%22M0%201.52%20L12%201.71%20L24%201.73%20L36%201.80%20L48%201.64%20L60%201.57%20L72%201.58%20L84%201.64%20L96%201.56%20L108%201.61%20L120%201.51%20L132%201.61%20L144%201.46%20L156%201.47%20L168%201.57%20L180%201.38%20L192%201.56%20L204%201.87%20L216%201.71%20L228%201.78%20L240%201.60%20L252%201.38%20L264%201.56%20L276%201.30%20L288%201.39%20L300%201.25%20L312%201.25%20L324%201.29%20L336%201.36%20L348%201.69%20L360%201.66%20L372%201.59%20L384%201.72%20L396%201.60%20L408%201.61%20L420%201.64%20L432%201.76%20L444%201.75%20L456%202.00%20L468%201.80%20L480%201.67%20L492%201.67%20L504%201.49%20L516%201.37%20L528%201.45%20L540%201.44%20L552%201.69%20L564%201.55%20L576%201.78%20L588%201.79%20L600%201.58%22%20fill%3D%22none%22%20stroke%3D%22%23262422%22%20stroke-opacity%3D%220.077%22%20stroke-width%3D%220.6%22%20vector-effect%3D%22non-scaling-stroke%22/%3E%3C/svg%3E") left top/100% 3px no-repeat}}\n/* paper grain on the birch */\n#app > div{{background-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20width%3D%22220%22%20height%3D%22220%22%3E%3Cfilter%20id%3D%22g%22%3E%3CfeTurbulence%20type%3D%22fractalNoise%22%20baseFrequency%3D%22.85%22%20numOctaves%3D%223%22%20stitchTiles%3D%22stitch%22/%3E%3CfeColorMatrix%20values%3D%220%200%200%200%20.36%20%200%200%200%200%20.29%20%200%200%200%200%20.2%20%200%200%200%20.55%20-.2%22/%3E%3C/filter%3E%3Crect%20width%3D%22220%22%20height%3D%22220%22%20filter%3D%22url%28%23g%29%22%20opacity%3D%22.35%22/%3E%3C/svg%3E") !important;background-size:220px 220px !important}}\n')
rep('<svg class="ants" aria-hidden="true"><rect x="0" y="0" width="100%" height="100%"></rect></svg>\n<span class="lz" aria-hidden="true"><i></i></span>\n<span class="t"><b>ARM THE LASER</b><small>cut a piece out of this flyer</small></span>\n<span class="go" aria-hidden="true">&rarr;</span>', '<span class="t"><b>READY &middot; PRESS START</b><small>cut a piece out of this flyer</small></span>\n<span class="knob" aria-hidden="true"><span class="cap"></span><span class="klbl">START</span></span>')
rep('@media (prefers-reduced-motion: reduce){{.arm .ants rect', '\n/* the arm control as a panel on a laser controller: amber LCD, a round start button, screws */\n#dock .arm{{position:relative;gap:14px;min-height:82px;padding:11px 14px 11px 12px;background:linear-gradient(180deg,#3B3936 0%,#2B2926 100%);border:1px solid #4E4B46;box-shadow:inset 0 1px 0 rgba(255,255,255,.08),inset 0 -2px 0 rgba(0,0,0,.35)}}\n#dock .arm::before{{content:"";position:absolute;inset:5px;pointer-events:none;background:radial-gradient(circle at 3px 3px,#6A6660 1.6px,#1E1D1B 2.3px,transparent 2.6px) 0 0/100% 100% no-repeat,radial-gradient(circle at calc(100% - 3px) 3px,#6A6660 1.6px,#1E1D1B 2.3px,transparent 2.6px) 0 0/100% 100% no-repeat,radial-gradient(circle at 3px calc(100% - 3px),#6A6660 1.6px,#1E1D1B 2.3px,transparent 2.6px) 0 0/100% 100% no-repeat,radial-gradient(circle at calc(100% - 3px) calc(100% - 3px),#6A6660 1.6px,#1E1D1B 2.3px,transparent 2.6px) 0 0/100% 100% no-repeat}}\n#dock .arm .t{{position:relative;align-self:stretch;justify-content:center;gap:4px;padding:7px 10px;margin-left:6px;background:linear-gradient(180deg,#D8B57A,#C79A5B 70%,#BC8E50);border:2px solid #171615;box-shadow:inset 0 0 0 1px rgba(255,255,255,.18),inset 0 3px 8px rgba(60,35,10,.35);color:#33230E;overflow:hidden}}\n#dock .arm .t::after{{content:"";position:absolute;inset:0;pointer-events:none;background:repeating-linear-gradient(0deg,rgba(51,35,14,.07) 0 1px,transparent 1px 3px),linear-gradient(115deg,rgba(255,255,255,.22) 0,rgba(255,255,255,0) 38%)}}\n#dock .arm .t b{{font-size:13.5px;letter-spacing:.1em;color:#2A1C0A}}\n#dock .arm .t small{{font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:rgba(42,28,10,.78)}}\n#dock .arm .knob{{flex:none;display:flex;flex-direction:column;align-items:center;gap:5px}}\n#dock .arm .cap{{position:relative;width:50px;height:50px;border-radius:50%;background:radial-gradient(circle at 50% 50%,#2A2826 0 21px,transparent 21.5px),radial-gradient(circle at 35% 28%,#C9C3B6,#7D776C 55%,#4A4743);box-shadow:0 3px 5px rgba(0,0,0,.55),inset 0 1px 1px rgba(255,255,255,.35)}}\n#dock .arm .cap::after{{content:"";position:absolute;left:7px;top:6px;width:36px;height:36px;border-radius:50%;background:radial-gradient(circle at 38% 30%,#F0A27F 0,#D9825E 22%,#B4593A 58%,#7E3520 100%);box-shadow:0 3px 0 #5A2414,0 4px 6px rgba(0,0,0,.45),inset 0 -2px 3px rgba(0,0,0,.25);transition:transform .08s,box-shadow .08s;animation:capglow 2.4s ease-in-out infinite}}\n@keyframes capglow{{0%,100%{{filter:brightness(1)}}50%{{filter:brightness(1.12)}}}}\n#dock .arm:active .cap::after{{transform:translateY(3px);box-shadow:0 0 0 #5A2414,0 1px 2px rgba(0,0,0,.45),inset 0 -1px 2px rgba(0,0,0,.25)}}\n#dock .arm .klbl{{font-size:9px;letter-spacing:.16em;color:#BDB4A6}}\n#dock .arm.compact{{min-height:64px}}\n#dock .arm.compact .cap{{width:42px;height:42px;background:radial-gradient(circle at 50% 50%,#2A2826 0 17px,transparent 17.5px),radial-gradient(circle at 35% 28%,#C9C3B6,#7D776C 55%,#4A4743)}}\n#dock .arm.compact .cap::after{{left:6px;top:5px;width:30px;height:30px}}\n@media (prefers-reduced-motion: reduce){{#dock .arm .cap::after{{animation:none}}}}\n' + '@media (prefers-reduced-motion: reduce){{.arm .ants rect')
open(D + 'build_v6.py', 'w').write(s)
print('wrote build_v6.py')
