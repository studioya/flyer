#!/usr/bin/env python3
"""v13 = v12, but Share stays greyed out while the video records, filling like a progress bar,
and turns into the Share button when the video is ready. One tap then always shares.

Reads v12/index.html (built by make_v12.py), writes v13/index.html.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = open(os.path.join(ROOT, 'v12', 'index.html')).read()


def rep(old, new, count=1):
    global h
    assert h.count(old) == count, (old[:90], h.count(old))
    h = h.replace(old, new)


rep('job.yardenamir.com/v12/', 'job.yardenamir.com/v13/')
# Bezalel: 2020–2026
rep('· 2019–2026</span>', '· 2020–2026</span>')
# the bar shows from the start of recording, so it redraws on every step
rep("if (p !== this.storyPct) { this.storyPct = p; if (this.shareWanted) draw(); }", "if (p !== this.storyPct) { this.storyPct = p; draw(); }")
rep('''    $('shareB').disabled = cutting;
    const filming = !!(g.shareWanted && g.storyBusy);''', '''    const filming = !!g.storyBusy;
    $('shareB').disabled = cutting || filming;''')
rep("'FILMING… ' + (g.storyPct || 0) + '%'", "'RECORDING… ' + (g.storyPct || 0) + '%'")
rep("(filming ? 'Making your video · it shares the moment it’s done' :", "(filming ? 'Recording your cut · Share opens when the video is ready' :")
# greyed out, with the recorded part filled in
rep('#shareB.filming{background:linear-gradient(90deg,#F1E9DC var(--p,0%),rgba(241,233,220,.62) var(--p,0%));color:#262422;border-color:#F1E9DC}',
    '#shareB.filming,#shareB.filming:disabled{opacity:1;cursor:progress;color:#262422;border-color:rgba(241,233,220,.55);background:linear-gradient(90deg,rgba(241,233,220,.78) var(--p,0%),rgba(241,233,220,.42) var(--p,0%))}\n'
    '[dir=rtl] #shareB.filming,[dir=rtl] #shareB.filming:disabled{background:linear-gradient(270deg,rgba(241,233,220,.78) var(--p,0%),rgba(241,233,220,.42) var(--p,0%))}')


# ---------- no orphans: no lone word on a last line, no lone tag on a last row ----------
rep('>Designer · Making &amp; Fabrication Instructor · Craft Researcher</div>',
    '><span class="nw">Designer</span>&nbsp;· <span class="nw">Making &amp; Fabrication Instructor</span>&nbsp;· <span class="nw">Craft Researcher</span></div>')
rep('</style>\n</head>', """
/* no orphans (see the no-orphans script at the end of the page) */
.nw{white-space:nowrap}
#app :is(p,li,span,div,a,figcaption){text-wrap:pretty}
#app h1{text-wrap:balance}
/* the mail button stays on one line; on the narrowest phones its type steps down */
#app .sk-primary{white-space:nowrap;font-size:min(20px,5.4vw) !important}
</style>
</head>""")
NO_ORPHANS = """<script>
/* No orphans. Text: the last two words of every text block are joined with a no-break space
   (a trailing "· 2023" rides with the word before it), backing up text-wrap: pretty.
   Tags: if a tag list ends with one tag alone on its row, the nearest tag that fixes it moves to the end. */
(() => {
  const W = /[\\p{L}\\p{N}]/u;
  const skip = 'svg,script,style,.sk-tag,.sk-tape,button,#dock,#warn';
  function glue(el) {
    const nodes = [], tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    let n; while ((n = tw.nextNode())) if (!n.parentElement.closest(skip)) nodes.push(n);
    const map = []; let s = '';
    nodes.forEach((nd) => { for (let i = 0; i < nd.textContent.length; i++) { map.push([nd, i]); s += nd.textContent[i]; } });
    const toks = []; const re = /\\S+/g; let m; while ((m = re.exec(s))) toks.push([m.index, m.index + m[0].length, m[0]]);
    let words = 0, k = -1;
    for (let i = toks.length - 1; i >= 0; i--) if (W.test(toks[i][2]) && ++words === 2) { k = i; break; }
    if (k < 0) return;
    const fix = new Map();
    for (let c = toks[k][1]; c < s.length; c++) if (s[c] === ' ') { const [nd, i] = map[c]; (fix.get(nd) || fix.set(nd, []).get(nd)).push(i); }
    fix.forEach((idx, nd) => { const a = nd.textContent.split(''); idx.forEach((i) => { a[i] = '\\u00a0'; }); nd.textContent = a.join(''); });
  }
  const blocks = () => [...document.querySelectorAll('#app *')].filter((e) => !e.closest(skip)
    && [...e.childNodes].some((c) => c.nodeType === 3 && c.textContent.trim())
    && getComputedStyle(e).display !== 'inline' && !(e.parentElement && e.parentElement.closest('.nw')));
  function tagRows(g) {
    const kids = g.__order || (g.__order = [...g.children]);
    kids.forEach((c) => g.appendChild(c));
    const lastRow = () => { const t = [...g.children].map((c) => Math.round(c.getBoundingClientRect().top)), mx = Math.max(...t); return [new Set(t).size, t.filter((x) => x === mx).length]; };
    const [rows, last] = lastRow();
    if (rows < 2 || last > 1) return;
    for (let i = kids.length - 2; i >= 0; i--) { g.appendChild(kids[i]); if (lastRow()[1] > 1) return; kids.forEach((c) => g.appendChild(c)); }
    for (let i = kids.length - 2; i >= 0; i--) for (let j = i - 1; j >= 0; j--) {
      g.appendChild(kids[j]); g.appendChild(kids[i]); if (lastRow()[1] > 1) return; kids.forEach((c) => g.appendChild(c));
    }
  }
  const tags = () => new Set([...document.querySelectorAll('.sk-tag')].map((t) => t.parentElement)).forEach(tagRows);
  blocks().forEach(glue);
  tags();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(tags);
  let tm; addEventListener('resize', () => { clearTimeout(tm); tm = setTimeout(tags, 120); });
})();
</script>
"""
rep('</body>', NO_ORPHANS + '</body>')

os.makedirs(os.path.join(ROOT, 'v13'), exist_ok=True)
open(os.path.join(ROOT, 'v13', 'index.html'), 'w').write(h)
print('v13 written')
