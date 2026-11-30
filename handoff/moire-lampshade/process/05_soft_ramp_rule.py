# From lampshade_gen.py: every rib or stripe end gets its own ramp length (ramp_len, smooth seeded noise, 0.8–2.8mm),
# then this rule shortens any pair of ramps that would overlap. Angles are in radians; r_ref turns mm into angle.
def soft_runs(rr, z, r_ref, part):
    """Runs -> (s, e, Ls, Le), ramp lengths as angles. Each ramp is centred on its run end, so half of
    it lies outside the run. Rule: ramps never overlap. Two ramps facing each other across a gap may
    at most meet at the skin ((Le_i + Ls_i+1)/2 <= gap), and the two ends of one run may at most meet
    at its crest. Where they would overlap both are shortened by the same factor."""
    if not rr:
        return []
    S = np.array([q[0] for q in rr]); E = np.array([q[1] for q in rr])
    if len(rr) == 1 and E[0] - S[0] >= TAU - 1e-9:
        return [(S[0], E[0], 0.0, 0.0)]
    Ls = ramp_len(S, z, part) / r_ref
    Le = ramp_len(E, z, part) / r_ref
    run = E - S
    k = np.minimum(1.0, 2 * run / (Ls + Le)); Ls *= k; Le *= k
    gap = (np.roll(S, -1) - E) % TAU if len(rr) > 1 else TAU - run
    k = np.minimum(1.0, 2 * gap / (Le + np.roll(Ls, -1)))
    Le *= k; Ls *= np.roll(k, 1)
    return list(zip(S, E, Ls, Le))
