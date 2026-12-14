import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import Dessin, pol, branche, eventail, D
P = {
 'cire': dict(bg='#F5EEDB', bg2='#EADFBF', line='#1F3A5C', soft='#1F3A5C', dots=['#F2C230','#E8A21E','#1F3A5C','#F2C230','#FFFFFF','#E8A21E'], frame='#D9CBA0'),
 'ecume': dict(bg='#FAFBF9', bg2='#E6EDF0', line='#4A6478', soft='#4A6478', dots=['#F08A6C','#F6B09A','#4A6478','#F08A6C','#9CC3D5','#F08A6C'], frame='#D5DEE3'),
 'vase': dict(bg='#DEDBD3', bg2='#CCC8BD', line='#5A4A2E', soft='#5A4A2E', dots=['#4FA392','#A8D5C8','#5A4A2E','#4FA392','#8A9A5B','#A8D5C8'], frame='#BDB7AA'),
}
def stjacques(th):
  d = Dessin(th, 4); c = (300, 455)
  eventail(d, c, math.radians(162), math.radians(18), [0, 95, 175, 235, 282], 5, 14, 1.0, 1.08, couleurs=True)
  tips = sorted([n[0] for n in d.nodes if n[1] == 10], key=lambda p: p[0])
  for a, b in zip(tips, tips[1:]): d.ligne(a, b, 4, -.28)
  # oreillettes
  for s in (-1, 1):
    e = (300 + s * 62, 478); d.ligne(c, e, 8, 0); d.ligne(e, (300 + s * 62, 440), 6, 0); d.noeud((300 + s * 62, 440), 7)
  d.noeud(c, 20, creux=True); return d
def crabe(th):
  d = Dessin(th, 2); c = (300, 330)
  pts = [(c[0] + 125 * math.cos(a), c[1] + 80 * math.sin(a)) for a in [i * math.pi / 6 for i in range(12)]]
  for i in range(12): d.ligne(pts[i], pts[(i + 1) % 12], 6, .1); d.noeud(pts[i], 6)
  for i in (0, 3, 6, 9): d.ligne(c, pts[i], 3.5, 0)
  for s in (-1, 1):
    for k, a in enumerate((-.15, .25, .65, 1.0)):
      p = (c[0] + s * 120 * math.cos(a * .8), c[1] + 70 * math.sin(a * .9) + 10)
      j = (p[0] + s * 70, p[1] + 10 + k * 18)
      e = (j[0] + s * 30, j[1] + 55)
      d.ligne(p, j, 7, -.15 * s); d.ligne(j, e, 5, .1 * s); d.noeud(j, 6); d.noeud(e, 9, th['dots'][k % 2])
    b = (300 + s * 95, 260); m = (300 + s * 150, 175)
    d.ligne(b, m, 10, .2 * s); d.noeud(m, 8)
    for s2, L in ((-1, 70), (1, 55)):
      a = math.pi / 2 + s * .55 + s2 * .38
      e = (m[0] + L * math.cos(a), m[1] - L * math.sin(a)); d.ligne(m, e, 6, .3 * s2); d.noeud(e, 12, th['dots'][0] if s2 > 0 else None)
    ey = (300 + s * 30, 225); d.ligne((300 + s * 25, 258), ey, 4, 0); d.noeud(ey, 9, th['dots'][2])
  d.noeud(c, 26, creux=True); return d
def bigorneau(th):
  d = Dessin(th, 6); c = (305, 300)
  prev = None; k = 0
  for i in range(70):
    th_ = i / 69 * 2.6 * 2 * math.pi
    r = 14 + 32 * th_ / math.pi
    p = (c[0] + r * math.cos(th_), c[1] - r * .9 * math.sin(th_))
    if prev: d.ligne(prev, p, 3 + 11 * i / 69, 0)
    if i % 6 == 5 and i > 10:
      a = th_; e = (p[0] + 34 * math.cos(a), p[1] - 34 * math.sin(a))
      d.ligne(p, e, 3, 0); d.noeud(e, 9, d.r.choice(th['dots']) if k % 2 else None); k += 1
    prev = p
  d.noeud(prev, 14, th['dots'][0])
  d.noeud(c, 18, creux=True); return d
def etoile(th):
  d = Dessin(th, 3); c = (300, 310)
  for i in range(5):
    a = math.pi / 2 + i * 2 * math.pi / 5
    m = pol(c, 135, a); d.ligne(c, m, 13, .06); d.noeud(m, 8)
    for t in (.4, .7):
      q = pol(c, 135 * t, a)
      for s in (-1, 1): e = pol(q, 30, a + s * 1.2); d.ligne(q, e, 3, 0); d.noeud(e, 6)
    for s in (-1, 1):
      e = pol(m, 80, a + s * .33); d.ligne(m, e, 7, .1 * s); d.noeud(e, 12, th['dots'][i % 2] if s > 0 else None)
  d.noeud(c, 24, creux=True); return d
def laisse(th):
  d = Dessin(th, 8)
  wave = [(60 + i * 30, 215 + 28 * math.sin(i * .75)) for i in range(17)]
  for a, b in zip(wave, wave[1:]): d.ligne(a, b, 8, .15)
  for i in range(0, 17, 4):
    d.noeud(wave[i], 7)
  sable = [(70 + i * 46, 330 + 8 * math.sin(i * 1.3)) for i in range(11)]
  for a, b in zip(sable, sable[1:]): d.ligne(a, b, 5, .12)
  for x, prof, kind in ((150, 430, 'c'), (300, 470, 'creux'), (450, 420, 'c'), (225, 400, 'p'), (380, 395, 'p')):
    top = (x, 330)
    m = (x, (330 + prof) / 2); d.ligne(top, m, 4, .2)
    e = (x + 10, prof); d.ligne(m, e, 4, -.2)
    if kind == 'creux': d.noeud(e, 20, creux=True)
    else: d.noeud(e, 14 if kind == 'c' else 9, d.r.choice(th['dots']))
  return d
if __name__ == '__main__':
  os.makedirs(D + '/svg6', exist_ok=True)
  out = {'estran-stjacques': stjacques(P['cire']), 'estran-crabe': crabe(P['cire']), 'estran-bigorneau': bigorneau(P['cire']),
         'estran-etoile': etoile(P['cire']), 'estran-laisse': laisse(P['cire']),
         'estran-stjacques-ecume': stjacques(P['ecume']), 'estran-stjacques-vase': stjacques(P['vase'])}
  for k, dd in out.items():
    open(f'{D}/svg6/{k}.svg', 'w').write(dd.svg().replace('<feGaussianBlur stdDeviation="7"', '<feGaussianBlur stdDeviation="3"'))
  print('ok')
