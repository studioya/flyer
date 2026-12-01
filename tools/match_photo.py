#!/usr/bin/env python3
"""Match a photo's white balance and exposure to the portfolio PDFs' other photos.
White balance: the brightest 15% of the frame (walls, backdrop) is pulled to a near-neutral grey
with a slight warmth (blue 8 below red), the cast the PDFs' studio photos share.
Exposure: a gamma lift brings the 95th-percentile brightness to 215 and, for dark frames, the median
toward 120, without clipping highlights further. Usage: match_photo.py in.jpg out.jpg"""
import sys
import numpy as np
from PIL import Image

def match(src, dst, p95=215.0, med_floor=120.0):
    a = np.asarray(Image.open(src).convert('RGB')).astype(float) / 255
    l = a.mean(2)
    br = a[l > np.percentile(l, 85)].mean(0)
    L = br.mean()
    target = np.array([L + 4 / 255, L, L - 4 / 255])
    a = np.clip(a * (target / br), 0, 1)
    l = a.mean(2)
    # gamma on all channels so p95 lands on target; extra lift if the median is very dark
    g = np.log(p95 / 255) / np.log(max(np.percentile(l, 95), 1e-3))
    med = np.median(l ** g) * 255
    if med < med_floor:
        g *= np.log(med_floor / 255) / np.log(med / 255) * 0.5 + 0.5
    out = np.clip(a ** g, 0, 1)
    Image.fromarray((out * 255).astype('uint8')).save(dst, quality=92)
    o = out * 255; ol = o.mean(2)
    b2 = o[ol > np.percentile(ol, 85)].mean(0)
    return int(np.median(ol)), int(np.percentile(ol, 95)), int(b2[2] - b2[0])

if __name__ == '__main__':
    print(match(sys.argv[1], sys.argv[2]))
