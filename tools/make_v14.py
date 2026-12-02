#!/usr/bin/env python3
"""Flyer v14 (from v13): no kicker line on the share image; the page scrolls while a shape is being
adjusted (only a touch that starts on a shape, a handle or a free-drawn line holds the page still;
a tap on empty sheet places the shape, a swipe scrolls); shapes cannot be scaled below 100px across.
Usage: make_v14.py  (edits v14e/index.html and v14h/index.html in place, copied from v13)."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIN_PX = 100  # smallest a shape may be, longest side in CSS px

def rep(h, a, b, n=1):
    assert h.count(a) == n, (a[:90], h.count(a)); return h.replace(a, b)

for lang in ('e', 'h'):
    f = os.path.join(ROOT, 'v14' + lang, 'index.html'); h = open(f).read()
    # 1. share image: drop the small kicker line above the headline
    if lang == 'e':
        h = rep(h, "        ctx.fillStyle = '#5F5A52'; ctx.font = '500 26px ' + mono;\n        if ('letterSpacing' in ctx) ctx.letterSpacing = '2px';\n        ctx.fillText('I LASER-CUT HIS WEBSITE', 110, 278);\n        if ('letterSpacing' in ctx) ctx.letterSpacing = '0px';\n", '')
    else:
        h = rep(h, "        ctx.fillStyle = '#5F5A52'; ctx.font = '500 26px ' + mono;\n        ctx.direction = 'rtl'; ctx.textAlign = 'right'; ctx.font = '500 30px ' + mono;\n        ctx.fillText('חתכתי לו את האתר בלייזר', 970, 278);\n", "        ctx.direction = 'rtl'; ctx.textAlign = 'right';\n")
    # 2. scrolling while adjusting: the page is only locked while the machine runs
    h = rep(h, "html.locked #ov{pointer-events:auto;touch-action:none;cursor:crosshair}",
            "html.locked #ov{pointer-events:auto;touch-action:none;cursor:crosshair}\nhtml.armed #ov{pointer-events:auto;touch-action:pan-y;cursor:crosshair}\nhtml.armed.freehand #ov{touch-action:none}")
    h = rep(h, "    const st = g.state, mode = g.mode, accent = '#B4593A';\n",
            "    const st = g.state, mode = g.mode, accent = '#B4593A';\n"
            "    { const de = document.documentElement;\n"
            "      de.classList.toggle('locked', ['intro', 'tracing', 'cutting', 'closing', 'opening'].indexOf(mode) >= 0);\n"
            "      de.classList.toggle('armed', mode === 'draw');\n"
            "      de.classList.toggle('freehand', mode === 'draw' && g.sel === 'free'); }\n")
    # a press on empty sheet waits: a tap places the shape, a swipe scrolls the page
    h = rep(h, "    // one shape at a time: placing a new one takes the old one off the sheet\n    this.state.strokes",
            "    this.pending = { p, x: e.clientX, y: e.clientY };\n  }\n  place(p) {\n    // one shape at a time: placing a new one takes the old one off the sheet\n    this.state.strokes")
    h = rep(h, "    this.active = gid; this.setGroup(gid);\n    this.drag = { gid, kind: 'move', ox: 0, oy: 0 };\n    draw();\n  }",
            "    this.active = gid; this.setGroup(gid);\n    draw();\n  }")
    h = rep(h, "    if (this.sel === 'free') { this.active = null; return this.freeDown(e); }\n    e.preventDefault();\n    try { ov.setPointerCapture(e.pointerId); } catch (err) {}\n    this.groups = this.groups || {}; this.gseq = this.gseq || 0;\n    const p = this.pt(e);\n",
            "    if (this.sel === 'free') { this.active = null; return this.freeDown(e); }\n    this.groups = this.groups || {}; this.gseq = this.gseq || 0;\n    const p = this.pt(e);\n    const hold = () => { e.preventDefault(); try { ov.setPointerCapture(e.pointerId); } catch (err) {} };\n")
    h = rep(h, "{ this.drag = { gid, kind: 'rot', a0:", "{ hold(); this.drag = { gid, kind: 'rot', a0:")
    h = rep(h, "{ this.drag = { gid, kind: 'size', d0:", "{ hold(); this.drag = { gid, kind: 'size', d0:")
    h = rep(h, "{ this.active = gid; this.drag = { gid, kind: 'move',", "{ hold(); this.active = gid; this.drag = { gid, kind: 'move',")
    h = rep(h, "  onMove(e) {\n    if (this.state.cur) return this.freeMove(e);\n",
            "  onMove(e) {\n    if (this.pending && Math.hypot(e.clientX - this.pending.x, e.clientY - this.pending.y) > 10) this.pending = null;\n    if (this.state.cur) return this.freeMove(e);\n")
    h = rep(h, "  onUp() { if (this.state.cur) return this.freeUp(); const d = this.drag; this.drag = null; if (d) draw(); }",
            "  onUp() { if (this.pending) { const q = this.pending.p; this.pending = null; if (this.mode === 'draw') this.place(q); return; } if (this.state.cur) return this.freeUp(); const d = this.drag; this.drag = null; if (d) draw(); }\n"
            "  onCancel() { this.pending = null; if (this.state.cur) return this.freeUp(); const d = this.drag; this.drag = null; if (d) draw(); }")
    h = rep(h, "ov.addEventListener('pointercancel', () => g.onUp());", "ov.addEventListener('pointercancel', () => g.onCancel());")
    h = rep(h, "ov.addEventListener('touchmove', (e) => { if (g.mode !== 'idle') e.preventDefault(); }, { passive: false });",
            "// hold the page still only while a shape or a line is being worked; otherwise the flyer scrolls\n"
            "const holding = () => !!(g.drag || g.state.cur) || (g.mode !== 'idle' && g.mode !== 'draw' && g.mode !== 'parking');\n"
            "ov.addEventListener('touchstart', (e) => { if (holding()) e.preventDefault(); }, { passive: false });\n"
            "ov.addEventListener('touchmove', (e) => { if (holding()) e.preventDefault(); }, { passive: false });\n"
            "addEventListener('scroll', () => { if (g.mode === 'draw') draw(); }, { passive: true });")
    # 3. a smallest size for shapes
    h = rep(h, "else { const f = Math.hypot(p[0] - gr.cx, p[1] - gr.cy) / Math.max(10, d.d0); const lim = gr.type === 'merged' ? [0.3, 3] : [18, 150];",
            "else { const f = Math.hypot(p[0] - gr.cx, p[1] - gr.cy) / Math.max(10, d.d0); const ext = gr.type === 'merged' ? Math.max(...[].concat(...gr.base.map((q) => q.pts)).map((q) => Math.max(Math.abs(q[0]), Math.abs(q[1])))) * 2 : 2; const lim = gr.type === 'merged' ? [%d / ext, 3] : [%d / 2, 150];" % (MIN_PX, MIN_PX))
    # no shape may start below the minimum either (scale s is half the longest side)
    h = rep(h, 'egg: 46,', 'egg: %d,' % (MIN_PX // 2), 2)  # placing a shape and swapping it from the tray
    open(f, 'w').write(h)
    print('v14' + lang, 'ok')
