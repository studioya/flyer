#!/usr/bin/env python3
"""Clean a studio photo's near-white backdrop to pure #FFFFFF so it floats on a white page (design
system: page ground with pack shots). Two modes:

- object (default), for objects that differ from the backdrop (tiles, terracotta, tile walls): pale,
  neutral pixels connected to the photo's border are the backdrop; they go white, feathered, while the
  object and its soft contact shadow keep their tones. Small specks of dust on the backdrop go too.
- gentle, for white porcelain and paper, which are as pale as the backdrop: only tones within a few
  shades of the backdrop's own colour are lifted to white, so the object's body and rim are untouched.

Usage: clean_backdrop.py [object|gentle] in.jpg out.jpg
"""
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage


def soft(m, r):
    return np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(float) / 255


def clean(mode, src, dst):
    a = np.asarray(Image.open(src).convert('RGB')).astype(float)
    lum, sat = a.mean(2), a.max(2) - a.min(2)
    border = np.concatenate([a[:4].reshape(-1, 3), a[-4:].reshape(-1, 3), a[:, :4].reshape(-1, 3), a[:, -4:].reshape(-1, 3)])
    bl = np.median(border.mean(1))
    if mode == 'gentle':
        w = np.clip((lum - (bl - 7)) / 7, 0, 1) * (sat < 20)
        w = soft(w > 0, 1) * np.clip((lum - (bl - 7)) / 7, 0, 1)
        specks = np.zeros_like(lum, bool)
    else:
        cand = ndimage.binary_opening((lum > 200) & (sat < 28), iterations=2)
        lab, _ = ndimage.label(cand)
        edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
        back = np.isin(lab, list(edge))
        w = soft(back, 3) * np.clip((lum - 205) / 40, 0, 1)
        # specks: small islands of not-backdrop wholly surrounded by backdrop
        isl, n = ndimage.label(~back)
        sizes = ndimage.sum(np.ones_like(isl), isl, range(1, n + 1))
        touch = set(np.unique(np.concatenate([isl[0], isl[-1], isl[:, 0], isl[:, -1]])))
        limit = 0.0006 * back.size
        specks = np.isin(isl, [i + 1 for i, s in enumerate(sizes) if s < limit and (i + 1) not in touch])
        specks = ndimage.binary_dilation(specks, iterations=3)
        w = np.maximum(w, soft(specks, 2))
    out = a + (255 - a) * w[..., None]
    Image.fromarray(np.clip(out, 0, 255).astype('uint8')).save(dst, quality=93)
    return int(specks.sum())


if __name__ == '__main__':
    print(clean(sys.argv[1], sys.argv[2], sys.argv[3]))
