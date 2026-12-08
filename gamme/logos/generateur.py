import math, random, os, json
D = os.path.dirname(os.path.abspath(__file__))
S = 600

TH = {
  'mycelium': dict(bg='#0C120F', bg2='#16241D', line='#8DF5C0', soft='#8DF5C0', dots=['#8DF5C0', '#46D17D', '#FFB547', '#FF5A3C', '#B9C7C0', '#E6EEE8'], frame='#2E5A45'),
  'sylve': dict(bg='#2C2419', bg2='#3A2F20', line='#E9B07A', soft='#E9B07A', dots=['#B8582A', '#D27A4C', '#6A8F3A', '#9DBF5E', '#F1D9A8', '#E9B07A'], frame='#5C4630'),
  'floreal': dict(bg='#1C362A', bg2='#244636', line='#BFEBD3', soft='#BFEBD3', dots=['#E7799F', '#F2A0BC', '#FFFFFF', '#F7D36B', '#4E9B6E', '#BFEBD3'], frame='#3B6A52'),
  'posidonie': dict(bg='#0E2240', bg2='#163257', line='#79C8F2', soft='#79C8F2', dots=['#FF9A7E', '#FFB8A3', '#79C8F2', '#A9DEF8', '#EDF4FB', '#4FD1C5'], frame='#2B5378'),
}

class Dessin:
  def __init__(s, th, seed=1):
    s.th = th; s.seg = []; s.nodes = []; s.r = random.Random(seed)
  def ligne(s, a, b, w, bend=0.0):
    # courbe quadratique légère
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    dx, dy = b[0] - a[0], b[1] - a[1]
    cx, cy = mx - dy * bend, my + dx * bend
    s.seg.append((a, (cx, cy), b, w))
  def noeud(s, p, r, col=None, creux=False):
    s.nodes.append((p, r, col, creux))
  def svg(s, contours=True):
    t = s.th
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">',
         '<defs><filter id="g" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="7" result="b"/>'
         '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>',
         f'<radialGradient id="f" cx="50%" cy="45%" r="65%"><stop offset="0" stop-color="{t["bg2"]}"/><stop offset="1" stop-color="{t["bg"]}"/></radialGradient>'
         f'<clipPath id="c"><rect x="6" y="6" width="{S-12}" height="{S-12}" rx="130"/></clipPath></defs>',
         f'<rect x="6" y="6" width="{S-12}" height="{S-12}" rx="130" fill="url(#f)" stroke="{t["frame"]}" stroke-width="5"/>']
    if contours:
      o.append('<g clip-path="url(#c)" fill="none" stroke="%s" stroke-opacity=".10" stroke-width="1.6">' % t['line'])
      for k in range(1, 9):
        rr = 40 * k
        pts = []
        for i in range(73):
          a = i / 72 * 2 * math.pi
          d = rr * (1 + .12 * math.sin(3 * a + k) + .06 * math.sin(5 * a - k))
          pts.append(f'{300 + d * math.cos(a):.1f},{290 + d * .82 * math.sin(a):.1f}')
        o.append('<polyline points="%s"/>' % ' '.join(pts))
      o.append('</g>')
    o.append(f'<g filter="url(#g)" fill="none" stroke="{t["line"]}" stroke-linecap="round">')
    for a, c, b, w in s.seg:
      o.append(f'<path d="M{a[0]:.1f},{a[1]:.1f} Q{c[0]:.1f},{c[1]:.1f} {b[0]:.1f},{b[1]:.1f}" stroke-width="{w:.1f}"/>')
    o.append('</g><g filter="url(#g)">')
    for p, r, col, creux in s.nodes:
      if creux:
        o.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="{r*.42:.1f}"/>')
      else:
        o.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{col or t["line"]}"/>')
    o.append('</g></svg>')
    return '\n'.join(o)

def pol(c, r, a, sx=1, sy=1):
  return (c[0] + r * sx * math.cos(a), c[1] - r * sy * math.sin(a))

def eventail(d, c, a0, a1, rs, prof, w0, sx=1, sy=1, base=None, couleurs=True, pas=2, bend=.08):
  """Arbre dichotomique en éventail (comme la carte de l'app) : rs = rayons par profondeur."""
  def rec(a0, a1, k, parent):
    am = (a0 + a1) / 2
    p = pol(c, rs[k], am, sx, sy)
    d.ligne(parent, p, max(2.2, w0 * (.72 ** k)), bend * (1 if am > math.pi / 2 else -1) * (k > 0))
    if k == len(rs) - 1:
      col = d.r.choice(d.th['dots']) if couleurs and d.r.random() < .45 else None
      d.noeud(p, 13 if k < 4 else 10, col)
      return
    d.noeud(p, 7 if k else 0) if k else None
    n = pas
    for i in range(n):
      rec(a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n, k + 1, p)
  rec(a0, a1, 0, base or c)

def branche(d, p, ang, L, prof, w, ecart=.5, red=.72, jit=.18, feuille=None, min_prof=0):
  q = (p[0] + L * math.cos(ang), p[1] - L * math.sin(ang))
  d.ligne(p, q, w, d.r.uniform(-.1, .1))
  if prof == 0:
    col = d.r.choice(d.th['dots']) if d.r.random() < .5 else None
    d.noeud(q, 10, col)
    return
  if prof > 1 and d.r.random() < .3:
    d.noeud(q, 6)
  for s in (-1, 1):
    branche(d, q, ang + s * ecart + d.r.uniform(-jit, jit), L * red * d.r.uniform(.88, 1.08), prof - 1, max(2.2, w * .7), ecart, red, jit)

def racines(d, p, n, L, w, prof=2, ouverture=1.0):
  for i in range(n):
    a = -math.pi / 2 + (i - (n - 1) / 2) * ouverture / max(1, n - 1) * 2
    q = (p[0] + L * math.cos(a), p[1] - L * math.sin(a))
    d.ligne(p, q, w, .1 * (1 if i % 2 else -1))
    if prof > 1:
      for s in (-1, 1):
        a2 = a + s * .35
        r2 = (q[0] + L * .55 * math.cos(a2), q[1] - L * .55 * math.sin(a2))
        d.ligne(q, r2, w * .6, .1 * s)
        d.noeud(r2, 9)
    else:
      d.noeud(q, 9)

# ---------- mycélium ----------
def myc_a():  # champignon : chapeau en éventail + pied + mycélium
  d = Dessin(TH['mycelium'], 3); c = (300, 330)
  eventail(d, c, math.radians(195), math.radians(-15), [0, 70, 125, 170, 205], 5, 15, 1.12, 1.05)
  d.ligne((300, 345), (300, 450), 15)
  racines(d, (300, 450), 4, 62, 7)
  d.noeud(c, 24, creux=True)
  return d
def myc_b():  # chapeau plein (bombé) dessiné par le contour des pointes + lamelles
  d = Dessin(TH['mycelium'], 5); c = (300, 300)
  n = 13
  pts = [pol(c, 200, math.radians(180 - 180 * i / (n - 1)), 1, .72) for i in range(n)]
  for i in range(n - 1): d.ligne(pts[i], pts[i + 1], 7, -.12)
  for i, p in enumerate(pts):
    d.ligne((300, 330), p, 4.5 if i % 2 else 7, .0)
    d.noeud(p, 12, d.r.choice(d.th['dots']) if i % 3 == 0 else None)
  d.ligne((100, 300), (500, 300), 6, 0)
  d.ligne((285, 300), (275, 470), 13, -.06); d.ligne((315, 300), (325, 470), 13, .06)
  racines(d, (300, 470), 5, 50, 6, 1, 1.3)
  d.noeud((300, 330), 18, creux=True)
  return d
def myc_c():  # trio de petits champignons en dichotomie
  d = Dessin(TH['mycelium'], 9)
  for (x, y, s) in [(300, 250, 1), (175, 370, .62), (425, 380, .55)]:
    c = (x, y)
    eventail(d, c, math.radians(190), math.radians(-10), [0, 45 * s, 85 * s, 120 * s], 4, 12 * s, 1.1, 1)
    d.ligne(c, (x, 470), 13 * s)
    d.noeud(c, 16 * s, creux=True)
  d.ligne((175, 470), (425, 470), 6, -.05)
  racines(d, (300, 470), 5, 45, 5, 1, 1.3)
  return d

# ---------- Sylve ----------
def syl_a():  # arbre : tronc + houppier en branches + racines
  d = Dessin(TH['sylve'], 11)
  d.ligne((300, 490), (300, 360), 18)
  for a in (.55, 1.25, 1.9, 2.6):
    branche(d, (300, 360), a, 78, 3, 11, .5, .8, .15)
  racines(d, (300, 490), 5, 48, 7, 1, 1.25)
  d.noeud((300, 360), 20, creux=True)
  return d
def syl_b():  # rameau en diagonale avec feuilles alternes nervurées
  d = Dessin(TH['sylve'], 2)
  a = (120, 500); b = (470, 120)
  d.ligne(a, b, 12, .08)
  for i in range(1, 6):
    t = i / 6.2
    p = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    s = 1 if i % 2 else -1
    ang = math.atan2(-(b[1] - a[1]), b[0] - a[0]) + s * .9
    L = 120 - i * 9
    q = (p[0] + L * math.cos(ang), p[1] - L * math.sin(ang))
    d.ligne(p, q, 6, 0)
    for k in (1, 2, 3):
      tt = k / 3.6; m = (p[0] + (q[0] - p[0]) * tt, p[1] - (p[1] - q[1]) * tt)
      for s2 in (-1, 1):
        a2 = ang + s2 * .75; l2 = L * .32 * (1.15 - tt * .6)
        r = (m[0] + l2 * math.cos(a2), m[1] - l2 * math.sin(a2))
        d.ligne(m, r, 3.2, 0); d.noeud(r, 6.5)
    d.noeud(q, 12, d.r.choice(d.th['dots']))
  d.noeud(a, 15, creux=True)
  return d
def syl_c():  # racines : arbre symétrique, petit houppier, grand réseau racinaire
  d = Dessin(TH['sylve'], 7)
  d.ligne((300, 260), (300, 180), 16)
  for a in (.7, 1.57, 2.44): branche(d, (300, 180), a, 55, 2, 10, .55, .8)
  d.ligne((90, 260), (510, 260), 5, 0)
  for a in (-.45, -1.1, -1.57, -2.04, -2.69): branche(d, (300, 260), a, 70, 3, 10, .42, .78, .25)
  d.noeud((300, 260), 18, creux=True); return d
  d.noeud((300, 300), 18, creux=True)
  return d

# ---------- Floréal ----------
def flo_a():  # fleur : tige + pétales en boucles + cœur
  d = Dessin(TH['floreal'], 4); c = (300, 235)
  n = 6
  for i in range(n):
    a = math.pi / 2 + i * 2 * math.pi / n
    tip = pol(c, 125, a)
    l = pol(c, 80, a + .38); r = pol(c, 80, a - .38)
    d.ligne(c, l, 6, .12); d.ligne(l, tip, 6, .15); d.ligne(c, r, 6, -.12); d.ligne(r, tip, 6, -.15)
    d.ligne(c, tip, 3.5, 0)
    d.noeud(tip, 12, d.th['dots'][i % 2])
    d.noeud(l, 6); d.noeud(r, 6)
  d.ligne((300, 260), (300, 520), 12, .05)
  for s, y in ((-1, 440), (1, 395)):
    q = (300 + s * 105, y - 70)
    d.ligne((300, y), q, 8, .25 * s)
    for k in (1, 2):
      m = (300 + s * 105 * k / 3, y - 70 * k / 3)
      r = (m[0] + s * 18, m[1] - 40)
      d.ligne(m, r, 3.5, 0); d.noeud(r, 6)
    d.noeud(q, 10, d.th['dots'][4])
  d.noeud(c, 22, creux=True)
  return d
def flo_b():  # pousse dicotylédone : deux cotylédons nervurés + racines
  d = Dessin(TH['floreal'], 6)
  base = (300, 440); top = (300, 270)
  d.ligne(base, top, 12, .08)
  for s in (-1, 1):
    tip = (300 + s * 170, 175)
    d.ligne(top, tip, 7, -.32 * s); d.ligne(top, tip, 7, .18 * s)
    for k in (1, 2, 3):
      t = k / 4; m = (300 + s * 170 * t, 270 - 95 * t)
      r = (m[0] + s * 8, m[1] - 34 * (1.1 - t * .4)); r2 = (m[0] + s * 34, m[1] + 6)
      d.ligne(m, r, 3, 0); d.ligne(m, r2, 3, 0); d.noeud(r, 5.5); d.noeud(r2, 5.5)
    d.noeud(tip, 13, d.th['dots'][0 if s < 0 else 3])
  d.ligne((150, 440), (450, 440), 5, 0)
  racines(d, base, 5, 55, 6, 2, 1.1)
  d.noeud(top, 16, creux=True)
  return d
def flo_c():  # ombelle (signature de la gamme)
  d = Dessin(TH['floreal'], 8); c = (300, 330)
  d.ligne((300, 520), c, 11, .05)
  for i in range(7):
    a = math.radians(160 - i * 140 / 6)
    q = pol(c, 150 + 18 * math.sin(i / 6 * math.pi), a)
    d.ligne(c, q, 6, 0)
    for j in range(5):
      a2 = a + math.radians(-50 + j * 25)
      r = pol(q, 42, a2)
      d.ligne(q, r, 3, 0)
      d.noeud(r, 7.5, d.th['dots'][j % 3] if j % 2 == 0 else None)
    d.noeud(q, 7)
  d.noeud(c, 18, creux=True)
  return d

# ---------- Posidonie ----------
def pos_a():  # corail branchu
  d = Dessin(TH['posidonie'], 21)
  d.ligne((300, 520), (300, 440), 16)
  for a in (.75, 1.35, 1.85, 2.4):
    branche(d, (300, 440), a, 95, 3, 12, .4, .82, .35)
  d.ligne((150, 520), (450, 520), 5, 0)
  d.noeud((300, 440), 18, creux=True)
  return d
def pos_b():  # herbier de posidonie : rubans ondulés
  d = Dessin(TH['posidonie'], 5)
  base = (300, 490)
  for i, (dx, h, cur) in enumerate([(-150, 230, -.25), (-80, 330, -.12), (0, 380, .06), (80, 320, .14), (150, 240, .28)]):
    p = base; pts = []
    for k in range(1, 6):
      t = k / 5
      q = (300 + dx * t + 40 * cur * math.sin(t * 6), base[1] - h * t)
      pts.append(q)
      d.ligne(p, q, 9 * (1 - t * .55), .18 * (1 if k % 2 else -1))
      if k < 5 and k % 2 == 0: d.noeud(q, 6)
      p = q
    d.noeud(pts[-1], 12, d.th['dots'][i])
  racines(d, base, 5, 40, 5, 1, 1.2)
  d.noeud(base, 17, creux=True)
  return d
def pos_c():  # gorgone en éventail
  d = Dessin(TH['posidonie'], 13); c = (300, 460)
  d.ligne((300, 530), c, 14)
  eventail(d, c, math.radians(165), math.radians(15), [0, 85, 160, 225, 285], 5, 13, 1, 1, bend=.16)
  # mailles : relier les pointes voisines
  tips = [n[0] for n in d.nodes if n[1] in (10, 13)]
  tips.sort(key=lambda p: math.atan2(-(p[1] - c[1]), p[0] - c[0]))
  for a, b in zip(tips, tips[1:]): d.ligne(a, b, 2.6, -.2)
  d.noeud(c, 18, creux=True)
  return d

if __name__ == '__main__':
 tout = {'mycelium': [myc_a, myc_b, myc_c], 'sylve': [syl_a, syl_b, syl_c], 'floreal': [flo_a, flo_b, flo_c], 'posidonie': [pos_a, pos_b, pos_c]}
 os.makedirs(D + '/svg', exist_ok=True)
 for app, fs in tout.items():
  for i, f in enumerate(fs):
    open(f'{D}/svg/{app}-{"abc"[i]}.svg', 'w').write(f().svg())
print('ok')
