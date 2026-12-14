import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import Dessin, pol, branche, racines, D

P = {
 # Avis (oiseaux)
 'avis-ivoire': dict(bg='#FBF7EC', bg2='#F2E6C6', line='#B08326', soft='#B08326', dots=['#1E1B16','#E0B23C','#1E1B16','#F2C94C','#B08326','#1E1B16'], frame='#E3D09C'),
 'avis-nuit': dict(bg='#14120E', bg2='#25201A', line='#E6B94E', soft='#E6B94E', dots=['#FFFFFF','#F7E3A0','#E6B94E','#FFFFFF','#F2C94C','#FFFFFF'], frame='#4A3E22'),
 'avis-blanc': dict(bg='#FFFFFF', bg2='#F5F2EA', line='#1F1D1A', soft='#1F1D1A', dots=['#F2C230','#F2C230','#E0A81E','#F2C230','#1F1D1A','#F2C230'], frame='#DCD6C8'),
 'avis-miel': dict(bg='#F6ECD2', bg2='#EBD8A6', line='#3A3F45', soft='#3A3F45', dots=['#D9951E','#F2C230','#3A3F45','#B8892B','#FFFFFF','#D9951E'], frame='#D9C28A'),
 # mammifères
 'ramure': dict(bg='#F6EFE4', bg2='#E9D9C0', line='#7A4E2C', soft='#7A4E2C', dots=['#C4823C','#2E2620','#D9A066','#C4823C','#2E2620','#8A9A5B'], frame='#DCC6A4'),
 'empreinte': dict(bg='#1A1C22', bg2='#272A33', line='#E8A04A', soft='#E8A04A', dots=['#F4E4C8','#E8A04A','#FFFFFF','#C9783A','#F4E4C8','#FFFFFF'], frame='#3E4250'),
 'taniere': dict(bg='#2A2420', bg2='#3A312A', line='#D9B48A', soft='#D9B48A', dots=['#8FAF5A','#C9783A','#F1DDBE','#8FAF5A','#D9B48A','#C9783A'], frame='#5A4A3C'),
 # reptiles
 'lezarde': dict(bg='#F4EEDC', bg2='#E6DCBE', line='#4F6E2E', soft='#4F6E2E', dots=['#C4652F','#E0A83C','#4F6E2E','#C4652F','#8AA84A','#E0A83C'], frame='#D6C99E'),
 'ecaille': dict(bg='#0F1A16', bg2='#18291F', line='#4FC38A', soft='#4FC38A', dots=['#F2D04A','#FF8A5C','#A8EFC8','#F2D04A','#4FC38A','#FFFFFF'], frame='#2C4A3A'),
 'rocaille': dict(bg='#EDE8DE', bg2='#DED6C4', line='#6E5E3E', soft='#6E5E3E', dots=['#8A9A3A','#C98A2E','#6E5E3E','#8A9A3A','#C98A2E','#4E5E2A'], frame='#CFC4AA'),
}

def quad(a, c, b, t):
  return ((1-t)**2*a[0]+2*(1-t)*t*c[0]+t*t*b[0], (1-t)**2*a[1]+2*(1-t)*t*c[1]+t*t*b[1])

def plume(th, courbe=False, seed=3):
  d = Dessin(th, seed)
  a, b = (215, 525), (410, 80)
  c = (230, 250) if courbe else (300, 300)
  N = 11
  prev = a
  for i in range(1, N + 1):
    t = i / N; p = quad(a, c, b, t)
    d.ligne(prev, p, 12 * (1 - .55 * t) + 2, 0); prev = p
  # barbes
  for i in range(2, 22):
    t = .12 + .84 * i / 22
    p = quad(a, c, b, t); q = quad(a, c, b, min(1, t + .01))
    ang = math.atan2(-(q[1] - p[1]), q[0] - p[0])
    L = 150 * math.sin(math.pi * min(1, (t - .1) / .9)) ** .7 * (1.05 if courbe else 1)
    for s in (-1, 1):
      if courbe and s > 0: L2 = L * .78
      else: L2 = L
      a2 = ang + s * (1.05 - .35 * t)
      e = (p[0] + L2 * math.cos(a2), p[1] - L2 * math.sin(a2))
      d.ligne(p, e, 3.2, .1 * s)
      if i % 2 == 0:
        # petite fourche au bout (barbules)
        for s2 in (-1, 1):
          f = (e[0] + 26 * math.cos(a2 + s2 * .35 + s * .25), e[1] - 26 * math.sin(a2 + s2 * .35 + s * .25))
          d.ligne(e, f, 2.2, 0)
          d.noeud(f, 7.5, d.r.choice(th['dots']) if d.r.random() < .5 else None)
      else:
        d.noeud(e, 6.5)
  # duvet à la base
  for s in (-1, 1):
    for k in range(2):
      p = quad(a, c, b, .1 + k * .04)
      e = (p[0] + s * 55, p[1] - 20 - k * 12)
      d.ligne(p, e, 2.4, .35 * s); d.noeud(e, 5.5)
  d.noeud(a, 17, creux=True)
  return d

def ramure(th):
  d = Dessin(th, 7); c = (300, 430)
  for s in (-1, 1):
    p0 = (300 + s * 28, 410)
    pts = [p0]
    for k in range(1, 6):
      t = k / 5
      pts.append((300 + s * (40 + 140 * math.sin(t * 1.3)), 410 - 290 * t))
    for k in range(5):
      d.ligne(pts[k], pts[k + 1], 15 * (1 - .13 * k), .08 * s)
    for k, (L, ang) in enumerate([(85, .25), (95, .55), (80, .8), (70, 1.0)]):
      p = pts[k + 1]
      a2 = math.pi / 2 - s * (-.35 + ang * .4) + s * .45
      e = (p[0] - s * L * .35, p[1] - L)
      d.ligne(p, e, 8 - k, -.1 * s)
      d.noeud(e, 11, d.r.choice(th['dots']) if k % 2 else None)
      d.noeud(p, 7)
    tip = pts[-1]
    for s2 in (-1, 1):
      e = (tip[0] + s2 * 32, tip[1] - 38)
      d.ligne(tip, e, 6, 0); d.noeud(e, 11, th['dots'][0])
  d.ligne((300, 430), (300, 520), 12)
  racines(d, (300, 520), 3, 38, 5, 1, 1.2)
  d.noeud(c, 22, creux=True)
  return d

def empreinte(th):
  d = Dessin(th, 5); c = (300, 395)
  # coussinet trilobé : contour de nœuds + rayons
  pts = []
  for k in range(12):
    a = k / 12 * 2 * math.pi
    r = 92 * (1 + .14 * math.cos(3 * a - math.pi / 2))
    pts.append((c[0] + r * math.cos(a), c[1] + r * .72 * math.sin(a)))
  for k in range(12):
    d.ligne(pts[k], pts[(k + 1) % 12], 7, .12)
    d.noeud(pts[k], 7)
  for k in range(0, 12, 3):
    d.ligne(c, pts[k], 4, 0)
  # quatre doigts : nœud + griffe
  for i, a in enumerate((2.5, 1.88, 1.26, .64)):
    p = pol(c, 130, a, 1, .9); q = pol(c, 190, a, 1, .9)
    d.ligne(p, q, 9, .1 * (1 if a > 1.57 else -1))
    d.noeud(q, 26, creux=True)
    g = pol(q, 52, a); d.ligne(q, g, 4, 0); d.noeud(g, 9, d.r.choice(th['dots']))
    d.noeud(p, 7)
  d.noeud(c, 20, creux=True)
  return d

def taniere(th):
  d = Dessin(th, 9)
  d.ligne((70, 200), (530, 200), 6, 0)
  # touffes d'herbe
  for x in (120, 200, 400, 480):
    for s in (-1, 0, 1):
      e = (x + s * 16, 150 - abs(s) * 8); d.ligne((x, 200), e, 3, 0); d.noeud(e, 6, th['dots'][0] if s == 0 else None)
  # galeries
  entree = (300, 200)
  ch = (300, 330)
  d.ligne(entree, ch, 14, .25)
  for s in (-1, 1):
    m = (300 + s * 130, 400)
    d.ligne(ch, m, 10, .2 * s)
    for k, (dx, dy) in enumerate(((60, -40), (40, 80), (-20, 90))):
      e = (m[0] + s * dx, m[1] + dy)
      d.ligne(m, e, 6, .2 * s); d.noeud(e, 14 if k == 1 else 10, d.r.choice(th['dots']) if k != 1 else None, creux=(k == 1))
    d.noeud(m, 8)
  e = (300, 470); d.ligne(ch, e, 9, 0); d.noeud(e, 12, th['dots'][1])
  d.noeud(ch, 24, creux=True)
  return d

def lezarde(th):
  d = Dessin(th, 4)
  # colonne en S : tête en haut, queue en bas qui s'enroule
  pts = []
  for i in range(17):
    t = i / 16
    x = 300 + 70 * math.sin(t * 5.2 - .3) * (.4 + t)
    y = 95 + 420 * t
    pts.append((x, y))
  for i in range(16):
    d.ligne(pts[i], pts[i + 1], 15 * (1 - .8 * i / 16) + 2, 0)
  head = pts[0]
  # tête
  for s in (-1, 1):
    e = (head[0] + s * 22, head[1] - 34); d.ligne(head, e, 6, 0); d.noeud(e, 8)
  # pattes
  for idx, s0 in ((3, 1), (8, 1)):
    p = pts[idx]
    for s in (-1, 1):
      k = (p[0] + s * 95, p[1] + (-35 if idx == 3 else 25))
      d.ligne(p, k, 9, .2 * s)
      for j in range(3):
        a = (math.pi if s < 0 else 0) + (j - 1) * .55 * (-s) + (.5 if idx == 3 else -.5) * (-s)
        e = (k[0] + 40 * math.cos(a), k[1] - 40 * math.sin(a))
        d.ligne(k, e, 3.5, 0); d.noeud(e, 9, d.r.choice(th['dots']) if j == 1 else None)
      d.noeud(k, 7)
  for i in (5, 10, 13):
    d.noeud(pts[i], 7, th['dots'][0])
  d.noeud(pts[-1], 9, th['dots'][1])
  d.noeud(head, 20, creux=True)
  return d

def ecaille(th):
  d = Dessin(th, 6)
  pts = []
  for i in range(25):
    t = i / 24
    x = 300 + 150 * math.sin(t * 2 * math.pi * 1.15 + .4) * (1 - .25 * t)
    y = 110 + 400 * t
    pts.append((x, y))
  for i in range(24):
    d.ligne(pts[i], pts[i + 1], 16 * (1 - .75 * i / 24) + 3, 0)
  for i in range(2, 23, 2):
    p, q = pts[i], pts[i + 1]
    ang = math.atan2(-(q[1] - p[1]), q[0] - p[0])
    for s in (-1, 1):
      e = (p[0] + 34 * math.cos(ang + s * 1.2), p[1] - 34 * math.sin(ang + s * 1.2))
      d.ligne(p, e, 3, 0); d.noeud(e, 7.5, d.r.choice(th['dots']) if d.r.random() < .5 else None)
  head = pts[0]
  e = (head[0] - 50, head[1] - 20); d.ligne(head, e, 3, 0)
  for s in (-1, 1):
    f = (e[0] - 22, e[1] + s * 14); d.ligne(e, f, 2.4, 0)
  d.noeud(head, 20, creux=True)
  return d

def rocaille(th):
  d = Dessin(th, 8); c = (300, 300)
  # carapace : écailles en hexagones reliées par des nœuds
  R = 62
  cells = [(0, 0)] + [(R * 1.7 * math.cos(a), R * 1.7 * math.sin(a) * .85) for a in [i * math.pi / 3 + math.pi / 6 for i in range(6)]]
  for cx, cy in cells:
    pts = [(c[0] + cx + R * math.cos(a), c[1] + cy + R * .85 * math.sin(a)) for a in [i * math.pi / 3 for i in range(6)]]
    for i in range(6):
      d.ligne(pts[i], pts[(i + 1) % 6], 6, 0)
    for p in pts: d.noeud(p, 6.5)
    if (cx, cy) != (0, 0): d.noeud((c[0] + cx, c[1] + cy), 10, d.r.choice(th['dots']))
  # tête, pattes, queue
  for a, L, w in ((math.pi / 2, 95, 12), (2.4, 80, 10), (.74, 80, 10), (-2.4, 80, 10), (-.74, 80, 10), (-math.pi / 2, 70, 6)):
    p = pol(c, 150 if abs(a) > 1.5 else 168, a, 1, .85); e = pol(c, 150 + L, a, 1, .85)
    d.ligne(p, e, w, 0)
    d.noeud(e, 16 if a == math.pi / 2 else 10, None if a == math.pi / 2 else th['dots'][0], creux=(a == math.pi / 2))
  d.noeud(c, 20, creux=True)
  return d

if __name__ == '__main__':
  os.makedirs(D + '/svg4', exist_ok=True)
  sortie = {
    'avis-ivoire': plume(P['avis-ivoire']), 'avis-nuit': plume(P['avis-nuit'], True), 'avis-blanc': plume(P['avis-blanc']),
    'avis-miel': plume(P['avis-miel'], True), 'ramure': ramure(P['ramure']), 'empreinte': empreinte(P['empreinte']),
    'taniere': taniere(P['taniere']), 'lezarde': lezarde(P['lezarde']), 'ecaille': ecaille(P['ecaille']), 'rocaille': rocaille(P['rocaille']),
  }
  for k, dd in sortie.items():
    s = dd.svg()
    if P[k]['bg'] > '#C': s = s.replace('<feGaussianBlur stdDeviation="7"', '<feGaussianBlur stdDeviation="3"')
    open(f'{D}/svg4/{k}.svg', 'w').write(s)
  print('ok')
