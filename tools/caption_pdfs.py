#!/usr/bin/env python3
"""Captions and credits for the portfolio pages, per the yarden-design skill: object captions in
Title (year; materials) form with the title in bold italic, and photo credits inside the image's
corner. Each caption names the year and, where useful, what the piece was for.
Usage: caption_pdfs.py <folder holding project/*.dc.html>
"""
import os, sys

SERIF = "font-family: 'EB Garamond', Garamond, 'Times New Roman', serif; font-size: 14px; line-height: 1.35; color: #262422"
MUTED = "font-family: 'IBM Plex Mono', ui-monospace, Menlo, monospace; font-size: 11px; color: #5F5A52"
CREDIT = ('<span style="position: absolute; left: 0; top: 0; background: #FFFFFF; color: #262422; '
          "font-family: 'IBM Plex Mono', ui-monospace, Menlo, monospace; font-size: 10px; line-height: 1; padding: 4px 6px 3px\">%s</span>")
FIGCAP = "<figcaption style=\"font-family: 'IBM Plex Mono', ui-monospace, Menlo, monospace; font-size: 12px; line-height: 1.5; color: #5F5A52\">"
SPANCAP = "<div style=\"display: flex; justify-content: space-between; font-family: 'IBM Plex Mono', ui-monospace, Menlo, monospace; font-size: 12px; color: #5F5A52\"><span>"


def cap(title, rest='', size=''):
    s = '<b><i>%s</i></b>%s' % (title, rest)
    if size: s += ' <span style="%s">· %s</span>' % (MUTED, size)
    return s


EDITS = {
    'Ceramics01': [(SPANCAP + 'Radial tone test</span>', SPANCAP.replace('<span>', '<span style="%s">' % SERIF) + cap('Radial tone test', ', for the Seven Species wall tiles (2023; laser-etched clay)') + '</span>')],
    'Ceramics04': [('border-radius: 0">\n</figure>', 'border-radius: 0"><figcaption style="%s">%s</figcaption>\n</figure>' % (SERIF, cap('Test plate', ', for Plates for Democracy (2023; white earthenware)')))],
    'Ceramics06': [(FIGCAP + 'Young adult operating a soldering iron · 64 × 64cm · SM0.5</figcaption>', '<figcaption style="%s">%s</figcaption>' % (SERIF, cap('Young adult operating a soldering iron', ' (2023; SM0.5 clay)', '64 × 64cm'))),
                   (FIGCAP + 'A woman operating a 3D printer · 64 × 64cm · SM0.2</figcaption>', '<figcaption style="%s">%s</figcaption>' % (SERIF, cap('A woman operating a 3D printer', ' (2023; SM0.2 clay)', '64 × 64cm')))],
    'Ceramics07': [(FIGCAP + 'Soup dish · laser-etched porcelain, cobalt</figcaption>', '<figcaption style="%s">%s</figcaption>' % (SERIF, cap('Soup dish', ' (2023; porcelain &amp; cobalt)'))),
                   (FIGCAP + 'Cups and plate · laser-etched porcelain, cobalt</figcaption>', '<figcaption style="%s">%s</figcaption>' % (SERIF, cap('Cups and plate', ' (2023; porcelain &amp; cobalt)')))],
    'Ceramics08': [(FIGCAP + 'Plate, detail · laser etching on porcelain, unglazed</figcaption>', '<figcaption style="%s">%s</figcaption>' % (SERIF, cap('Plate, detail', ' (2023; unglazed porcelain)'))),
                   (FIGCAP + 'Soup dish, detail · laser etching on porcelain, cobalt</figcaption>', '<figcaption style="%s">%s</figcaption>' % (SERIF, cap('Soup dish, detail', ' (2023; porcelain &amp; cobalt)')))],
    'Ceramics09': [('<figure style="margin: 0; display: flex; flex-direction: column; gap: 8px"><img src="/_blob/d788473d9e195faf778bf7d0788c2fd5"', '<figure style="margin: 0; display: flex; flex-direction: column; gap: 8px; position: relative">' + CREDIT % 'Photo: Dor Kedmi' + '<img src="/_blob/d788473d9e195faf778bf7d0788c2fd5"'),
                   (FIGCAP + 'Bezalel Academy, Jerusalem, 2023 · Photo: Dor Kedmi</figcaption>', '<figcaption style="%s">%s</figcaption>' % (SERIF, cap('The Craft of Crafting', ', MDes graduate show, Bezalel (2023; terracotta, earthenware, &amp; porcelain)'))),
                   ('<figure style="margin: 0; display: flex; flex-direction: column; gap: 8px"><img src="/_blob/461d8b97601c95e4f8017fa87dd9279e"', '<figure style="margin: 0; display: flex; flex-direction: column; gap: 8px; position: relative">' + CREDIT % 'Photo: Dor Kedmi' + '<img src="/_blob/461d8b97601c95e4f8017fa87dd9279e"'),
                   (FIGCAP + 'Photo: Dor Kedmi</figcaption>', '')],
    'Parametric01': [(SPANCAP + 'Terracotta dish, laser-etched parametric pattern</span>', SPANCAP.replace('<span>', '<span style="%s">' % SERIF) + cap('Terracotta dish', ' (2023; laser-etched terracotta)') + '</span>')],
    'Aumbry01': [(SPANCAP + 'Front · three-ply oak, anodised aluminium T-tracks · 102 × 44 × 110cm</span>', SPANCAP.replace('<span>', '<span style="%s">' % SERIF) + cap('Aumbry 2.0, front', ' (2025; three-ply oak &amp; anodised aluminium T-tracks)', '102 × 44 × 110cm') + '</span>')],
}


def column(h):
    # Parametric02: the column photo gets its credit in the corner and an object caption
    old = "<div style=\"font-family: 'IBM Plex Mono', ui-monospace, Menlo, monospace; font-size: 11px; line-height: 1.45; color: #5F5A52\">The column · photo: Dor Kedmi</div>"
    assert h.count(old) == 1
    i = h.index(old); j = h.rfind('<img ', 0, i)
    h = h[:j] + '<div style="position: relative">' + CREDIT % 'Photo: Dor Kedmi' + h[j:h.index('>', j) + 1] + '</div>' + h[h.index('>', j) + 1:]
    return h.replace(old, '<div style="%s">%s</div>' % (SERIF, cap('The column', ', MDes final exhibition (2023; terracotta)')))


if __name__ == '__main__':
    root = sys.argv[1]
    for name, eds in list(EDITS.items()) + [('Parametric02', None)]:
        p = os.path.join(root, 'project', name + '.dc.html'); h = open(p).read()
        if eds is None: h = column(h)
        else:
            for a, b in eds:
                assert h.count(a) == 1, (name, a[:80], h.count(a)); h = h.replace(a, b)
        open(p, 'w').write(h); print('captioned', name)
