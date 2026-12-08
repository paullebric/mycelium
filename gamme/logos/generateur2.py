import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import Dessin, TH, pol, branche, racines, D

def fan(d, c, a0, a1, rs, w0, rayon=None, sx=1, sy=1, bend=.08, pas=2, couleur=.45, tip=12, base=None):
  """Éventail dichotomique ; rayon(a) module le rayon des pointes (silhouette). Renvoie les pointes."""
  tips = []
  def rec(a0, a1, k, parent):
    am = (a0 + a1) / 2
    r = rs[k] * (rayon(am) if rayon and k else 1)
    p = pol(c, r, am, sx, sy)
    if k: d.ligne(parent, p, max(2.2, w0 * (.72 ** k)), bend * (1 if math.cos(am) < 0 else -1))
    if k == len(rs) - 1:
      col = d.r.choice(d.th['dots']) if d.r.random() < couleur else None
      d.noeud(p, tip, col); tips.append((am, p)); return
    if k: d.noeud(p, 6.5)
    for i in range(pas):
      rec(a0 + (a1 - a0) * i / pas, a0 + (a1 - a0) * (i + 1) / pas, k + 1, p)
  rec(a0, a1, 0, base or c)
  tips.sort(key=lambda t: -t[0])
  return [p for _, p in tips]

def contour(d, pts, w=4, bend=-.1, ferme=False):
  for a, b in zip(pts, pts[1:] + ([pts[0]] if ferme else [])):
    d.ligne(a, b, w, bend)

# ---------- mycélium : champignon bien lisible ----------
def chapeau(d, c, R, sx, sy, w0=14, prof=5):
  rs = [0] + [R * (k / (prof - 1)) ** .8 for k in range(1, prof)]
  tips = fan(d, c, math.radians(188), math.radians(-8), rs, w0, sx=sx, sy=sy)
  contour(d, tips, 6, -.18)
  return tips

def pied(d, haut, bas, larg, anneau=True, volve=True):
  x, y0 = haut; y1 = bas[1]
  d.ligne((x - larg * .6, y0), (x - larg, y1), 9, -.05)
  d.ligne((x + larg * .6, y0), (x + larg, y1), 9, .05)
  if anneau:
    ya = y0 + (y1 - y0) * .25
    d.ligne((x - larg * 1.5, ya + 10), (x + larg * 1.5, ya + 10), 6, .18)
  if volve:
    d.ligne((x - larg * 1.6, y1 - 6), (x - larg * .2, y1 + 12), 6, .35)
    d.ligne((x + larg * 1.6, y1 - 6), (x + larg * .2, y1 + 12), 6, -.35)

def myc_1():  # chapeau bombé + bord du chapeau + pied à anneau + volve + mycélium
  d = Dessin(TH['mycelium'], 3); c = (300, 285)
  tips = chapeau(d, c, 175, 1.25, .92)
  d.ligne(tips[0], tips[-1], 7, .06)          # dessous du chapeau
  pied(d, (300, 300), (300, 455), 26)
  racines(d, (300, 470), 5, 52, 6, 2, 1.15)
  d.noeud(c, 22, creux=True)
  return d

def myc_2():  # même champignon, lamelles sous le chapeau et taches d'amanite
  d = Dessin(TH['mycelium'], 4); c = (300, 290)
  tips = chapeau(d, c, 170, 1.28, .86)
  L, Rr = tips[0], tips[-1]
  for i in range(1, 12):
    t = i / 12; p = (L[0] + (Rr[0] - L[0]) * t, L[1] + (Rr[1] - L[1]) * t + 10 * math.sin(t * math.pi))
    d.ligne((300, 318), p, 2.6, 0)
  d.ligne(L, Rr, 7, .1)
  pied(d, (300, 318), (300, 460), 24, True, True)
  racines(d, (300, 475), 5, 48, 6, 2, 1.15)
  d.noeud(c, 20, creux=True)
  return d

def myc_3():  # silhouette de bolet : chapeau très bombé, pied ventru
  d = Dessin(TH['mycelium'], 6); c = (300, 300)
  tips = chapeau(d, c, 170, 1.2, 1.05, 15)
  d.ligne(tips[0], tips[-1], 7, .03)
  d.ligne((272, 312), (250, 400), 10, -.25); d.ligne((250, 400), (268, 460), 10, -.1)
  d.ligne((328, 312), (350, 400), 10, .25); d.ligne((350, 400), (332, 460), 10, .1)
  d.ligne((268, 460), (332, 460), 8, -.1)
  racines(d, (300, 466), 5, 50, 6, 2, 1.2)
  d.noeud(c, 22, creux=True)
  return d

# ---------- Floréal : fleur construite comme l'arbre de la clé ----------
def feuille_cle(d, base, ang, L, s):
  p = (base[0] + L * math.cos(ang), base[1] - L * math.sin(ang))
  d.ligne(base, p, 6, .2 * s)
  tips = fan(d, p, ang + .55, ang - .55, [0, 26, 48], 6, couleur=.0, tip=7, base=p)
  contour(d, tips, 3.4, -.15 * s)
  d.noeud(p, 7)

def flo_1():  # 5 pétales, chacun un petit arbre dichotomique ; bords des pétales
  d = Dessin(TH['floreal'], 4); c = (300, 235)
  n = 5
  for i in range(n):
    a = math.pi / 2 + i * 2 * math.pi / n
    tips = fan(d, c, a + .42, a - .42, [0, 70, 120, 150], 11, couleur=.0, tip=8)
    contour(d, tips, 4.5, -.2)
    d.ligne(c, pol(c, 165, a), 3, 0); d.noeud(pol(c, 165, a), 12, d.th['dots'][i % 2])
  d.ligne((300, 260), (300, 525), 12, .04)
  feuille_cle(d, (300, 450), math.radians(205), 70, -1)
  feuille_cle(d, (300, 400), math.radians(-25), 70, 1)
  d.noeud(c, 22, creux=True)
  return d

def flo_2():  # arbre de clé en éventail dont la silhouette dessine une corolle à 5 lobes
  d = Dessin(TH['floreal'], 5); c = (300, 330)
  lobes = lambda a: .72 + .28 * abs(math.cos(2.5 * (a - math.pi / 2)))
  fan(d, c, math.radians(200), math.radians(-20), [0, 60, 112, 158, 196, 225], 14, rayon=lobes, sx=1.05, sy=.95, couleur=.5, tip=10)
  d.ligne((300, 345), (300, 530), 12, .04)
  feuille_cle(d, (300, 480), math.radians(200), 62, -1)
  feuille_cle(d, (300, 440), math.radians(-20), 62, 1)
  d.noeud(c, 22, creux=True)
  return d

def flo_3():  # fleur entière (360°) : arbre radial, pétales = branches, cœur creux
  d = Dessin(TH['floreal'], 7); c = (300, 250)
  lobes = lambda a: .62 + .38 * abs(math.cos(2.5 * (a - math.pi / 2)))
  fan(d, c, math.pi / 2 + math.pi, math.pi / 2 - math.pi, [0, 60, 115, 160, 190], 12, rayon=lobes, pas=2, couleur=.45, tip=10, bend=.08)
  d.ligne((300, 272), (300, 535), 12, .04)
  feuille_cle(d, (300, 505), math.radians(205), 58, -1)
  feuille_cle(d, (300, 480), math.radians(-25), 58, 1)
  d.noeud(c, 22, creux=True)
  return d

# ---------- Sylve : variantes de l'arbre A ----------
def houppier(d, base, R, sx, sy, bosses, prof=5, w0=13, a0=190, a1=-10):
  rond = lambda a: .82 + .18 * abs(math.cos(bosses * a))
  rs = [0] + [R * (k / (prof - 1)) ** .75 for k in range(1, prof)]
  return fan(d, base, math.radians(a0), math.radians(a1), rs, w0, rayon=rond, sx=sx, sy=sy, couleur=.55, tip=10, bend=.12)

def syl_1():  # arbre rond, tronc qui se divise en deux charpentières
  d = Dessin(TH['sylve'], 11)
  d.ligne((300, 495), (300, 350), 20, .02)
  houppier(d, (300, 350), 200, 1.05, 1.0, 3.5)
  racines(d, (300, 495), 5, 50, 7, 2, 1.2)
  d.noeud((300, 350), 21, creux=True)
  return d

def syl_2():  # chêne étalé : houppier large et bas, tronc court et épais, silhouette dessinée
  d = Dessin(TH['sylve'], 12)
  d.ligne((300, 500), (300, 380), 24, .0)
  tips = houppier(d, (300, 380), 210, 1.22, .92, 4.5, 6, 15, 185, -5)
  contour(d, tips, 3, -.25)
  racines(d, (300, 500), 6, 52, 7, 2, 1.35)
  d.noeud((300, 380), 22, creux=True)
  return d

def syl_3():  # arbre + racines en miroir (houppier et réseau racinaire de même forme)
  d = Dessin(TH['sylve'], 13)
  d.ligne((300, 330), (300, 250), 18)
  houppier(d, (300, 250), 150, 1.2, .95, 3.5, 5, 12)
  d.ligne((110, 400), (490, 400), 4, 0)
  d.ligne((300, 330), (300, 400), 16)
  r = lambda a: .8 + .2 * abs(math.cos(3 * a))
  fan(d, (300, 400), math.radians(-160), math.radians(-20), [0, 45, 85, 115], 10, rayon=r, sx=1.25, sy=.8, couleur=.2, tip=7, bend=.15)
  d.noeud((300, 250), 19, creux=True)
  return d

# ---------- Posidonie : variantes du corail A ----------
def polype(d, p, col=None):
  d.noeud(p, 11, col or d.r.choice(d.th['dots']))

def corail(d, base, troncs, L, prof, w, ecart=.42, red=.8, jit=.35):
  for a in troncs:
    branche(d, base, a, L, prof, w, ecart, red, jit)

def sol(d, y, x0=120, x1=480):
  d.ligne((x0, y), (x1, y), 5, 0)
  for x in range(x0 + 30, x1, 70):
    d.ligne((x, y), (x + 18, y + 14), 3, .2)

def pos_1():  # corail branchu plus dense, base sur rocher, polypes colorés
  d = Dessin(TH['posidonie'], 21)
  d.ligne((300, 515), (300, 440), 18)
  corail(d, (300, 440), (.6, 1.1, 1.57, 2.05, 2.55), 88, 3, 13)
  sol(d, 515)
  d.noeud((300, 440), 19, creux=True)
  return d

def pos_2():  # corail + bulles qui montent + petite algue
  d = Dessin(TH['posidonie'], 22)
  d.ligne((290, 515), (290, 445), 17)
  corail(d, (290, 445), (.75, 1.35, 1.9, 2.45), 90, 3, 12)
  p = (430, 515)
  for k in range(1, 5):
    q = (430 + 18 * math.sin(k * 1.4), 515 - 42 * k); d.ligne(p, q, 6 - k, .25 * (-1) ** k); p = q
  d.noeud(p, 9, d.th['dots'][5])
  for (x, y, r) in [(455, 160, 9), (475, 118, 6), (445, 92, 4.5), (150, 140, 7), (165, 104, 4.5)]:
    d.noeud((x, y), r, creux=True)
  sol(d, 515)
  d.noeud((290, 445), 18, creux=True)
  return d

def pos_3():  # éventail de corail (arbre de clé) au silhouette irrégulière
  d = Dessin(TH['posidonie'], 23); c = (300, 450)
  irr = lambda a: .75 + .25 * abs(math.sin(3.7 * a + .6))
  d.ligne((300, 515), c, 17)
  fan(d, c, math.radians(170), math.radians(10), [0, 70, 135, 190, 235, 270], 14, rayon=irr, couleur=.5, tip=11, bend=.18)
  sol(d, 515)
  d.noeud(c, 19, creux=True)
  return d

def pos_mix():  # corail de l'ancien A + algue et bulles du 2
  d = Dessin(TH['posidonie'], 21)
  d.ligne((285, 520), (285, 440), 16)
  for a in (.75, 1.35, 1.85, 2.4):
    branche(d, (285, 440), a, 92, 3, 12, .4, .82, .35)
  p = (440, 520)
  for k in range(1, 5):
    q = (440 + 18 * math.sin(k * 1.4), 520 - 44 * k); d.ligne(p, q, 7 - k, .25 * (-1) ** k); p = q
  d.noeud(p, 10, d.th['dots'][5])
  for (x, y, r) in [(470, 150, 10), (492, 108, 7), (462, 80, 5), (132, 150, 7), (146, 112, 5)]:
    d.noeud((x, y), r, creux=True)
  sol(d, 520)
  d.noeud((285, 440), 18, creux=True)
  return d

tout = {'mycelium': [myc_1, myc_2, myc_3], 'floreal': [flo_1, flo_2, flo_3], 'sylve': [syl_1, syl_2, syl_3], 'posidonie': [pos_1, pos_2, pos_3, pos_mix]}
os.makedirs(D + '/svg2', exist_ok=True)
for app, fs in tout.items():
  for i, f in enumerate(fs):
    open(f'{D}/svg2/{app}-{i+1}.svg', 'w').write(f().svg())
print('ok')
