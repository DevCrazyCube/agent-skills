"""Clean a potrace trace of a logo photographed on a sign: keep the corners, make near-straight runs straight,
smooth the curves. Input: potrace GeoJSON (`potrace -b geojson`, y up). Output: one SVG path `d` per input file.

  python3 logo-trace-clean.py --height H colour1.json [colour2.json ...] > paths.json

H is the bitmap height in px (flips y). The thresholds below were tuned on a 2376 px wide sign crop: scale STEP,
STRAIGHT and SIGMA with the width. Check the result 1:1 over the photo; it is a stand-in until the client's file.
"""
import argparse, json, os, sys
import numpy as np

STEP = 3.0          # resample spacing (px at 2376 wide)
K = 7               # neighbour distance for the turn angle (samples)
CORNER = 38         # degrees
STRAIGHT = 11.0     # max deviation from the chord to call a run straight (px)
SIGMA = 9           # smoothing of curved runs (samples)


def resample(ring):
    p = np.asarray(ring, float)
    if np.allclose(p[0], p[-1]): p = p[:-1]
    q = np.vstack([p, p[:1]])
    seg = np.hypot(*np.diff(q, axis=0).T)
    L = np.concatenate([[0], np.cumsum(seg)])
    n = max(12, int(L[-1] / STEP))
    t = np.linspace(0, L[-1], n, endpoint=False)
    x = np.interp(t, L, q[:, 0]); y = np.interp(t, L, q[:, 1])
    return np.stack([x, y], 1)


def turn(p):
    n = len(p); a = np.roll(p, K, 0); b = np.roll(p, -K, 0)
    v1 = p - a; v2 = b - p
    ang = np.degrees(np.arctan2(v1[:, 0] * v2[:, 1] - v1[:, 1] * v2[:, 0], (v1 * v2).sum(1)))
    return np.abs(ang)


def corners(p):
    t = turn(p); n = len(p); idx = []
    for i in range(n):
        if t[i] < CORNER: continue
        win = [t[(i + j) % n] for j in range(-K, K + 1)]
        if t[i] >= max(win): idx.append(i)
    # merge corners closer than K samples
    out = []
    for i in idx:
        if not out or i - out[-1] > K: out.append(i)
    if len(out) > 1 and (out[0] + n - out[-1]) <= K: out.pop()
    return out


def smooth_open(seg, sigma):
    if len(seg) < 5: return seg
    n = len(seg); r = int(3 * sigma); w = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2)
    out = seg.copy()
    for i in range(1, n - 1):
        lo, hi = max(0, i - r), min(n, i + r + 1)
        # shrink the window symmetrically near the fixed ends so ends stay put
        h = min(i - lo, hi - 1 - i); lo, hi = i - h, i + h + 1
        ww = w[r - h:r + h + 1]
        out[i] = (seg[lo:hi] * ww[:, None]).sum(0) / ww.sum()
    return out


def smooth_closed(p, sigma):
    n = len(p); r = int(3 * sigma); w = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2); w /= w.sum()
    out = np.zeros_like(p)
    for j, k in enumerate(range(-r, r + 1)): out += np.roll(p, -k, 0) * w[j]
    return out


def dev(seg):
    a, b = seg[0], seg[-1]; d = b - a; L = np.hypot(*d)
    if L < 1e-6: return 1e9
    return np.abs((seg[:, 0] - a[0]) * d[1] - (seg[:, 1] - a[1]) * d[0]).max() / L


def clean_ring(ring):
    p = resample(ring); c = corners(p)
    if not c:
        return smooth_closed(p, SIGMA * 1.4)
    n = len(p); pts = []
    for a, b in zip(c, c[1:] + [c[0] + n]):
        seg = np.array([p[i % n] for i in range(a, b + 1)])
        if dev(seg) < STRAIGHT: pts.append(seg[[0]])                 # straight: just its start corner
        else: pts.append(smooth_open(seg, SIGMA)[:-1])
    return np.vstack(pts)


def rdp(p, eps):
    if len(p) < 3: return p
    a, b = p[0], p[-1]; d = b - a; L = np.hypot(*d) or 1e-9
    dist = np.abs((p[:, 0] - a[0]) * d[1] - (p[:, 1] - a[1]) * d[0]) / L
    i = int(dist.argmax())
    if dist[i] > eps: return np.vstack([rdp(p[:i + 1], eps)[:-1], rdp(p[i:], eps)])
    return np.vstack([a, b])


def path(rings, H):
    d = []
    for r in rings:
        q = clean_ring(r)
        h = len(q) // 2
        q = np.vstack([rdp(q[:h + 1], .5)[:-1], rdp(np.vstack([q[h:], q[:1]]), .5)[:-1]])
        q[:, 1] = H - q[:, 1]          # geojson from potrace is y-up
        d.append('M' + ' '.join(f'{x:.1f} {y:.1f}' for x, y in q) + 'Z')
    return ''.join(d)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--height', type=float, required=True, help='bitmap height in px')
    ap.add_argument('geojson', nargs='+')
    a = ap.parse_args()
    out = {}
    for f in a.geojson:
        g = json.load(open(f))
        rings = [ring for feat in g['features'] for ring in feat['geometry']['coordinates']]
        out[os.path.splitext(os.path.basename(f))[0]] = path(rings, a.height)
    json.dump(out, sys.stdout)
    print({k: len(v) for k, v in out.items()}, file=sys.stderr)
