import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import Dessin, pol, racines, D
P = {
 'algue': dict(bg='#FAFBF9', bg2='#E5EDE9', line='#3F5E6E', soft='#3F5E6E', dots=['#5E8F4E','#8DBF6A','#F08A6C','#5E8F4E','#B5A04A','#8DBF6A'], frame='#D2DDDA'),
 'laminaire': dict(bg='#FAFBF9', bg2='#E3ECE4', line='#4C6B3C', soft='#4C6B3C', dots=['#4A6478','#F08A6C','#C9A64A','#4A6478','#9CC3D5','#F08A6C'], frame='#D3DDD3'),
 'ulve': dict(bg='#FAFBF9', bg2='#E5EEEC', line='#4A6478', soft='#4A6478', dots=['#4FAE5E','#A6DC8A','#4A6478','#4FAE5E','#E7B84A','#A6DC8A'], frame='#D5DEE3'),
}
def add(p, v): return (p[0] + v[0], p[1] + v[1])

def stjacques(th):
  d = Dessin(th, 4); H = (300, 468)
  n = 15
  angs = [math.radians(14 + 152 * i / (n - 1)) for i in range(n)]
  R = lambda a: 262 * (1 - .06 * abs(math.cos(a)))
  rows = {}
  for i, a in enumerate(angs):
    p0 = pol(H, 34, a, 1, .97); tip = pol(H, R(a), a, 1, .97)
    d.ligne(p0, tip, 6.5 if i % 2 == 0 else 4.2, 0)
    for rr in (.5, .78): rows.setdefault(rr, []).append(pol(H, R(a) * rr, a, 1, .97))
    d.noeud(tip, 10 if i % 2 == 0 else 7, d.r.choice(th['dots']) if i % 3 == 1 else None)
  for rr, pts in rows.items():
    for a, b in zip(pts, pts[1:]): d.ligne(a, b, 1.6, -.14)
    for p in pts[::2]: d.noeud(p, 4.2)
  tips = [pol(H, R(a), a, 1, .97) for a in angs]
  for a, b in zip(tips, tips[1:]): d.ligne(a, b, 3.6, -.42)
  for s in (-1, 1):  # oreillettes striées
    c1 = (300 + s * 105, 470); c2 = (300 + s * 92, 418)
    d.ligne(H, c1, 6, 0); d.ligne(c1, c2, 5, 0); d.ligne(c2, (300 + s * 38, 438), 4, 0)
    for k in (1, 2, 3):
      t = k / 4; d.ligne((300 + s * 30, 462 - 8 * t), (300 + s * (30 + 70 * t), 466 - 44 * t), 2, 0)
    d.noeud(c2, 6)
  d.noeud(H, 20, creux=True); return d

def crabe(th):
  d = Dessin(th, 2); C = (300, 330)
  pts = []
  for i in range(36):
    a = i / 36 * 2 * math.pi
    rx, ry = 150, 96
    k = 1 + (.07 * max(0, math.sin(10 * a)) if math.sin(a) < -.2 else 0)
    pts.append((C[0] + rx * math.cos(a) * k, C[1] + ry * math.sin(a) * k * (1.05 if math.sin(a) > 0 else .92)))
  for i in range(36): d.ligne(pts[i], pts[(i + 1) % 36], 5.5, 0)
  for i in range(36):
    if math.sin(i / 36 * 2 * math.pi) < -.35 and i % 2 == 0: d.noeud(pts[i], 5)
  # régions de la carapace (petit arbre interne)
  for q in ((-62, -18), (62, -18), (0, 42), (-40, 40), (40, 40)):
    e = add(C, q); d.ligne(C, e, 2.6, .2); d.noeud(e, 5.5)
  # yeux
  for s in (-1, 1):
    b = (300 + s * 24, 238); e = (300 + s * 34, 214); d.ligne(b, e, 5, 0); d.noeud(e, 9, th['dots'][2])
  # pinces
  for s in (-1, 1):
    sh = (300 + s * 118, 262); el = (300 + s * 178, 236)
    d.ligne(sh, el, 11, .08 * s); d.noeud(el, 7)
    wr = (300 + s * 190, 196)
    d.ligne(el, wr, 12, -.1 * s)
    palm = (300 + s * 196, 150)
    for off in (-9, 0, 9): d.ligne((wr[0] + off, wr[1]), (palm[0] + off * .8, palm[1]), 7, .06 * s)
    f1 = (300 + s * 168, 92); f2 = (300 + s * 236, 100)
    d.ligne((palm[0] - s * 8, palm[1]), f1, 10, .28 * s); d.ligne((palm[0] + s * 8, palm[1]), f2, 9, -.3 * s)
    d.noeud(f1, 11, th['dots'][0]); d.noeud(f2, 9)
    for t2 in (.4, .7): d.noeud(((palm[0] + f1[0]) / 2 + s * 6 * t2, palm[1] + (f1[1] - palm[1]) * t2), 3.6)
  # pattes marcheuses : trois segments, repliées vers l'arrière
  for s in (-1, 1):
    for k in range(4):
      a = math.radians(-4 + k * 21)
      p0 = (C[0] + s * 146 * math.cos(a), C[1] + 92 * math.sin(a))
      kn = add(p0, (s * (62 - k * 3), -26 + k * 8))
      mi = add(kn, (s * (30 - k * 2), 34 + k * 4))
      ft = add(mi, (s * (6 - k * 4), 30 + k * 2))
      w = 9.5 - k * .8
      d.ligne(p0, kn, w, -.1 * s); d.ligne(kn, mi, w * .8, .1 * s); d.ligne(mi, ft, w * .55, 0)
      d.noeud(kn, 6); d.noeud(mi, 4.5); d.noeud(ft, 8, th['dots'][k % 2] if k % 2 == 0 else None)
  d.noeud(C, 22, creux=True); return d

def bigorneau(th):
  d = Dessin(th, 6); C = (292, 300)
  tours = 2.7; N = 120
  r = lambda th_: 12 + 30 * th_ / math.pi
  pt = lambda th_: (C[0] + r(th_) * math.cos(th_), C[1] - r(th_) * .92 * math.sin(th_))
  pts = [pt(k / N * tours * 2 * math.pi) for k in range(N + 1)]
  for k in range(N):
    d.ligne(pts[k], pts[k + 1], 2.5 + 10 * (k / N) ** 1.3, 0)
  # côtes rayonnantes entre deux tours
  for k in range(int(N * .38), N, 4):
    th_ = k / N * tours * 2 * math.pi
    a = pts[k]; b = pt(th_ - 2 * math.pi)
    d.ligne(b, a, 1.8, 0)
    if k % 8 == 0: d.noeud(a, 5 if k < N - 10 else 7, d.r.choice(th['dots']) if k % 24 == 0 else None)
  # ouverture au bout du dernier tour
  end = pts[-1]; th_ = tours * 2 * math.pi
  inner = pt(th_ - 2 * math.pi)
  m = ((end[0] + inner[0]) / 2, (end[1] + inner[1]) / 2)
  for s in (-1, 1):
    e = (m[0] + s * 18, m[1] + 64); d.ligne(end if s > 0 else inner, e, 6, .25 * s)
  low = (m[0], m[1] + 70); d.ligne((m[0] - 18, m[1] + 64), (m[0] + 18, m[1] + 64), 6, -.6)
  d.noeud(end, 10, th['dots'][0])
  d.noeud((m[0], m[1] + 38), 16, creux=True)
  d.noeud(C, 12, creux=True)
  return d

def etoile(th):
  d = Dessin(th, 3); C = (300, 312)
  ring = [pol(C, 46, math.pi / 2 + i * math.pi / 5) for i in range(10)]
  for i in range(10): d.ligne(ring[i], ring[(i + 1) % 10], 5, .2); d.noeud(ring[i], 5)
  for i in range(5):
    a = math.pi / 2 + i * 2 * math.pi / 5
    base = ring[2 * i]; tip = pol(C, 228, a)
    N = 9; prev = base
    for k in range(1, N + 1):
      t = k / N; p = pol(C, 46 + (228 - 46) * t, a + .05 * math.sin(t * 3))
      d.ligne(prev, p, 12 * (1 - .65 * t) + 2, 0); prev = p
      if k < N:
        for s in (-1, 1):
          q = pol(p, 17 * (1 - .55 * t) + 6, a + s * math.pi / 2)
          d.noeud(q, 4.2 if k % 2 else 3.2)
    for s in (-1, 1):
      e = pol(tip, 34, a + s * .5); d.ligne(tip, e, 3.5, .2 * s); d.noeud(e, 7)
    d.noeud(tip, 11, th['dots'][i % 3])
    for s in (-1, 1):  # bras entre les bras : liens du disque
      d.ligne(ring[2 * i + (1 if s > 0 else -1) if 2 * i - 1 >= 0 or s > 0 else 9], ring[2 * i], 0.1, 0)
  d.noeud(pol(C, 24, math.pi / 2 + math.pi / 5), 6, th['dots'][2])
  d.noeud(C, 20, creux=True); return d

def fucus(th):
  d = Dessin(th, 9)
  base = (300, 520)
  racines(d, base, 5, 30, 4, 1, 1.3)
  st = (300, 455); d.ligne(base, st, 12, .05)
  def rec(p, ang, L, k, w):
    q = (p[0] + L * math.cos(ang), p[1] - L * math.sin(ang))
    d.ligne(p, q, w, .12 * (1 if k % 2 else -1))
    if k < 3:
      m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
      for s in (-1, 1):  # vésicules aérifères par paires
        v = (m[0] + 15 * math.cos(ang + s * math.pi / 2), m[1] - 15 * math.sin(ang + s * math.pi / 2))
        d.noeud(v, 8.5 - k * 1.5, creux=True)
    if k == 4:
      d.noeud(q, 13, d.r.choice(th['dots'])); return
    d.noeud(q, 6)
    for s in (-1, 1): rec(q, ang + s * (.5 - .06 * k), L * .84, k + 1, max(3, w * .76))
  rec(st, math.pi / 2, 92, 0, 12)
  d.noeud(st, 18, creux=True); return d

if __name__ == '__main__':
  os.makedirs(D + '/svg7', exist_ok=True)
  out = {}
  for f in (stjacques, crabe, bigorneau, etoile, fucus): out['e7-' + f.__name__] = f(P['algue'])
  for k in ('laminaire', 'ulve'):
    out[f'e7-stjacques-{k}'] = stjacques(P[k]); out[f'e7-fucus-{k}'] = fucus(P[k])
  for k, dd in out.items():
    open(f'{D}/svg7/{k}.svg', 'w').write(dd.svg().replace('<feGaussianBlur stdDeviation="7"', '<feGaussianBlur stdDeviation="2.5"'))
  print('ok')
