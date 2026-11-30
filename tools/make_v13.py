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

os.makedirs(os.path.join(ROOT, 'v13'), exist_ok=True)
open(os.path.join(ROOT, 'v13', 'index.html'), 'w').write(h)
print('v13 written')
