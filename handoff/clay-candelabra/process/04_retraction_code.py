# Excerpt from clay_slicer.py (my Python slicer for the 3D Potterbot 10 XL), as used for candelabra_v10.
# RETRACT = 2500 E units, WIPE = 10mm; the matching prime is spread over the first 15mm of the next path.

def retract_for(hop):
    """Short hops between nearby tubes get a smaller retract (and prime) than long moves."""
    if hop is None: return RETRACT
    if hop < 20: return RETRACT * 0.5
    if hop < 60: return RETRACT * 0.8
    return RETRACT


def wipe_retract(coords, f, amount=None):
    """Retract `amount` (default RETRACT) while moving along `coords` (over the bead just laid)."""
    amount = RETRACT if amount is None else amount
    pts, d = [state["pos"]], 0.0
    for c in coords:
        step = math.hypot(c[0] - pts[-1][0], c[1] - pts[-1][1])
        if d + step >= WIPE:
            t = (WIPE - d) / step if step else 0
            pts.append((pts[-1][0] + t * (c[0] - pts[-1][0]), pts[-1][1] + t * (c[1] - pts[-1][1]))); break
        pts.append(c); d += step
    total = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])) or 1
    for a, b in zip(pts, pts[1:]):
        seg = math.hypot(b[0] - a[0], b[1] - a[1])
        e = -amount * seg / total
        w(f"G1 X{b[0]:.3f} Y{b[1]:.3f} E{e:.3f} F{f:.0f}")
        state["pos"] = b; state["t"] += max(seg / (f / 60), abs(e) / E_MAX); state["e"] += e

