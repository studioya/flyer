"""Parametric objects PDF, airier layout: one idea per page, 1-3 large images.
Writes Parametric02-11.dc.html into the folder given as argv[1]. Page 01 (cover) is untouched."""
import re, sys, os
OUT = sys.argv[1]
LANG = sys.argv[3] if len(sys.argv) > 3 else 'en'
import param_he
MISSING = []
def L(s):
    # Hebrew string for an English one; unchanged in English
    if LANG != 'he':
        return s
    if s not in param_he.HE:
        MISSING.append(s)
    return param_he.HE.get(s, s)
OLD = sys.argv[2]  # folder with the previous Parametric06 (for the G-code panels)
MONO = "'IBM Plex Mono', ui-monospace, Menlo, monospace"
HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>%s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&amp;family=IBM+Plex+Mono:wght@400;500;700&amp;display=swap" rel="stylesheet">
<style>
body{margin:0;background:#FFFFFF}
a{color:#262422;text-decoration:underline;text-underline-offset:2px}a:hover{color:#262422}
</style>
</helmet>
<div style="width: 1123px; height: 794px; box-sizing: border-box; background: #FFFFFF; color: #262422; font-variant-numeric: oldstyle-nums; font-family: 'EB Garamond', Garamond, 'Times New Roman', serif; padding: 48px 56px; display: flex; flex-direction: column; gap: 28px">
<div style="display: flex; justify-content: space-between; font-family: %s; font-size: 12px; color: #5F5A52"><span>PARAMETRIC OBJECTS</span><span>YARDEN AMIR</span></div>
'''
FOOT = '''<div style="display: flex; justify-content: space-between; font-family: %s; font-size: 12px; color: #5F5A52"><span>%s</span><span>%s</span></div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1123,"height":794}}'>
class Component extends DCLogic {
  renderVals() { return {}; }
}
</script>
</body>
</html>
'''
_tape_n = [0]
def tape(t):
    _tape_n[0] += 1
    rot = '-0.6deg' if _tape_n[0] % 2 else '0.5deg'
    return ('<div style="align-self: flex-start; display: inline-block; background: #262422; color: #FFFFFF; font-family: %s; font-size: 13px; font-weight: 700; line-height: 1; letter-spacing: 0.01em; text-transform: uppercase; padding: 6px 9px 5px; white-space: nowrap; transform: rotate(%s)">%s</div>' % (MONO, rot, L(t)))
def h2(t): return '<h2 style="margin: 0; font-size: 34px; line-height: 1.08; font-weight: 500; letter-spacing: -0.005em">%s</h2>' % L(t)
def p(t): return '<p style="margin: 6px 0 0; font-size: 17px; line-height: 1.45">%s</p>' % L(t)
CAPS = "font-family: %s; font-size: 12px; line-height: 1.5; color: #5F5A52" % MONO
RULE = "padding-top: 12px; border-top: 1px solid rgba(38, 36, 34, 0.18)"
def seps(t):
    t = t.replace('G-code', 'G&#8209;code')  # never split G-code at its hyphen
    # a line of items joined by ' · ' breaks only at the separators, and the dot stays with the item before it
    if ' · ' not in t:
        return t
    parts = t.split(' · ')
    # short items never split; a long chain (a → b → c) may still wrap after its arrows
    out = []
    for k, p in enumerate(parts):
        dot = '&nbsp;·' if k < len(parts) - 1 else ''
        if len(p) <= 28:
            out.append('<span style="white-space: nowrap">%s%s</span>' % (p, dot))
        else:
            # keep the last word with its dot, splitting only at a space outside any tag (a <bdi> run counts as one word)
            depth, cut = 0, -1
            for k2, ch in enumerate(p):
                if ch == '<': depth += 1
                elif ch == '>': depth -= 1
                elif ch == ' ' and depth == 0: cut = k2
            if '<bdi' in p:  # never split inside an isolated Latin run
                m = list(re.finditer(r'<bdi[^>]*>.*?</bdi>', p))
                cut = max([c for c in [cut] if not any(x.start() <= c < x.end() for x in m)] + [-1])
            head, last = (p[:cut], p[cut + 1:]) if cut >= 0 else ('', p)
            out.append('%s <span style="white-space: nowrap">%s%s</span>' % (head, last, dot) if head else '<span style="white-space: nowrap">%s%s</span>' % (last, dot))
    return ' '.join(out)
def mono(t, rule=True): return '<div style="%s%s">%s</div>' % (CAPS, '; ' + RULE if rule else '', seps(L(t)))
def ol(items, start=1):
    return ('<ol start="%d" style="margin: 6px 0 0; padding: 12px 0 0 22px; %s; %s; color: #262422; display: flex; flex-direction: column; gap: 6px">%s</ol>'
            % (start, RULE, CAPS, ''.join('<li>%s</li>' % L(i) for i in items)))
# Hebrew copies of drawings whose labels are in English (rendered from the same SVGs, labels translated)
IMG_HE = {'1fa3f7ef0c483bb716756dc57f8fa72c': 'd8b03eed48b53c02ef448fef1f2d82c4', '772fefe59e3633d666826fd83cd0993c': 'ac692f2881a26966fbc8c5c664ed60ee'}
def img(i, alt, w, h, extra=''):
    if LANG == 'he': i = IMG_HE.get(i, i)
    return '<img src="/_blob/%s" alt="%s" style="display: block; width: %dpx; height: %dpx; object-fit: contain; border-radius: 0%s">' % (i, alt, w, h, extra)
def fig(i, alt, w, h, cap, serif=False, credit=None):
    alt, cap = re.sub(r'<[^>]+>', '', L(alt)), L(cap)  # alt text is plain text, no markup
    credit = L(credit) if credit else credit
    cs = "font-family: 'EB Garamond', Garamond, 'Times New Roman', serif; font-size: 14px; line-height: 1.35; color: #262422" if serif else CAPS
    cr = ('<span style="position: absolute; left: 0; top: 0; background: #FFFFFF; color: #262422; font-family: %s; font-size: 10px; line-height: 1; padding: 4px 6px 3px">%s</span>' % (MONO, credit)) if credit else ''
    return ('<figure style="margin: 0; display: flex; flex-direction: column; gap: 8px; position: relative; width: %dpx; max-width: 100%%">%s%s<figcaption style="%s">%s</figcaption></figure>'
            % (w, cr, img(i, alt, w, h), cs, cap))
def crop(i, alt, w, h, n, idx, cap):
    cap = L(cap)
    # one panel of a horizontal strip of n equal panels, chosen with object-position so it survives the phone reflow
    pos = 100.0 * idx / (n - 1)
    return ('<figure style="margin: 0; display: flex; flex-direction: column; gap: 8px; width: %dpx; max-width: 100%%"><img src="/_blob/%s" alt="%s" style="display: block; width: %dpx; height: %dpx; aspect-ratio: %d / %d; object-fit: cover; object-position: %.2f%% 50%%; border-radius: 0"><figcaption style="%s">%s</figcaption></figure>'
            % (w, i, alt, w, h, w, h, pos, CAPS, cap))
def cols(left, right=None, align='center', lw=250, gap=40, centre=False):
    if centre:  # text and pictures as one group, centred on the page
        return ('<div style="flex: 1; min-height: 0; display: flex; justify-content: center; align-items: %s; gap: %dpx">'
                '<div style="width: %dpx; flex: none; display: flex; flex-direction: column; gap: 14px">%s</div>%s</div>' % (align, gap, lw, left, right))
    return ('<div style="flex: 1; min-height: 0; display: grid; grid-template-columns: %dpx minmax(0, 1fr); gap: %dpx; align-items: %s">'
            '<div style="display: flex; flex-direction: column; gap: 14px">%s</div>%s</div>' % (lw, gap, align, left, right))
def row(*figs, gap=16, align='flex-end'):
    return '<div style="display: flex; gap: %dpx; align-items: %s">%s</div>' % (gap, align, ''.join(figs))
def colm(*items, gap=22, align='flex-start'):
    return '<div style="display: flex; flex-direction: column; gap: %dpx; align-items: %s">%s</div>' % (gap, align, ''.join(items))

pages = []
MONTHS = r'(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sept?|Oct|Nov|Dec)'
def keep_dates(html):
    # a date never breaks across lines: '1 Nov 2026', 'Nov 2026', '18 Oct'
    html = re.sub(r'(\d{1,2}) (' + MONTHS + r')\b', r'\1&nbsp;\2', html)
    html = re.sub(r'(' + MONTHS + r') (\d{4})', r'\1&nbsp;\2', html)
    html = html.replace('G-code', 'G&#8209;code')  # never split G-code at its hyphen
    html = re.sub(r'(\d)–(\d)', '\\1\u2060–\u2060\\2', html)  # a number range (0.8–2.8mm) never splits at its dash
    return html
def page(title, body, num, foot='yardenamir.com'):
    pages.append((title, HEAD % (title, MONO) + keep_dates(body) + '\n' + FOOT % (MONO, (param_he.COVER.get(foot, foot) if LANG == 'he' else foot), num)))

# 02 terracotta, the object
page('Parametric objects · terracotta', cols(
    tape('01A · TERRACOTTA') + h2('A gradient planned in code, etched pot by pot')
    + p('A rectangular grid loses more cells on each planter, so the column darkens toward its base.')
    + mono('random gradient etch.gh → Rhino → laser'),
    row(fig('abafa0ce6fde50fc6d9c13d1f4bf7242', 'Tall column of stacked terracotta planters, etched darker toward the base', 333, 500,
            '<b><i>The column</i></b>, MDes final exhibition (2023; terracotta)', serif=True, credit='Photo: Dor Kedmi'),
        fig('c60f1acfd2faf1b7da5df69f4c1b0431', 'Close-up of the etched terracotta planters', 373, 500, 'Etched, up close'))), '02')

# 03 terracotta, the process: text and the three drawings across the top, the Random Reduce strip as a full-width base
TH = 180  # height of the top row of drawings
page('Parametric objects · terracotta process',
    '<div style="flex: 1; min-height: 0; width: 920px; margin: 0 auto; display: flex; flex-direction: column; justify-content: center; gap: 26px">'
    '<div style="display: grid; grid-template-columns: 250px minmax(0, 1fr); gap: 40px; align-items: end">'
    '<div style="display: flex; flex-direction: column; gap: 14px">'
    + tape('01B · TERRACOTTA') + h2('From a first draft to a script')
    + ol(['First draft: dense to sparse', 'The column, drawn', 'Random Reduce: each planter loses more cells than the one below', 'Fitted to the tapered planter in Rhino'])
    + '</div>'
    + '<div style="display: flex; gap: 28px; align-items: flex-end; justify-content: flex-start; white-space: nowrap">'
    + fig('0d00e96f1a56ef21ea175dca0c845d02', 'Early pencil sketch of the gradient, dense to sparse', max(118, round(143 * TH / 300)), TH, '01 First draft')
    + fig('77ce168cfef3e96504405bf90be10f60', 'Concept drawing of the stacked planter column', round(40 * TH / 300), TH, '02')
    + fig('84522606cda3307b54ef78f845beb06d', 'Rhino screenshot of the pattern fitted to the tapered planter', round(220 * TH / 300), TH, '04 Fitted in Rhino')
    + '</div></div>'
    + fig('61b36811c546844e7d159b12fde9502e', 'The etch pattern in steps, from dense to sparse, as Random Reduce removes more cells', 920, 313, '03 Random Reduce')
    + '</div>', '03')

# 04 woven seat, the object
page('Parametric objects · woven seat',
    '<div style="flex: 1; min-height: 0; display: flex; flex-direction: column; justify-content: center; gap: 40px">'
    '<div style="display: grid; grid-template-columns: 250px minmax(0, 1fr); gap: 40px; align-items: end">'
    '<div style="display: flex; flex-direction: column; gap: 14px">' + tape('02A · WOVEN SEAT') + h2('A weave drawn in code, imperfect on purpose') + '</div>'
    '<div style="display: flex; flex-direction: column; gap: 14px; max-width: 520px">'
    + p('Warp and weft strips run over and under, then every crossing drifts slightly off true “to mimic the handmade”. A vector shape tells the weave where to skip, so the word HANDMADE reads clearly across the surface.')
    + mono('weave pattern v2.gh') + '</div></div>'
    + fig('3f6ac3f4b589a886bd51a7735359b091', 'Render of the weave as a relief in pine, the word HANDMADE woven into the pattern', 1011, 259,
          'Render: the word HANDMADE woven into the pattern') + '</div>', '04')

# 05 woven seat, the process
W = 262
page('Parametric objects · woven seat process', cols(
    tape('02B · WOVEN SEAT') + h2('Four steps from a grid to a woven word')
    + ol(['Warp and weft strips, laid flat', 'Over / under', 'Random deviation on every crossing', 'Inside a letter, the weft runs over every warp, so the letter shows as a skip']),
    '<div style="display: grid; grid-template-columns: repeat(2, minmax(0, %dpx)); gap: 22px 28px">' % W
    + fig('69351890c0059276f5bdfb49b1b31129', 'Warp and weft strips, laid flat', W, W, '01 Strips, laid flat')
    + fig('b3b19cb136816e89da10b03363783119', 'The strips woven over and under', W, W, '02 Over / under')
    + fig('4fa1a455f243bd6723c356253d43a71f', 'The weave with a random deviation on each crossing', W, W, '03 Random deviation')
    + fig('7c0d35d81f7a8cb84b7f62ccdfdb1c8c', 'The weave skipping inside the letter H: within the dashed outline the weft runs over every warp', W, W, '04 Skip inside a letter: H')
    + '</div>'), '05')

# 06 mashrabiya, the brief
page('Parametric objects · mashrabiya brief', cols(
    tape('03A · MASHRABIYA') + h2('Instructing AI how to design, from one photograph')
    + p('One photograph of a carved window from an 8th-century palace was the whole brief. I looked, compared against the photo, and named what was wrong; the AI rewrote the Python geometry and sent back a new drawing to judge. Eight rounds turned a generic star grid into the museum’s rosette, then into framed panels that read as one continuous screen.')
    + mono('Museum for Islamic Art, Jerusalem · Sept–Nov 2026 · Python (shapely + ezdxf) → DXF → CNC'),
    row(fig('dba5d49ce041cd0c8aec563ca7415e1b', 'Carved stucco window grille from Hisham’s Palace in a museum display', 373, 560,
            '<b><i>The brief</i></b>: carved stucco grille, Khirbat al-Mafjar (8th century), Rockefeller Museum', serif=True)), lw=420), '06')

# 07 mashrabiya, the design rounds
S5 = 'ff2fd716f86b4297d74221e88f897536'; CW, CH = 183, 247
steps = ['<b>01</b> Missed: the underlying symmetry.<br>I asked it to rebuild the pattern from that symmetry instead of tracing it.<br>→ a six-fold hexagonal grid, every crossing checked for CNC',
         '<b>02</b> Missed: each star sits inside a circle.<br>I asked it to centre a circle on every star.',
         '<b>03</b> Missed: the arms are convex, which makes the star read as a flower.<br>I asked it to bow each side out 10% into a petal.',
         '<b>04</b> Missed: the rosette.<br>I marked it in red and asked for more curvature and a sharper tip.<br>→ ogee lobes; the stars are the gaps',
         '<b>05</b> Missed: each panel’s axis falls midway between two star columns.<br>I asked it to shift the field onto that axis.<br>→ 180° rotational symmetry']
page('Parametric objects · mashrabiya rounds',
    '<div style="flex: 1; min-height: 0; display: flex; flex-direction: column; justify-content: center; gap: 36px">'
    '<div style="display: grid; grid-template-columns: 420px minmax(0, 1fr); gap: 40px; align-items: end">'
    '<div style="display: flex; flex-direction: column; gap: 14px">' + tape('03B · MASHRABIYA') + h2('One note, one new drawing, five times') + '</div>'
    '<div style="display: flex; flex-direction: column; gap: 6px; font-size: 16px; line-height: 1.45"><div style="font-family: %s; font-size: 12px; color: #5F5A52">%s</div>' % (MONO, L('THE SPLIT'))
    + '<div>' + L("The eye stayed mine: every decision was made by looking at a render against the photo. The AI did the maths: symmetry, offsets, spacing, and the DXF the CNC shop could cut.") + '</div></div></div>'
    + row(*[crop(S5, L('Stage %d of the lattice motif') % (k + 1), CW, CH, 5, k, steps[k]) for k in range(5)], gap=24, align='flex-start')
    + '</div>', '07')

# 08 mashrabiya, fabrication
page('Parametric objects · mashrabiya fabrication', cols(
    tape('03C · MASHRABIYA') + h2('Cut as framed panels, read as one screen')
    + ol(['The screen was taller than any sheet, so it was divided into framed panels cut from one continuous field, with the seams on solid strips',
          'At first every panel showed its stars the same way, so the seams broke the pattern. Each panel is three and a half pattern repeats tall (one repeat is 315.71mm), so flipping every other panel lines the stars up across the seams, and the screen reads as one field',
          'Three joint positions scored side by side; I chose 20mm joints to match the reveal'], start=6)
    + mono('19mm white PVC, CNC · installed 1 Nov 2026', rule=False),
    row(fig('b0d059bf0cb489b537117a937f7b8b3c', 'Final cutting file: five panels stacked in a tall niche', 78, 552, '<b>06–07</b> DXF'),
        fig('74497b74491d143ea155761bbb13ca66', 'Stack of freshly cut white PVC lattice panels', 311, 552, 'Cut, 18 Oct'),
        fig('1a13b58771446b62f5eafb3862beb4e4', 'Close-up of the joint between two panels, the pattern continuing across', 280, 207, '<b>08</b> Joint: strip · reveal · strip, 20mm each'),
        gap=20), lw=280), '08')

# 09 mashrabiya, installed
page('Parametric objects · mashrabiya installed', cols(
    tape('03D · MASHRABIYA') + h2('Installed')
    + p('Museum for Islamic Art, Jerusalem. The screens fill the gallery’s window niches, from the floor to the balcony.')
    + mono('1 Nov 2026'), gap=24, centre=True, right=
    row(fig('91f6e09dfa291dba0c72ede27fdca785', 'View down the gallery from above, lattice screens along the upper wall', 300, 533, 'Balcony, 17 Nov'),
        colm(fig('61b7a5050c21044d4a6ce4c872b4416b', 'Gallery wall with tall white lattice screens filling the window niches', 400, 301, 'Installed, 1 Nov'),
             fig('8441d5b93624847715058d8b4dc0ba3a', 'Full-height white lattice screen beside the blue Infinity wall', 400, 225, 'Beside the Infinity wall, 17 Nov'), gap=16),
        gap=16)), '09')

# 10 G-code muddler, the object
# text column and photo the same height (361px, measured), centred as one group on the page
page('Parametric objects · G-code muddler',
    '<div style="flex: 1; min-height: 0; display: flex; align-items: center; justify-content: center">'
    '<div style="display: flex; gap: 40px; align-items: flex-start">'
    '<div style="width: 250px; display: flex; flex-direction: column; gap: 14px">'
    + tape('04A · G-CODE MUDDLER') + h2('Rewriting G-code until a bowl becomes a nest')
    + p('A Grasshopper script I wrote, with no AI involved, reads the G-code, shifts the X and Y of each G1 move by a variable amount, and jitters the print order within each layer. The printer follows the new file faithfully, and a clean bowl comes out as a nest.')
    + mono('corrupt gcode / gcode_gh · 2022')
    + '</div>' + fig('3db00a7212eb9981448d5d7b7a4fde84', 'Two white 3D-printed bowls on dark felt: a clean bowl with smooth rings, and its muddled twin, tangled like a nest', 597, 361, '<b><i>G-code muddler</i></b> (2022; 3D printed) · the clean bowl and the same file, muddled', serif=True)
    + '</div></div>', '10')

# 11 G-code muddler, the process (G-code panels reused from the previous page 06, pencil tint in laser red)
old = open(os.path.join(OLD, 'Parametric06.dc.html')).read()
a = old.index('<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 46px">')
b = old.index('<div style="font-family: \'IBM Plex Mono\'', old.index('MUDDLED'))
# find end of the two-panel grid: it closes right before the "Red pencil" note
c = old.index('Red pencil')
gc = old[a:c]
gc = gc[:gc.rindex('<div style=')]  # drop the opening tag of the note
gc = gc.replace('rgba(180, 89, 58, 0.14)', 'rgba(229, 50, 43, 0.10)')
for _lab in ('ORIGINAL · LAYER 30', 'MUDDLED · SAME LINES, SHIFTED + REORDERED'):
    gc = gc.replace('>%s<' % _lab, '>%s<' % L(_lab))
# red pencil: in the gap between the two panels, a hand-drawn line joins each original line to where it landed
# (row centres measured from the rendered page: first row 38.9px below the grid top, 17.81px apart; gap from x=482.5 to 528.5)
import random
random.seed(4)
ROW0, STEP, XL, XR = 38.9, 17.81, 482.5, 528.5
def pencil(i, j):
    y1, y2 = ROW0 + i * STEP, ROW0 + j * STEP
    pts = []
    for k in range(9):
        t = k / 8
        x = XL - 2 + (XR - XL + 4) * t
        y = y1 + (y2 - y1) * (3 * t * t - 2 * t * t * t) + random.uniform(-0.35, 0.35)
        pts.append('%.1f %.1f' % (x, y))
    d = 'M' + ' L'.join(pts)
    return ('<path d="%s" stroke-width="1.5" opacity=".85"/><path d="%s" stroke-width="0.7" opacity=".45" transform="translate(0.6 0.5)"/>'
            '<circle cx="%.1f" cy="%.1f" r="1.7" fill="#C2342A" stroke="none"/><circle cx="%.1f" cy="%.1f" r="1.7" fill="#C2342A" stroke="none"/>'
            % (d, d, XL - 2, y1, XR + 2, y2))
moves = [(1, 2), (2, 1), (4, 5), (5, 4), (7, 8), (8, 7)]
svg = ('<svg class="pencil" viewBox="0 0 1011 200" width="1011" height="200" aria-hidden="true" style="position: absolute; left: 0; top: 0; pointer-events: none; overflow: visible">'
       '<defs><filter id="pencil11" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="1.4" numOctaves="2" seed="4" result="n"/>'
       '<feDisplacementMap in="SourceGraphic" in2="n" scale="1.2"/></filter></defs>'
       '<g fill="none" stroke="#C2342A" stroke-linecap="round" stroke-linejoin="round" filter="url(#pencil11)">'
       + ''.join(pencil(i, j) for i, j in moves) + '</g></svg>')
g_open = '<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 46px">'
assert gc.startswith(g_open)
gc = '<div dir="ltr" style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 46px; position: relative">' + svg + gc[len(g_open):]
SV = 172
page('Parametric objects · G-code muddler process',
    '<div style="flex: 1; min-height: 0; display: flex; flex-direction: column; justify-content: center; gap: 30px">'
    '<div style="display: flex; flex-direction: column; gap: 14px">' + tape('04B · G-CODE MUDDLER') + h2('Same lines, shifted and reordered') + '</div>'
    + row(fig('109f07e6c6b71c73c5ffc718dd68ecb3', 'Toolpath of one layer', SV, SV, '01 Toolpath, one layer'),
          fig('fd38bac3c8cd1611bf8bb55f572e14e3', 'The toolpath with shifted coordinates', SV, SV, '02 Shift coordinates'),
          fig('74951e8f5e563899bfdc878ef9291ac3', 'The toolpath with jittered print order', SV, SV, '03 Jitter print order'),
          fig('5b3a1f0a1480ed95b025b07de02eae19', 'Simulated print before: a clean bowl', SV, SV, '04 Before: clean bowl'),
          fig('afc13e55b6a0c0d7112e1210c1514915', 'Simulated print after: the nest', SV, SV, '05 After: the nest'), gap=37, align='flex-start')
    + '<div style="display: flex; flex-direction: column; gap: 8px">' + gc
    + '<div style="%s">%s</div></div>' % (CAPS, L('Red pencil: the lines that moved · illustrative, from the same simulation as the drawings'))
    + '</div>', '11')

# 12 clay candelabra, the object
page('Parametric objects · clay candelabra', cols(
    tape('05A · CLAY CANDELABRA') + h2('A coral in clay, printed line by line')
    + p('I designed this candelabra parametrically in Grasshopper: nine branching tubes meant to evoke coral. It was printed in clay on our workshop’s 3D Potterbot 10 XL, from G-code made by a slicer built to my method, and then fired.')
    + mono('Grasshopper → Python slicer → G-code → 3D Potterbot 10 XL · Bezalel, Nov 2026'),
    row(fig('150fc7eabd7e47ca405e69eab63c9627', 'The fired clay candelabra on a plain backdrop: nine coral-like tubes branching from one rounded body', 337, 500,
            '<b><i>Clay candelabra</i></b> (2026; fired clay, 3D printed)', serif=True),
        fig('ec47a7711a0f3301985553a5fa7cb266', 'The candelabra on a black dish, a yellow and a red candle burning in two of its tubes', 331, 500,
            'In use'))), '12')

# 13 clay candelabra, the tests
CT = 228
page('Parametric objects · clay candelabra tests', cols(
    tape('05B · CLAY CANDELABRA') + h2('Cura left strings. Test prints set the numbers.')
    + ol(['A ram pushes clay that compresses and answers late, so the Cura print strung and blobbed between the tubes',
          'A 5x5 first-layer matrix (Z1.5–3.5mm × 90–150% clay) set the first layer at Z3.5mm',
          'Four pairs of cylinders tested retraction at 1500, 2000, 3000, and 4000 units; 2500 sits between the two best outcomes',
          'A double-wall ring in flow bands of 100, 92, 85, and 78%: 100% squashed, 78% delaminated, so 88%']),
    row(fig('91682f6823b541c22b64cb4068c9e4b6', 'The first clay print sliced in Cura, strung with loose clay between the tubes', CT, 303, 'The Cura attempt'),
        fig('d11914fe1b7c1ebbcb519c59fe381b17', 'Twenty-five spiral first-layer pads on the print plate, five heights by five clay amounts', CT, 303, 'First-layer matrix'),
        fig('f1c427ce6ba9577c1ec772f33b5a4f7a', 'Double-wall clay ring beside a steel ruler, the lower-flow bands delaminated', CT, 303, 'Flow bands'), gap=18)), '13')

# 14 clay candelabra, the slicer and the split
page('Parametric objects · clay candelabra slicer',
    '<div style="flex: 1; min-height: 0; display: flex; flex-direction: column; justify-content: center; gap: 30px">'
    '<div style="display: grid; grid-template-columns: 300px minmax(0, 1fr); gap: 40px; align-items: end">'
    '<div style="display: flex; flex-direction: column; gap: 14px">' + tape('05C · CLAY CANDELABRA') + h2('My method, Claude’s code') + '</div>'
    '<div style="display: flex; flex-direction: column; gap: 6px; font-size: 16px; line-height: 1.45"><div style="font-family: %s; font-size: 12px; color: #5F5A52">%s</div>' % (MONO, L('THE SPLIT'))
    + '<div>' + L("Claude wrote the slicer, and I told it how. Claude is not a design or a fabrication expert, so the method came from me: one continuous line per layer, hidden corbels under the crotches, retracting while still wiping along the wall, and a test print behind every number.") + '</div></div></div>'
    + row(fig('1fa3f7ef0c483bb716756dc57f8fa72c', 'Section drawn from the G-code: walls in ink, support cylinders as open beads, hatched corbels at the crotches', 502, 385,
            'Section through the G-code: support cylinders and hatched corbels'),
          fig('772fefe59e3633d666826fd83cd0993c', 'Layer 30 from above: double outer wall with fuzzy skin, support cylinders, and corbels joined into one line', 486, 385,
            'Layer 30, one continuous line · 2.5mm lines, 1.8mm layers, 88% flow'), gap=22)
    + '</div>', '14')

# 15 moire lampshade, the object
# text column and photo centred together as one group, the text centred against the photo
page('Parametric objects · moiré lampshade',
    '<div style="flex: 1; min-height: 0; display: flex; align-items: center; justify-content: center">'
    '<div style="display: flex; gap: 48px; align-items: center">'
    '<div style="width: 280px; display: flex; flex-direction: column; gap: 14px">'
    + tape('06A · MOIRÉ LAMPSHADE') + h2('A moiré you turn by hand')
    + p('Two printed cylinders sit one inside the other. The inner one is clear PLA with coloured stripes on its inside face; the outer one has fine ribs on its outside. Turn the outer cylinder and the two sets of lines interfere, so a moiré moves through the light.')
    + mono('In development · Snapmaker U1, four heads · Python → G-code, no slicer · Nov 2026')
    + '</div>' + fig('bc647944010997040162d798d156d32b', 'A printed test arc held against a lit lamp, its diagonal stripes glowing through the clear wall', 476, 560, '<b><i>Moiré lampshade, test arc</i></b> (2026; PLA) · against a lamp', serif=True)
    + '</div></div>', '15')

# 16 moire lampshade, the pattern and the split
page('Parametric objects · moiré lampshade pattern',
    '<div style="flex: 1; min-height: 0; display: flex; flex-direction: column; justify-content: center; gap: 30px">'
    # the Hebrew heading sets on one line, so its column is wider there
    '<div style="display: grid; grid-template-columns: %dpx minmax(0, 1fr); gap: 40px; align-items: end">' % (380 if LANG == 'he' else 300) +
    '<div style="display: flex; flex-direction: column; gap: 14px">' + tape('06B · MOIRÉ LAMPSHADE') + h2('Two patterns from one seed') + '</div>'
    '<div style="display: flex; flex-direction: column; gap: 6px; font-size: 16px; line-height: 1.45"><div style="font-family: %s; font-size: 12px; color: #5F5A52">%s</div>' % (MONO, L('THE SPLIT'))
    + '<div>' + L("Claude wrote the generator per my instructions: both patterns drawn from one seed and written straight to G-code, the filament swapped inside each layer, and every stripe end softened into a ramp that never overlaps its neighbour.") + '</div></div></div>'
    + fig('d9dd9684a5a663d592995da3fcaa23d5', 'Three panels: the inner stripes, the outer ribs, and both nested, where the moiré appears', 1011, 339,
          'Inner stripes (64 lines at −23°), outer ribs (59 at −31°), and both nested: the moiré · seed 1340')
    + '</div>', '16')

# 17 moire lampshade, the ramps
def ramp_chart(w=460, h=246, gap=16):
    """A 30 × 28mm patch of the outer part seen from outside: ribs 4.4mm wide at a 7.45mm pitch, leaning 31°, each three lines
    deep (inner light, middle grey, outer ink). Before: every rib edge steps down by a fixed amount. After: each edge's
    ramp length drifts with height (smooth noise, 0.8-2.8mm, one swing about every 22mm). Illustrative, drawn to the
    generator's dimensions, range and drift; not plotted from its output."""
    import math, random
    k_mm = (w - gap) / 2 / 30.0     # px per mm: two 30mm panels side by side, gap apart
    PW, PH = 30.0, 28.0             # patch, mm
    pitch, rib = 7.45, 4.4
    lean = math.tan(math.radians(31))
    top = 18
    mono = "font-family: 'IBM Plex Mono', ui-monospace, monospace; font-size: 10px; fill: #5F5A52"
    rnd = random.Random(1340)
    def panel(x0, drifting, title):
        out = ['<svg x="%d" y="%d" width="%d" height="%d" viewBox="0 0 %.1f %.1f" overflow="hidden">' % (x0, top, PW * k_mm, PH * k_mm, PW * k_mm, PH * k_mm),
               '<rect width="100%" height="100%" fill="#FFFFFF"/>']
        for n in range(-6, 9):
            ph = [rnd.uniform(0, 6.28) for _ in range(4)]
            def ramp(z, a, b):
                if not drifting:
                    return 0.9
                return 1.8 + 0.78 * math.sin(2 * math.pi * z / 22 + a) + 0.14 * math.sin(2 * math.pi * z / 13 + b)
            for k, fill in ((0, '#D9D4CC'), (1, '#9A938A'), (2, '#262422')):
                left, right = [], []
                for i in range(0, int(PH * 4) + 1):
                    z = i / 4
                    c = n * pitch + z * lean
                    l = c - rib / 2 + ramp(z, ph[0], ph[1]) * k / 2
                    r = c + rib / 2 - ramp(z, ph[2], ph[3]) * k / 2
                    y = (PH - z) * k_mm
                    if r <= l:
                        l = r = (l + r) / 2
                    left.append((l * k_mm, y)); right.append((r * k_mm, y))
                pts = left + right[::-1]
                out.append('<path d="M%s Z" fill="%s"/>' % (' L'.join('%.1f %.1f' % p for p in pts), fill))
        out.append('</svg>')
        out.append('<text x="%d" y="12" style="%s">%s</text>' % (x0 + (int(PW * k_mm) if LANG == 'he' else 0), mono, title))
        return ''.join(out)
    g = ['<svg%s viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="A patch of the shade before and after: on the left every rib edge steps down by the same amount; on the right each edge softens by a different, drifting amount" style="display: block; background: #FFFFFF">' % (' direction="rtl"' if LANG == 'he' else '', w, h, w, h)]
    g.append(panel(0, False, L('before: fixed 45° ends')))
    g.append(panel(int(round(PW * k_mm + gap)), True, L('after: ramps that drift')))
    g.append('<text x="%d" y="%d" style="%s">%s</text>' % (w if LANG == 'he' else 0, h - 4, mono, L('30 × 28mm, seen from outside · inner, middle, outer line')))
    g.append('</svg>')
    return ''.join(g)

page('Parametric objects · moiré lampshade ramps',
    '<div style="flex: 1; min-height: 0; display: flex; align-items: center; justify-content: center">'
    '<div style="display: flex; gap: 48px; align-items: center">'
    '<div style="width: 300px; display: flex; flex-direction: column; gap: 14px">'
    + 
    tape('06C · MOIRÉ LAMPSHADE') + h2('Ramps that drift, by rule')
    + ol(['Each stripe and rib is up to three lines deep. At its end every line stops a little short of the one beneath, so the end steps down as a ramp',
          'The first test rings used fixed 45° ends, one line width shorter per line. They read as hard steps',
          'So I coded the variance, with Claude: each ramp’s length follows smooth seeded noise, 0.8–2.8mm, swinging about every 22mm of height and changing at most 0.1mm per layer',
          'One rule keeps neighbours apart: two ramps facing each other across a gap may meet at the skin, never overlap. Where they would, both shorten by the same factor. Across the shade that touches 6.2% of the stripe gaps and 0.6% of the rib gaps'])
    + '</div>' + colm(fig('def79423fb1848af9efe17d5ccc200fd' if LANG == 'he' else 'f712aac31186eeb399091e7121f393c0', 'One layer of the outer part from above: the first tests’ 45° rib ends against the soft ramps, with the no-overlap rule worked through', 460, 213,
             'One layer from above: fixed 45° ends, then soft ramps and the rule'),
         '<figure style="margin: 0; display: flex; flex-direction: column; gap: 8px; width: 460px; max-width: 100%">' + ramp_chart()
         + '<figcaption style="%s">%s</figcaption></figure>' % (CAPS, L('The total effect, before and after · illustrative, drawn to the generator’s dimensions, range, and drift')),
         gap=22)
    + '</div></div>', '17', foot='studio@yardenamir.com · +972 52-425-1299 · @yardenamirstudio')

if LANG == 'he':
    import hebrew_pdf
    hebrew_pdf.T.update(param_he.COVER)
    hebrew_pdf.ALT.update(param_he.COVER)
    cover, miss = hebrew_pdf.hebrew(open(os.path.join(OUT, 'Parametric01.dc.html')).read(), 1)
    cover = cover.replace('Code as a<br>craft tool', 'קוד<br>ככלי מלאכה')
    open(os.path.join(OUT, 'ParametricHe01.dc.html'), 'w').write(cover)
    print('cover untranslated:', miss)
for n, (title, html) in enumerate(pages, start=2):
    if LANG == 'he':
        html, miss = hebrew_pdf.hebrew(html, n)
        open(os.path.join(OUT, 'ParametricHe%02d.dc.html' % n), 'w').write(html)
    else:
        open(os.path.join(OUT, 'Parametric%02d.dc.html' % n), 'w').write(html)
print(len(pages), 'pages')
if MISSING:
    print('no Hebrew for:', sorted(set(MISSING)))
