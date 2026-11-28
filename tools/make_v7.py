#!/usr/bin/env python3
"""Derive build_v7.py from build_v6.py: same game, new page content and layout (v7_content.html)."""
D = '/tmp/claude-0/-home-user/de665114-9855-5d3e-a296-c68bfd085cac/scratchpad/v5/'
s = open(D + 'build_v6.py').read()
def rep(o, n):
    global s
    assert s.count(o) == 1, o[:80]; s = s.replace(o, n)
rep("OUT = '/home/user/flyer/v6/index.html'", "OUT = '/home/user/flyer/v7/index.html'")
rep('https://job.yardenamir.com/v6/', 'https://job.yardenamir.com/v7/')
rep("assert 'id=\"shareLinkBtn\"' in content and 'id=\"linkMsg\"' in content",
    "assert 'id=\"shareLinkBtn\"' in content and 'id=\"linkMsg\"' in content\n"
    "_logo = lambda w: '<svg width=\"%d\" height=\"%d\" viewBox=\"0 0 42.00 42.00\" role=\"img\" aria-label=\"Yarden Amir test-plate mark\" style=\"display: block; color: #262422\">' % (w, w) + LOGO_INNER.replace('id=\"', 'id=\"f%d' % w).replace('url(#', 'url(#f%d' % w) + '</svg>'\n"
    "content = open(" + repr(D + 'v7_content.html') + ").read().replace('__LOGO_SVG__', _logo(40)).replace('__LOGO_SMALL__', _logo(24))\n"
    "content += '<svg width=\"0\" height=\"0\" style=\"position:absolute\" aria-hidden=\"true\"><defs><filter id=\"pencilF\" x=\"-5%\" y=\"-20%\" width=\"110%\" height=\"140%\"><feTurbulence type=\"fractalNoise\" baseFrequency=\"1.3\" numOctaves=\"2\" seed=\"3\" result=\"n\"/><feDisplacementMap in=\"SourceGraphic\" in2=\"n\" scale=\"1.4\"/></filter></defs></svg>'\n"
    "assert 'id=\"shareLinkBtn\"' in content")
V7CSS = """
.v7 a:hover{color:#7A5A30}
.pencil-under{position:relative;white-space:nowrap}
.pencil-under svg{position:absolute;left:-2%;bottom:-0.14em;width:104%;height:0.34em;overflow:visible;filter:url(#pencilF)}
.pencil-ring{position:relative;display:inline-block}
.pencil-ring svg{position:absolute;left:-16%;top:-34%;width:132%;height:168%;overflow:visible;filter:url(#pencilF)}
.pencil-under path,.pencil-ring path{fill:none;stroke:#C2342A;stroke-width:2.1;stroke-linecap:round;stroke-linejoin:round;opacity:.85;vector-effect:non-scaling-stroke}
.pencil-under path.faint{stroke-width:1;opacity:.45}
@media (min-width:600px){.v7 h1{font-size:52px !important;max-width:420px !important}}
"""
rep("page = (head_html", "head_html = head_html.replace('</style>', " + repr(V7CSS) + " + '</style>', 1)\npage = (head_html")
open(D + 'build_v7.py', 'w').write(s)
print('wrote build_v7.py')
