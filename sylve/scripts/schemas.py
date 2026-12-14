"""Schémas de Sylve : un dessin par arbre (feuille, folioles ou aiguilles, et petit pictogramme du fruit),
dans le format des schémas de mycélium (SVG, viewBox -5 -5 110 110, fond transparent).
Écrit sylve/data/schemas/<id>.svg.  Usage : python3 sylve/scripts/schemas.py"""
import math, os

ICI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ICI, '..', 'data', 'schemas')

VERT, VERT2, NERV, BOIS = '#9CC27A', '#5E8A3E', '#E9F2DC', '#7A5238'
SOMBRE = '#3E5A2A'


def f(x): return f'{x:.1f}'


def chemin(pts, ferme=True):
    return 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts) + (' Z' if ferme else '')


def tourner(pts, cx, cy, ang):
    c, s = math.cos(ang), math.sin(ang)
    return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in pts]


# ---------------------------------------------------------------- feuille simple
FORMES = {
    'ovale': lambda t: math.sin(math.pi * t) ** .8 * (1.0 if t < .5 else 1.0),
    'elliptique': lambda t: math.sin(math.pi * t) ** .9,
    'lanceolee': lambda t: math.sin(math.pi * t ** .8) ** 1.1,
    'obovale': lambda t: math.sin(math.pi * t ** 1.55) ** .8,
    'coeur': lambda t: (math.sin(math.pi * (.18 + .82 * t)) ** .7),
    'ronde': lambda t: math.sin(math.pi * t) ** .55,
    'triangle': lambda t: (1 - t) ** .9 * min(1, t * 6),
    'losange': lambda t: min(t / .38, (1 - t) / .62) ** .9,
    'acuminee': lambda t: math.sin(math.pi * t ** .75) ** .8 * (1 - .35 * max(0, t - .7) / .3),
}


def feuille(cx, cy, L, W, forme='ovale', bord='entier', ang=0.0, lobes=0, prof=.45, pointus=False, asym=0.0,
            dents=14, nerv=6, petiole=.12, coul=VERT, base_coeur=False, tronque=False):
    """Feuille simple vue de dessus, base en (cx, cy), pointe vers le haut puis tournée de ang."""
    g = FORMES[forme]
    N = 120
    droite, gauche = [], []
    for i in range(N + 1):
        t = i / N
        w = W * g(t)
        if tronque: w = W * min(1.0, g(t) * 1.25) * (1 - max(0, t - .92) / .08 * .9 if t > .92 else 1)
        for cote, lst in ((1, droite), (-1, gauche)):
            ww = w * (1 + asym * cote * (1 - t) ** 2)
            if lobes:
                ph = 0 if cote > 0 else .5
                u = (t * lobes + ph) % 1
                creux = (1 - math.cos(2 * math.pi * u)) / 2 if not pointus else abs(1 - 2 * u)
                if t < .08 or t > .97: creux *= .3
                ww *= 1 - prof * (1 - creux)
            if bord in ('dente', 'double', 'crenele', 'epineux', 'ondule') and .04 < t < .98:
                u = (t * dents) % 1
                if bord == 'dente': d = (u if u < .8 else (1 - u) * 4) * .09
                elif bord == 'double': d = (u if u < .8 else (1 - u) * 4) * .08 + ((t * dents * 2) % 1) * .03
                elif bord == 'crenele': d = math.sin(math.pi * u) * .06
                elif bord == 'ondule': d = math.sin(2 * math.pi * u) * .05
                else: d = (u ** 3) * .25
                ww += d * W * (.6 + .4 * g(t))
            lst.append((cote * max(ww, 0), -L * petiole - t * L * (1 - petiole)))
    pts = droite + gauche[::-1]
    if base_coeur:
        pts = [(x, y - (L * .06 * (1 - min(1, abs(x) / (W * .5))) if y > -L * petiole - L * .15 else 0)) for x, y in pts]
    pts = tourner(pts, cx, cy, ang)
    o = [f'<path d="{chemin(pts)}" fill="{coul}" stroke="{SOMBRE}" stroke-width="1.1" stroke-linejoin="round"/>']
    # nervure principale et pétiole
    nb = tourner([(0, 0), (0, -L * .97)], cx, cy, ang)
    o.append(f'<path d="{chemin(nb, False)}" stroke="{SOMBRE}" stroke-width="1.2" fill="none"/>')
    o.append(f'<path d="{chemin(nb, False)}" stroke="{NERV}" stroke-width=".5" fill="none" opacity=".8"/>')
    # nervures secondaires
    for k in range(1, nerv + 1):
        t = k / (nerv + 1)
        y0 = -L * petiole - t * L * (1 - petiole)
        w = W * g(min(1, t + .1)) * .85
        for cote in (1, -1):
            if lobes:
                u = ((t + .05) * lobes + (0 if cote > 0 else .5)) % 1
                w2 = w * (1 - prof * .5) if u > .3 else w * .6
            else:
                w2 = w
            seg = tourner([(0, y0), (cote * w2 * .55, y0 - L * .07), (cote * w2 * .85, y0 - L * .15)], cx, cy, ang)
            o.append(f'<path d="{chemin(seg, False)}" stroke="{NERV}" stroke-width=".6" fill="none" opacity=".9"/>')
    return o


def palmee(cx, cy, R, n=5, pointus=True, prof=.5, dents=0, ang=0.0, coul=VERT, ouverture=1.0, petiole=10, rond_base=False):
    """Feuille palmée (érable, platane…) : contour polaire autour du point d'attache."""
    o = []
    p0 = tourner([(0, 0), (0, -petiole)], cx, cy, ang)
    o.append(f'<path d="{chemin(p0, False)}" stroke="{SOMBRE}" stroke-width="1.3" fill="none"/>')
    ox, oy = p0[1]
    span = math.pi * .62 * ouverture
    angles = [(-span + 2 * span * i / (n - 1)) if n > 1 else 0 for i in range(n)]
    pts = []
    M = 360
    for i in range(M + 1):
        th = -math.pi + 2 * math.pi * i / M
        # distance au lobe le plus proche
        dmin = min(abs(th - a) for a in angles)
        largeur = span / (n - 1) if n > 1 else 1
        u = min(1, dmin / (largeur * .5 + 1e-9))
        if pointus: r = 1 - prof * u ** 1.2
        else: r = 1 - prof * u ** 2.2
        if abs(th) > span + largeur * .5:  # bas de la feuille
            r = (.32 if not rond_base else .45) + .1 * math.cos(th)
        if dents and r > .4:
            r += .035 * abs(math.sin(dents * th * 3))
        r *= R * (1 - .18 * (abs(th) / math.pi) ** 2)
        pts.append((r * math.sin(th), -r * math.cos(th)))
    pts = tourner(pts, ox, oy, ang)
    o.append(f'<path d="{chemin(pts)}" fill="{coul}" stroke="{SOMBRE}" stroke-width="1.1" stroke-linejoin="round"/>')
    for a in angles:
        seg = tourner([(0, 0), (R * .9 * math.sin(a), -R * .9 * math.cos(a))], ox, oy, ang)
        o.append(f'<path d="{chemin(seg, False)}" stroke="{NERV}" stroke-width=".8" fill="none"/>')
    return o


def composee(cx, cy, L, n=4, terminale=True, fl=(13, 6), forme='ovale', bord='entier', ang=0.0, opposees=True, coul=VERT,
             incl=1.2, sessile=False):
    """Feuille composée pennée : rachis vertical, n paires de folioles, foliole terminale."""
    o = []
    r = tourner([(0, 0), (0, -L)], cx, cy, ang)
    o.append(f'<path d="{chemin(r, False)}" stroke="{SOMBRE}" stroke-width="1.4" fill="none"/>')
    for k in range(n):
        t = .22 + .7 * k / max(1, n - (0 if terminale else 1))
        for cote in (1, -1):
            tt = t if opposees or cote > 0 else t + .35 / n
            if tt > .95: continue
            x, y = tourner([(0, -L * tt)], cx, cy, ang)[0]
            o += feuille(x, y, fl[0], fl[1], forme, bord, ang + cote * incl, nerv=0, petiole=.02 if sessile else .1, dents=8, coul=coul)
    if terminale:
        x, y = tourner([(0, -L * .97)], cx, cy, ang)[0]
        o += feuille(x, y, fl[0] * 1.05, fl[1], forme, bord, ang, nerv=0, petiole=.08, dents=8, coul=coul)
    return o


def palmee_composee(cx, cy, n=7, Lf=34, Wf=10, bord='double', coul=VERT, petiole=22, ouverture=1.6):
    o = [f'<path d="M{f(cx)},{f(cy)} L{f(cx)},{f(cy - petiole)}" stroke="{SOMBRE}" stroke-width="1.5" fill="none"/>']
    for i in range(n):
        a = -ouverture / 2 + ouverture * i / (n - 1)
        L = Lf * (1 - .35 * abs(a) / (ouverture / 2))
        o += feuille(cx, cy - petiole, L, Wf * L / Lf, 'obovale', bord, a, nerv=0, petiole=.05, dents=12, coul=coul)
    return o


# ---------------------------------------------------------------- conifères
def rameau(x1, y1, x2, y2, w=2.2):
    return [f'<path d="M{f(x1)},{f(y1)} L{f(x2)},{f(y2)}" stroke="{BOIS}" stroke-width="{w}" stroke-linecap="round" fill="none"/>']


def aiguilles_faisceaux(n=2, long=30, nb=5, coul=VERT2):
    o = rameau(18, 92, 82, 18, 2.6)
    for k in range(nb):
        t = .15 + .75 * k / (nb - 1)
        x, y = 18 + 64 * t, 92 - 74 * t
        o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="1.6" fill="{BOIS}"/>')
        cote = 1 if k % 2 else -1
        axe = math.atan2(-74, 64) + cote * .75  # le faisceau part du rameau, d'un côté puis de l'autre
        for j in range(n):
            aa = axe + (j - (n - 1) / 2) * (.16 if n > 2 else .22)
            ex, ey = x + long * math.cos(aa), y + long * math.sin(aa)
            o.append(f'<path d="M{f(x)},{f(y)} Q{f((x + ex) / 2 + 1.5 * math.cos(aa + 1.57))},{f((y + ey) / 2 + 1.5 * math.sin(aa + 1.57))} {f(ex)},{f(ey)}" stroke="{coul}" stroke-width="1.4" fill="none" stroke-linecap="round"/>')
        o.append(f'<path d="M{f(x)},{f(y)} l{f(3 * math.cos(axe))},{f(3 * math.sin(axe))}" stroke="{BOIS}" stroke-width="2.4" stroke-linecap="round"/>')
    return o


def rosettes(persist=True, coul=VERT2):
    o = rameau(15, 88, 85, 30, 2.6)
    for k in range(3):
        t = .2 + .32 * k
        x, y = 15 + 70 * t, 88 - 58 * t
        o += rameau(x, y, x - 4, y - 8, 3)
        cx, cy = x - 4, y - 9
        for j in range(16):
            a = -math.pi + math.pi * j / 15
            Lg = (9 if persist else 11) + (j % 3)
            o.append(f'<path d="M{f(cx)},{f(cy)} L{f(cx + Lg * math.cos(a))},{f(cy + Lg * math.sin(a))}" stroke="{coul}" stroke-width="{1.4 if persist else 1.1}" stroke-linecap="round"/>')
    return o


def isolees(style='peigne', coul=VERT2, bandes=False):
    o = rameau(10, 80, 90, 30, 2.4)
    n = 22
    for k in range(n):
        t = .06 + .9 * k / (n - 1)
        x, y = 10 + 80 * t, 80 - 50 * t
        for cote in (1, -1):
            if style == 'brosse':
                for a0 in (.9, 1.6):
                    a = math.atan2(-50, 80) + cote * a0
                    o.append(f'<path d="M{f(x)},{f(y)} L{f(x + 10 * math.cos(a))},{f(y + 10 * math.sin(a))}" stroke="{coul}" stroke-width="1.3" stroke-linecap="round"/>')
            else:
                a = math.atan2(-50, 80) + cote * 1.35
                Lg = 13 if style == 'peigne' else 11
                ex, ey = x + Lg * math.cos(a), y + Lg * math.sin(a)
                o.append(f'<path d="M{f(x)},{f(y)} L{f(ex)},{f(ey)}" stroke="{coul}" stroke-width="2.6" stroke-linecap="round"/>')
                if bandes:
                    o.append(f'<path d="M{f(x + (ex - x) * .2)},{f(y + (ey - y) * .2)} L{f(ex)},{f(ey)}" stroke="#F4F7EE" stroke-width=".7" stroke-linecap="round"/>')
    return o


def ecailles(style='plan', coul=VERT2):
    o = []
    def branche(x, y, a, L, prof):
        ex, ey = x + L * math.cos(a), y + L * math.sin(a)
        larg = 5.5 if style == 'plan' else 3.6
        o.append(f'<path d="M{f(x)},{f(y)} L{f(ex)},{f(ey)}" stroke="{coul}" stroke-width="{larg}" stroke-linecap="round"/>')
        for k in range(int(L / 3)):
            px, py = x + (ex - x) * k / (L / 3), y + (ey - y) * k / (L / 3)
            o.append(f'<path d="M{f(px)},{f(py)} l{f(1.6 * math.cos(a + 2.4))},{f(1.6 * math.sin(a + 2.4))} M{f(px)},{f(py)} l{f(1.6 * math.cos(a - 2.4))},{f(1.6 * math.sin(a - 2.4))}" stroke="{SOMBRE}" stroke-width=".5"/>')
        if prof:
            for t, s in ((.35, 1), (.55, -1), (.75, 1)):
                bx, by = x + (ex - x) * t, y + (ey - y) * t
                branche(bx, by, a + s * (.75 if style == 'plan' else 1.0), L * .45, prof - 1)
    if style == 'alene':
        o += rameau(50, 95, 50, 10, 2)
        for k in range(14):
            y = 90 - k * 5.8
            for s in (1, -1):
                o.append(f'<path d="M50,{f(y)} l{f(s * 7)},{f(-5)}" stroke="{coul}" stroke-width="2.2" stroke-linecap="round"/>')
        return o
    branche(50, 95, -math.pi / 2, 80, 2)
    return o


def eventail(cx=50, cy=92):
    o = [f'<path d="M{cx},{cy} L{cx},{cy - 34}" stroke="{SOMBRE}" stroke-width="1.4"/>']
    pts = [(cx, cy - 32)]
    for i in range(41):
        a = -math.pi * .85 + math.pi * .7 * i / 40
        r = 52 * (1 - (.18 if abs(i - 20) < 3 else 0) * (1 - abs(i - 20) / 3))
        pts.append((cx + r * math.cos(a) * .95, cy - 32 + r * math.sin(a)))
    o.append(f'<path d="{chemin(pts)}" fill="{VERT}" stroke="{SOMBRE}" stroke-width="1.1" stroke-linejoin="round"/>')
    for i in range(12):
        a = -math.pi * .82 + math.pi * .64 * i / 11
        o.append(f'<path d="M{cx},{cy - 32} L{f(cx + 48 * math.cos(a) * .95)},{f(cy - 32 + 48 * math.sin(a))}" stroke="{NERV}" stroke-width=".6"/>')
    return o


def palme_eventail(cx=50, cy=96):
    o = [f'<path d="M{cx},{cy} L{cx},{cy-40}" stroke="{SOMBRE}" stroke-width="2"/>']
    for i in range(15):
        a = -math.pi * .95 + math.pi * .9 * i / 14
        L = 46 + 4 * math.sin(i)
        ex, ey = cx + L * math.cos(a), cy - 40 + L * math.sin(a)
        o.append(f'<path d="M{cx},{cy-40} L{f(ex)},{f(ey)}" stroke="{VERT2}" stroke-width="4.2" stroke-linecap="round"/>')
        o.append(f'<path d="M{cx},{cy-40} L{f(ex)},{f(ey)}" stroke="{NERV}" stroke-width=".5"/>')
    return o


def palme_plume(cx=12, cy=92):
    o = [f'<path d="M{cx},{cy} Q50,30 92,18" stroke="{SOMBRE}" stroke-width="2" fill="none"/>']
    for k in range(22):
        t = .08 + .9 * k / 21
        x = (1 - t) ** 2 * cx + 2 * (1 - t) * t * 50 + t * t * 92
        y = (1 - t) ** 2 * cy + 2 * (1 - t) * t * 30 + t * t * 18
        L = 26 * (1 - .55 * t)
        for s in (1, -1):
            a = -math.pi / 2 + s * 1.0 - .5
            o.append(f'<path d="M{f(x)},{f(y)} l{f(L*math.cos(a))},{f(L*math.sin(a))}" stroke="{VERT2}" stroke-width="1.5" stroke-linecap="round"/>')
    return o


def bipennee(cx=50, cy=98, L=88, n=6, coul=VERT):
    o = [f'<path d="M{cx},{cy} L{cx},{cy-L}" stroke="{SOMBRE}" stroke-width="1.4"/>']
    for k in range(n):
        t = .14 + .82 * k / (n - 1)
        y = cy - L * t
        for s in (1, -1):
            lp = 30 * (1 - .4 * t)
            ex = cx + s * lp
            o.append(f'<path d="M{cx},{f(y)} L{f(ex)},{f(y - 8)}" stroke="{SOMBRE}" stroke-width=".8"/>')
            for j in range(9):
                u = .12 + .85 * j / 8
                px, py = cx + s * lp * u, y - 8 * u
                for s2 in (1, -1):
                    o.append(f'<path d="M{f(px)},{f(py)} l{f(1.2*s)},{f(-3.4*s2)}" stroke="{coul}" stroke-width="1.7" stroke-linecap="round"/>')
    return o


def araucaria():
    o = rameau(50, 98, 50, 6, 7)
    for k in range(16):
        y = 92 - k * 5.4
        for s in (1, -1):
            o.append(f'<path d="M{50 + s * 3},{f(y)} l{s * 9},{-6} l{-s * 6},{1}z" fill="{VERT2}" stroke="{SOMBRE}" stroke-width=".7"/>')
    return o


# ---------------------------------------------------------------- fruits (pictogrammes, coin bas droit)
def fruit(sorte, x=84, y=84):
    B, R = '#8A5A34', '#C0392B'
    s = {
        'cone_pendant': f'<path d="M{x},{y-12} q7,6 5,16 q-5,6 -10,0 q-2,-10 5,-16z" fill="{B}" stroke="#4A2E18" stroke-width=".8"/><path d="M{x-4},{y-4} h8 M{x-4},{y} h8 M{x-3},{y+4} h6" stroke="#4A2E18" stroke-width=".6"/>',
        'cone_dresse': f'<path d="M{x-5},{y+8} q-2,-14 5,-20 q7,6 5,20z" fill="{B}" stroke="#4A2E18" stroke-width=".8"/><path d="M{x-5},{y} h10 M{x-4},{y-6} h8" stroke="#4A2E18" stroke-width=".6"/>',
        'cone_rond': f'<circle cx="{x}" cy="{y}" r="7" fill="{B}" stroke="#4A2E18" stroke-width=".8"/><path d="M{x-7},{y} h14 M{x},{y-7} v14" stroke="#4A2E18" stroke-width=".6"/>',
        'cone_bracte': f'<path d="M{x},{y-10} q7,6 5,15 q-5,6 -10,0 q-2,-9 5,-15z" fill="{B}" stroke="#4A2E18" stroke-width=".8"/><path d="M{x-3},{y-2} l-3,-2 l1,3 l-1,2 M{x+3},{y+2} l3,-2 l-1,3" stroke="#D9C48A" stroke-width=".9" fill="none"/>',
        'arille': f'<circle cx="{x}" cy="{y}" r="6" fill="{R}" stroke="#7A1C12" stroke-width=".8"/><circle cx="{x}" cy="{y-1}" r="2.4" fill="#3B2A1E"/>',
        'gland': f'<ellipse cx="{x}" cy="{y+2}" rx="5" ry="7" fill="#B88A4A" stroke="#6B4A22" stroke-width=".8"/><path d="M{x-6},{y-2} q6,-7 12,0z" fill="{B}" stroke="#4A2E18" stroke-width=".8"/>',
        'gland_queue': f'<path d="M{x},{y-16} v8" stroke="{BOIS}" stroke-width="1.2"/><ellipse cx="{x}" cy="{y+2}" rx="5" ry="7" fill="#B88A4A" stroke="#6B4A22" stroke-width=".8"/><path d="M{x-6},{y-2} q6,-7 12,0z" fill="{B}" stroke="#4A2E18" stroke-width=".8"/>',
        'samare2': f'<path d="M{x},{y} q-12,-2 -14,-10 q8,-1 14,10z M{x},{y} q12,-2 14,-10 q-8,-1 -14,10z" fill="#C9B26A" stroke="#7D6A2E" stroke-width=".8"/><circle cx="{x}" cy="{y}" r="2.2" fill="#9A7B3A"/>',
        'samare1': f'<path d="M{x},{y+8} q-4,-10 0,-20 q4,10 0,20z" fill="#C9B26A" stroke="#7D6A2E" stroke-width=".8"/>',
        'samare_ronde': f'<circle cx="{x}" cy="{y}" r="7" fill="#C9D98A" stroke="#7D8A3E" stroke-width=".8"/><circle cx="{x}" cy="{y-2}" r="2" fill="#7D8A3E"/>',
        'bogue': f'<circle cx="{x}" cy="{y}" r="7" fill="#A8C25A" stroke="#5E7A2A" stroke-width=".8"/>' + ''.join(f'<path d="M{f(x+7*math.cos(a))},{f(y+7*math.sin(a))} l{f(3*math.cos(a))},{f(3*math.sin(a))}" stroke="#5E7A2A" stroke-width=".8"/>' for a in [i * .5 for i in range(13)]),
        'marron': f'<circle cx="{x}" cy="{y}" r="7" fill="#6B3A1E" stroke="#3E200E" stroke-width=".8"/><ellipse cx="{x-2}" cy="{y+2}" rx="3" ry="2" fill="#C9A77A"/>',
        'faine': f'<path d="M{x-5},{y+6} l5,-13 l5,13z" fill="#9A6A3A" stroke="#5A3A1A" stroke-width=".8"/>',
        'noisette': f'<circle cx="{x}" cy="{y+2}" r="6" fill="#B07A3E" stroke="#6B4A22" stroke-width=".8"/><path d="M{x-6},{y-1} q6,-9 12,0 l-3,-1 l-3,2 l-3,-2z" fill="#9CC27A" stroke="{SOMBRE}" stroke-width=".7"/>',
        'chaton': f'<path d="M{x},{y-12} q2,10 0,22" stroke="#C9B04A" stroke-width="4" stroke-linecap="round" fill="none"/>',
        'strobile': f'<ellipse cx="{x}" cy="{y}" rx="4" ry="6" fill="#3B2A1E"/><ellipse cx="{x+9}" cy="{y+2}" rx="3.5" ry="5" fill="#3B2A1E"/>',
        'baies_rouges': ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="2.8" fill="{R}" stroke="#7A1C12" stroke-width=".5"/>' for dx, dy in [(-4, -3), (1, -5), (5, -1), (-2, 2), (3, 4), (-6, 3)]),
        'baies_noires': ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="2.4" fill="#2A1F2E"/>' for dx, dy in [(-4, -3), (1, -5), (5, -1), (-2, 2), (3, 4), (-6, 3), (6, 4)]),
        'cerise': f'<path d="M{x-4},{y-12} q2,6 -1,10 M{x-4},{y-12} q4,6 6,12" stroke="{BOIS}" stroke-width="1" fill="none"/><circle cx="{x-5}" cy="{y+1}" r="4" fill="#9B1B30"/><circle cx="{x+3}" cy="{y+3}" r="4" fill="#9B1B30"/>',
        'prune': f'<circle cx="{x}" cy="{y}" r="6" fill="#E3B23C" stroke="#9A7322" stroke-width=".8"/>',
        'pomme': f'<circle cx="{x}" cy="{y}" r="7" fill="#B9C95A" stroke="#6F7E2A" stroke-width=".8"/><path d="M{x},{y-7} v-4" stroke="{BOIS}" stroke-width="1.2"/>',
        'poire': f'<path d="M{x},{y-9} q-3,4 -5,10 q0,7 5,7 q5,0 5,-7 q-2,-6 -5,-10z" fill="#C2B35A" stroke="#7A6E2A" stroke-width=".8"/>',
        'nefle': f'<circle cx="{x}" cy="{y}" r="7" fill="#8A5A34" stroke="#4A2E18" stroke-width=".8"/><circle cx="{x}" cy="{y-2}" r="3" fill="#C9A77A"/>',
        'noix': f'<circle cx="{x}" cy="{y}" r="7" fill="#7FA14A" stroke="#4A6A2A" stroke-width=".8"/><circle cx="{x-2}" cy="{y-2}" r="1.6" fill="#A8C27A"/>',
        'gousse': f'<path d="M{x-12},{y+6} q10,-4 22,-14 q-6,14 -22,14z" fill="#8A6A3E" stroke="#4A3A1E" stroke-width=".8"/>',
        'gousse_longue': f'<path d="M{x-16},{y+8} q12,-6 26,-22" stroke="#6B3A1E" stroke-width="3.4" stroke-linecap="round" fill="none"/>',
        'gousse_chapelet': ''.join(f'<circle cx="{x-9+i*5}" cy="{y+5-i*4}" r="2.6" fill="#B8B44A" stroke="#6E6A22" stroke-width=".5"/>' for i in range(5)),
        'gousse_violette': f'<path d="M{x-12},{y+6} q10,-4 22,-14 q-6,14 -22,14z" fill="#8E4A6E" stroke="#4A2238" stroke-width=".8"/>',
        'boule': f'<path d="M{x},{y-16} v9" stroke="{BOIS}" stroke-width="1"/><circle cx="{x}" cy="{y}" r="6.5" fill="#8A6A3E" stroke="#4A3A1E" stroke-width=".8"/>',
        'boule_epineuse': f'<path d="M{x},{y-16} v9" stroke="{BOIS}" stroke-width="1"/><circle cx="{x}" cy="{y}" r="6" fill="#6B4A2A"/>' + ''.join(f'<path d="M{f(x+6*math.cos(a))},{f(y+6*math.sin(a))} l{f(2.5*math.cos(a))},{f(2.5*math.sin(a))}" stroke="#4A2E18" stroke-width="1"/>' for a in [i * .7 for i in range(9)]),
        'figue': f'<path d="M{x},{y-9} q-7,6 -6,12 q1,5 6,5 q5,0 6,-5 q1,-6 -6,-12z" fill="#6B3A5A" stroke="#3E1E32" stroke-width=".8"/>',
        'olive': f'<ellipse cx="{x}" cy="{y}" rx="4" ry="6" fill="#3B3A4A"/><ellipse cx="{x+8}" cy="{y+3}" rx="3.5" ry="5" fill="#6F7E3A"/>',
        'arbouse': f'<circle cx="{x}" cy="{y}" r="6.5" fill="#E2552E" stroke="#8A2A12" stroke-width=".8"/>' + ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r=".7" fill="#8A2A12"/>' for dx, dy in [(-3, -2), (2, -3), (3, 2), (-2, 3), (0, 0)]),
        'capsule': f'<path d="M{x},{y-9} q6,4 5,10 q-2,6 -5,7 q-3,-1 -5,-7 q-1,-6 5,-10z" fill="#8A6A3E" stroke="#4A3A1E" stroke-width=".8"/>',
        'cone_tulipe': f'<path d="M{x},{y+8} l-6,-14 l6,-6 l6,6z" fill="#B89A5A" stroke="#6E5A2A" stroke-width=".8"/>',
        'cone_magnolia': f'<ellipse cx="{x}" cy="{y}" rx="5" ry="8" fill="#B5654A" stroke="#6E2E1E" stroke-width=".8"/>' + ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="1.3" fill="#D63A2A"/>' for dx, dy in [(-2, -4), (2, -1), (-2, 2), (2, 4)]),
        'graine_ginkgo': f'<circle cx="{x}" cy="{y}" r="6" fill="#E0C25A" stroke="#9A7E22" stroke-width=".8"/>',
        'mure': ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="1.9" fill="#4A1E3A"/>' for dx, dy in [(0, -6), (-2, -3), (2, -3), (-2, 0), (2, 0), (0, 3), (-1, 6), (1, 6)]),
        'micocoule': f'<path d="M{x},{y-14} v8" stroke="{BOIS}" stroke-width="1"/><circle cx="{x}" cy="{y}" r="4.5" fill="#2E2A3A"/>',
        'lanterne': f'<path d="M{x},{y-10} q9,5 7,12 q-3,6 -7,7 q-4,-1 -7,-7 q-2,-7 7,-12z" fill="#D9A86A" stroke="#8A5A2A" stroke-width=".8"/><path d="M{x},{y-10} v19" stroke="#8A5A2A" stroke-width=".6"/>',
        'pompon': ''.join(f'<path d="M{x},{y+4} l{f(9*math.cos(a))},{f(9*math.sin(a))}" stroke="#E88AAE" stroke-width=".9"/>' for a in [-math.pi + i * .26 for i in range(13)]),
        'kaki': f'<circle cx="{x}" cy="{y+1}" r="7" fill="#E8862A" stroke="#9A4A12" stroke-width=".8"/><path d="M{x-4},{y-6} l4,2 l4,-2 l-1,3 l-6,0z" fill="#5E7A3A"/>',
        'grenade': f'<circle cx="{x}" cy="{y+1}" r="7" fill="#C0392B" stroke="#6E1C12" stroke-width=".8"/><path d="M{x-3},{y-6} l1,-4 l2,3 l2,-3 l1,4z" fill="#8A2A1E"/>',
        'cornouille': ''.join(f'<ellipse cx="{x+dx}" cy="{y+dy}" rx="2.6" ry="4" fill="#C0302B" stroke="#6E1C12" stroke-width=".5"/>' for dx, dy in [(-4, 0), (2, -2), (5, 4)]),
        'cone_rose': f'<circle cx="{x}" cy="{y}" r="6.5" fill="{B}" stroke="#4A2E18" stroke-width=".8"/>' + ''.join(f'<path d="M{x},{y} l{f(6.5*math.cos(a))},{f(6.5*math.sin(a))}" stroke="#4A2E18" stroke-width=".6"/>' for a in [i * 1.05 for i in range(6)]),
        'houblon': ''.join(f'<ellipse cx="{x}" cy="{y-8+k*5}" rx="{5-k*.6:.1f}" ry="3" fill="#D8D2A0" stroke="#8A8442" stroke-width=".6"/>' for k in range(4)),
        'baies_bleues': ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="2.8" fill="#4A5A7A" stroke="#2A3248" stroke-width=".5"/>' for dx, dy in [(-4, -2), (2, -4), (4, 2), (-2, 3)]),
        'baies_brunes': ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="3.2" fill="#A0522D" stroke="#5A2A12" stroke-width=".5"/>' for dx, dy in [(-4, -2), (3, -3), (1, 4)]),
        'capsule_euca': f'<path d="M{x-6},{y-5} h12 l-3,10 h-6z" fill="#8A9A9A" stroke="#4A5A5A" stroke-width=".8"/><path d="M{x-4},{y-5} l4,-3 l4,3" stroke="#4A5A5A" stroke-width=".8" fill="none"/>',
        'datte': ''.join(f'<ellipse cx="{x+dx}" cy="{y+dy}" rx="2" ry="3.2" fill="#E89A2A" stroke="#9A5A12" stroke-width=".4"/>' for dx, dy in [(-5, -2), (-1, 1), (3, -2), (6, 2), (1, 5)]),
        'grappe_ailee': f'<path d="M{x},{y-18} q2,12 0,26" stroke="{BOIS}" stroke-width=".8" fill="none"/>' + ''.join(f'<path d="M{x},{y-15+k*5} l-4,-1 l4,3 l4,-3z" fill="#B8C27A" stroke="#6E7A3A" stroke-width=".5"/>' for k in range(5)),
        'boule_verte': f'<path d="M{x},{y-16} v9" stroke="{BOIS}" stroke-width="1"/><circle cx="{x}" cy="{y}" r="6" fill="#7A8A4A" stroke="#4A5A2A" stroke-width=".8"/>',
        'fleur_rose': ''.join(f'<ellipse cx="{f(x+4*math.cos(a))}" cy="{f(y+4*math.sin(a))}" rx="3.4" ry="2.2" transform="rotate({f(a*57.3)} {f(x+4*math.cos(a))} {f(y+4*math.sin(a))})" fill="#F0A8C0" stroke="#B05A7A" stroke-width=".5"/>' for a in [i * 1.257 for i in range(5)]) + f'<circle cx="{x}" cy="{y}" r="1.6" fill="#E8C84A"/>',
        'boules_jaunes': ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="2.4" fill="#F2D23A" stroke="#B0961A" stroke-width=".4"/>' for dx, dy in [(-5, -3), (0, -5), (5, -2), (-3, 2), (3, 3), (-6, 5), (6, 6)]),
        'mouchoir': f'<path d="M{x},{y-14} v5" stroke="{BOIS}" stroke-width="1"/><path d="M{x-8},{y-8} q8,-2 16,0 q-2,10 -8,16 q-6,-6 -8,-16z" fill="#F4F4EE" stroke="#9A9A8A" stroke-width=".8"/>',
        'panache': ''.join(f'<path d="M{x},{y+8} q{f(dx/2)},-6 {dx},-14" stroke="#D8A8B8" stroke-width="1.2" fill="none"/>' for dx in (-9, -5, -2, 2, 5, 9)),
        'fruit_aile_tordu': f'<path d="M{x-8},{y+6} q4,-10 8,-12 q4,2 8,12 q-8,-4 -16,0z" fill="#D9B88A" stroke="#8A6A3E" stroke-width=".8"/>',
    }
    return [s[sorte]] if sorte in s else []


# ---------------------------------------------------------------- les 80 arbres
A = {
  'pinus-sylvestris': lambda: aiguilles_faisceaux(2, 18) + fruit('cone_pendant'),
  'pinus-pinaster': lambda: aiguilles_faisceaux(2, 38, 4) + fruit('cone_pendant'),
  'pinus-nigra': lambda: aiguilles_faisceaux(2, 28, 5, '#3E6A2A') + fruit('cone_pendant'),
  'pinus-pinea': lambda: aiguilles_faisceaux(2, 30, 4, '#7FA65A') + fruit('cone_rond'),
  'pinus-halepensis': lambda: aiguilles_faisceaux(2, 24, 5, '#9CC27A') + fruit('cone_pendant'),
  'pinus-cembra': lambda: aiguilles_faisceaux(5, 18, 4) + fruit('cone_dresse'),
  'picea-abies': lambda: isolees('brosse') + fruit('cone_pendant'),
  'abies-alba': lambda: isolees('peigne', bandes=True) + fruit('cone_dresse'),
  'pseudotsuga-menziesii': lambda: isolees('peigne', '#6E9A4E') + fruit('cone_bracte'),
  'larix-decidua': lambda: rosettes(False, '#9CC27A') + fruit('cone_dresse'),
  'cedrus-atlantica': lambda: rosettes(True, '#6E9A9A') + fruit('cone_dresse'),
  'cedrus-libani': lambda: rosettes(True, '#3E6A3A') + fruit('cone_dresse'),
  'taxus-baccata': lambda: isolees('if', '#2E5A2A') + fruit('arille'),
  'cupressus-sempervirens': lambda: ecailles('colonne', '#4E7A3A') + fruit('cone_rond'),
  'thuja-plicata': lambda: ecailles('plan', '#5E8A3E') + fruit('cone_dresse', 86, 86),
  'sequoiadendron-giganteum': lambda: ecailles('alene', '#6E9A8A') + fruit('cone_pendant'),
  'ginkgo-biloba': lambda: eventail() + fruit('graine_ginkgo'),
  'quercus-robur': lambda: feuille(50, 96, 84, 30, 'obovale', lobes=5, prof=.6, petiole=.03, base_coeur=True) + fruit('gland_queue'),
  'quercus-petraea': lambda: feuille(50, 96, 84, 28, 'ovale', lobes=6, prof=.5, petiole=.14) + fruit('gland'),
  'quercus-pubescens': lambda: feuille(50, 94, 74, 26, 'obovale', lobes=5, prof=.42, petiole=.1, coul='#A9C28A') + fruit('gland'),
  'quercus-ilex': lambda: feuille(50, 92, 70, 22, 'ovale', 'ondule', dents=6, coul='#5E7A4A') + fruit('gland'),
  'quercus-suber': lambda: feuille(50, 92, 70, 22, 'ovale', 'dente', dents=8, coul='#6E8A4E') + fruit('gland'),
  'quercus-rubra': lambda: feuille(50, 96, 86, 34, 'ovale', lobes=4, prof=.55, pointus=True, petiole=.12, coul='#C9553A') + fruit('gland'),
  'fagus-sylvatica': lambda: feuille(50, 94, 78, 30, 'ovale', 'ondule', dents=7, nerv=7) + fruit('faine'),
  'carpinus-betulus': lambda: feuille(50, 94, 78, 26, 'ovale', 'double', dents=18, nerv=11) + fruit('samare1'),
  'castanea-sativa': lambda: feuille(50, 96, 90, 22, 'lanceolee', 'epineux', dents=16, nerv=12) + fruit('bogue'),
  'corylus-avellana': lambda: feuille(50, 92, 72, 34, 'ronde', 'double', dents=16, nerv=6, base_coeur=True) + fruit('noisette'),
  'betula-pendula': lambda: feuille(50, 90, 66, 28, 'losange', 'double', dents=12, nerv=6) + fruit('chaton'),
  'betula-pubescens': lambda: feuille(50, 90, 60, 30, 'ovale', 'double', dents=12, nerv=6) + fruit('chaton'),
  'alnus-glutinosa': lambda: feuille(50, 92, 64, 34, 'obovale', 'double', dents=12, nerv=6, tronque=True) + fruit('strobile'),
  'fraxinus-excelsior': lambda: composee(50, 96, 86, 5, True, (17, 6), 'lanceolee', 'dente') + fruit('samare1'),
  'acer-pseudoplatanus': lambda: palmee(50, 92, 46, 5, False, .3, dents=4, ouverture=1.0) + fruit('samare2'),
  'acer-platanoides': lambda: palmee(50, 92, 46, 5, True, .34, ouverture=1.0) + fruit('samare2'),
  'acer-campestre': lambda: palmee(50, 90, 36, 5, False, .36, ouverture=1.0) + fruit('samare2'),
  'acer-monspessulanum': lambda: palmee(50, 86, 30, 3, False, .3, ouverture=.6) + fruit('samare2'),
  'acer-negundo': lambda: composee(50, 96, 70, 2, True, (24, 11), 'ovale', 'dente') + fruit('samare2'),
  'tilia-cordata': lambda: feuille(50, 92, 62, 34, 'coeur', 'dente', dents=16, asym=.25, base_coeur=True) + fruit('samare_ronde'),
  'tilia-platyphyllos': lambda: feuille(50, 94, 76, 40, 'coeur', 'dente', dents=18, asym=.25, base_coeur=True, coul='#A9C88A') + fruit('samare_ronde'),
  'ulmus-minor': lambda: feuille(50, 92, 66, 26, 'ovale', 'double', dents=14, asym=.45, nerv=9) + fruit('samare_ronde'),
  'ulmus-glabra': lambda: feuille(50, 96, 84, 34, 'obovale', 'double', dents=18, asym=.4, nerv=12) + fruit('samare_ronde'),
  'platanus-hispanica': lambda: palmee(50, 92, 46, 5, True, .3, dents=2, petiole=12, ouverture=.95) + fruit('boule'),
  'aesculus-hippocastanum': lambda: palmee_composee(50, 92, 7, 38, 12, ouverture=3.6, petiole=18) + fruit('marron'),
  'robinia-pseudoacacia': lambda: composee(50, 96, 84, 5, True, (13, 7), 'elliptique', 'entier', opposees=False) + fruit('gousse'),
  'laburnum-anagyroides': lambda: palmee_composee(50, 94, 3, 36, 15, 'entier', ouverture=1.6, petiole=24) + fruit('gousse'),
  'gleditsia-triacanthos': lambda: composee(50, 96, 86, 7, False, (9, 4), 'elliptique', 'entier', sessile=True) + fruit('gousse_longue'),
  'styphnolobium-japonicum': lambda: composee(50, 96, 84, 5, True, (12, 6), 'ovale', 'entier', opposees=False) + fruit('gousse_chapelet'),
  'cercis-siliquastrum': lambda: feuille(50, 92, 62, 36, 'ronde', base_coeur=True, nerv=5, coul='#8FB47A') + fruit('gousse_violette'),
  'populus-nigra': lambda: feuille(50, 92, 70, 34, 'triangle', 'crenele', dents=16, petiole=.25) + fruit('chaton'),
  'populus-tremula': lambda: feuille(50, 90, 60, 32, 'ronde', 'crenele', dents=9, petiole=.3) + fruit('chaton'),
  'populus-alba': lambda: palmee(50, 88, 34, 5, False, .25, petiole=14, coul='#B8C9A8', ouverture=.8) + fruit('chaton'),
  'salix-alba': lambda: feuille(50, 96, 86, 13, 'lanceolee', 'dente', dents=24, nerv=10, coul='#A8B89A') + fruit('chaton'),
  'salix-babylonica': lambda: feuille(50, 96, 88, 11, 'lanceolee', 'dente', dents=26, nerv=10) + fruit('chaton'),
  'salix-caprea': lambda: feuille(50, 92, 70, 30, 'elliptique', 'ondule', dents=9, nerv=7, coul='#95B07A') + fruit('chaton'),
  'prunus-avium': lambda: feuille(50, 96, 86, 30, 'obovale', 'double', dents=20, nerv=9) + fruit('cerise'),
  'prunus-cerasifera': lambda: feuille(50, 88, 56, 24, 'ovale', 'crenele', dents=14) + fruit('prune'),
  'prunus-laurocerasus': lambda: feuille(50, 96, 88, 28, 'elliptique', 'entier', nerv=8, coul='#3E6A2A') + fruit('baies_noires'),
  'malus-sylvestris': lambda: feuille(50, 90, 64, 30, 'ovale', 'crenele', dents=14) + fruit('pomme'),
  'pyrus-pyraster': lambda: feuille(50, 90, 66, 28, 'ronde', 'crenele', dents=16, petiole=.35) + fruit('poire'),
  'sorbus-aucuparia': lambda: composee(50, 96, 86, 6, True, (13, 4.5), 'lanceolee', 'dente', sessile=True) + fruit('baies_rouges'),
  'sorbus-torminalis': lambda: palmee(50, 90, 38, 5, True, .32, ouverture=.75, petiole=14) + fruit('baies_rouges'),
  'sorbus-aria': lambda: feuille(50, 92, 72, 34, 'ovale', 'double', dents=14, nerv=9, coul='#B9CBA8') + fruit('baies_rouges'),
  'sorbus-domestica': lambda: composee(50, 96, 86, 7, True, (11, 4), 'lanceolee', 'dente', sessile=True) + fruit('poire'),
  'crataegus-monogyna': lambda: feuille(50, 90, 60, 30, 'obovale', lobes=3, prof=.62, petiole=.12) + fruit('baies_rouges'),
  'mespilus-germanica': lambda: feuille(50, 96, 86, 26, 'lanceolee', 'entier', nerv=10, coul='#7FA06A') + fruit('nefle'),
  'juglans-regia': lambda: composee(50, 96, 84, 3, True, (24, 11), 'elliptique', 'entier') + fruit('noix'),
  'juglans-nigra': lambda: composee(50, 96, 86, 7, False, (15, 5), 'lanceolee', 'dente') + fruit('noix'),
  'ilex-aquifolium': lambda: feuille(50, 92, 66, 28, 'elliptique', 'epineux', dents=5, coul='#2E5A2A') + fruit('baies_rouges'),
  'laurus-nobilis': lambda: feuille(50, 94, 76, 22, 'lanceolee', 'ondule', dents=6, coul='#5E7A4A') + fruit('baies_noires'),
  'olea-europaea': lambda: feuille(50, 94, 76, 12, 'lanceolee', coul='#8FA08A', nerv=0) + fruit('olive'),
  'ficus-carica': lambda: palmee(50, 90, 44, 5, False, .42, petiole=12, coul='#7FA65A', rond_base=True, ouverture=.95) + fruit('figue'),
  'morus-alba': lambda: feuille(50, 92, 70, 34, 'coeur', 'dente', dents=14, base_coeur=True, coul='#8FBF6A') + fruit('mure'),
  'celtis-australis': lambda: feuille(50, 94, 80, 24, 'acuminee', 'dente', dents=14, asym=.35, nerv=5) + fruit('micocoule'),
  'arbutus-unedo': lambda: feuille(50, 92, 68, 22, 'elliptique', 'dente', dents=16, coul='#3E6A3A') + fruit('arbouse'),
  'sambucus-nigra': lambda: composee(50, 96, 80, 2, True, (26, 9), 'lanceolee', 'dente') + fruit('baies_noires'),
  'ailanthus-altissima': lambda: composee(50, 98, 90, 7, True, (13, 5), 'lanceolee', 'entier') + fruit('fruit_aile_tordu'),
  'magnolia-grandiflora': lambda: feuille(50, 96, 90, 32, 'elliptique', nerv=9, coul='#2E5A2A') + fruit('cone_magnolia'),
  'liriodendron-tulipifera': lambda: palmee(50, 90, 40, 4, False, .22, petiole=14, ouverture=.7) + fruit('cone_tulipe'),
  'liquidambar-styraciflua': lambda: palmee(50, 92, 44, 5, True, .45, dents=3, petiole=12, ouverture=1.0) + fruit('boule_epineuse'),
  'paulownia-tomentosa': lambda: feuille(50, 96, 88, 44, 'coeur', base_coeur=True, nerv=6, coul='#A9C88A') + fruit('capsule'),
  'catalpa-bignonioides': lambda: feuille(50, 96, 86, 42, 'coeur', base_coeur=True, nerv=6) + fruit('gousse_longue'),
  'tilia-x-europaea': lambda: feuille(50, 92, 66, 36, 'coeur', 'dente', dents=16, asym=.25, base_coeur=True) + fruit('samare_ronde'),
  'tilia-tomentosa': lambda: feuille(50, 92, 66, 38, 'coeur', 'dente', dents=16, asym=.2, base_coeur=True, coul='#C8D4BC') + fruit('samare_ronde'),
  'acer-saccharinum': lambda: palmee(50, 92, 46, 5, True, .6, dents=5, ouverture=1.0, coul='#A9C2A0') + fruit('samare2'),
  'aesculus-x-carnea': lambda: palmee_composee(50, 92, 5, 38, 13, ouverture=3.0, petiole=18, coul='#6E9A4E') + fruit('fleur_rose'),
  'populus-x-canadensis': lambda: feuille(50, 92, 66, 40, 'triangle', 'crenele', dents=18, petiole=.25) + fruit('chaton'),
  'populus-nigra-italica': lambda: feuille(50, 90, 56, 38, 'losange', 'crenele', dents=14, petiole=.28) + fruit('chaton'),
  'corylus-colurna': lambda: feuille(50, 92, 72, 34, 'coeur', 'double', dents=16, nerv=6, base_coeur=True) + fruit('noisette'),
  'alnus-cordata': lambda: feuille(50, 92, 64, 34, 'coeur', 'dente', dents=18, base_coeur=True, coul='#5E8A3E') + fruit('strobile'),
  'morus-nigra': lambda: feuille(50, 92, 70, 36, 'coeur', 'dente', dents=14, base_coeur=True, coul='#7FA65A') + fruit('mure'),
  'koelreuteria-paniculata': lambda: composee(50, 96, 84, 4, True, (18, 8), 'ovale', 'dente') + fruit('lanterne'),
  'albizia-julibrissin': lambda: bipennee() + fruit('pompon'),
  'lagerstroemia-indica': lambda: feuille(50, 88, 52, 26, 'elliptique', petiole=.04, nerv=5) + fruit('capsule'),
  'cupressus-x-leylandii': lambda: ecailles('plan', '#3E6A3A') + fruit('cone_rond'),
  'thuja-occidentalis': lambda: ecailles('plan', '#8AA85A') + fruit('cone_dresse', 86, 86),
  'chamaecyparis-lawsoniana': lambda: ecailles('plan', '#5E8A6A') + fruit('cone_rond'),
  'prunus-lusitanica': lambda: feuille(50, 94, 80, 28, 'elliptique', 'dente', dents=20, nerv=7, coul='#3E6A2A') + fruit('baies_noires'),
  'prunus-serrulata': lambda: feuille(50, 96, 86, 30, 'acuminee', 'double', dents=22, nerv=9) + fruit('fleur_rose'),
  'malus-domestica': lambda: feuille(50, 90, 66, 32, 'ovale', 'crenele', dents=14, coul='#8FB07A') + fruit('pomme'),
  'pyrus-communis': lambda: feuille(50, 90, 62, 32, 'ronde', 'crenele', dents=18, petiole=.35, coul='#6E9A4E') + fruit('poire'),
  'ostrya-carpinifolia': lambda: feuille(50, 94, 76, 26, 'ovale', 'double', dents=20, nerv=12) + fruit('houblon'),
  'fraxinus-ornus': lambda: composee(50, 96, 82, 3, True, (20, 8), 'ovale', 'dente') + fruit('samare1'),
  'quercus-cerris': lambda: feuille(50, 96, 84, 26, 'ovale', lobes=6, prof=.45, pointus=True, petiole=.1) + fruit('gland'),
  'quercus-pyrenaica': lambda: feuille(50, 96, 84, 32, 'obovale', lobes=5, prof=.7, petiole=.08, coul='#A9BC8A') + fruit('gland'),
  'prunus-padus': lambda: feuille(50, 94, 76, 30, 'obovale', 'dente', dents=24, nerv=8) + fruit('baies_noires'),
  'prunus-serotina': lambda: feuille(50, 94, 80, 22, 'lanceolee', 'crenele', dents=24, nerv=9, coul='#4E7A3A') + fruit('baies_noires'),
  'ulmus-laevis': lambda: feuille(50, 94, 78, 32, 'obovale', 'double', dents=18, asym=.6, nerv=12) + fruit('samare_ronde'),
  'pinus-uncinata': lambda: aiguilles_faisceaux(2, 16, 5, '#3E6A2A') + fruit('cone_pendant'),
  'pinus-strobus': lambda: aiguilles_faisceaux(5, 30, 4, '#8AB0A0') + fruit('cone_pendant'),
  'abies-nordmanniana': lambda: isolees('brosse', '#2E5A2A') + fruit('cone_dresse'),
  'abies-grandis': lambda: isolees('peigne', '#4E8A3E', bandes=True) + fruit('cone_dresse'),
  'picea-sitchensis': lambda: isolees('brosse', '#6E9A9A') + fruit('cone_pendant'),
  'larix-kaempferi': lambda: rosettes(False, '#7FA6A0') + fruit('cone_rose'),
  'alnus-incana': lambda: feuille(50, 92, 66, 30, 'ovale', 'double', dents=14, nerv=8, coul='#A9BCA0') + fruit('strobile'),
  'acer-opalus': lambda: palmee(50, 90, 38, 5, False, .2, ouverture=.9) + fruit('samare2'),
  'sorbus-latifolia': lambda: palmee(50, 90, 36, 7, True, .14, ouverture=.75, petiole=12, coul='#A9BCA0') + fruit('baies_brunes'),
  'sorbus-intermedia': lambda: feuille(50, 92, 70, 30, 'ovale', lobes=5, prof=.28, pointus=True, coul='#A9BCA0') + fruit('baies_rouges'),
  'juniperus-oxycedrus': lambda: isolees('peigne', '#6E8A5A', bandes=True) + fruit('baies_brunes'),
  'juniperus-thurifera': lambda: ecailles('colonne', '#6E8A5A') + fruit('baies_bleues'),
  'cupressus-arizonica': lambda: ecailles('colonne', '#8AA0A8') + fruit('cone_rond'),
  'pistacia-terebinthus': lambda: composee(50, 96, 80, 4, True, (16, 7), 'elliptique', 'entier') + fruit('baies_rouges'),
  'ceratonia-siliqua': lambda: composee(50, 96, 78, 3, False, (20, 13), 'ronde', 'entier', coul='#4E7A3A') + fruit('gousse'),
  'phillyrea-latifolia': lambda: feuille(50, 90, 60, 24, 'ovale', 'dente', dents=12, coul='#3E6A3A') + fruit('baies_bleues'),
  'quercus-coccifera': lambda: feuille(50, 88, 50, 26, 'ovale', 'epineux', dents=5, coul='#5E8A3E') + fruit('gland'),
  'prunus-mahaleb': lambda: feuille(50, 88, 52, 34, 'ronde', 'crenele', dents=14, coul='#5E8A3E') + fruit('baies_noires'),
  'acacia-dealbata': lambda: bipennee(coul='#9AB0B8') + fruit('boules_jaunes'),
  'eucalyptus-globulus': lambda: feuille(50, 98, 94, 16, 'lanceolee', ang=.18, coul='#8FA8A0', nerv=6) + fruit('capsule_euca'),
  'trachycarpus-fortunei': lambda: palme_eventail() + fruit('baies_bleues'),
  'phoenix-canariensis': lambda: palme_plume() + fruit('datte'),
  'eriobotrya-japonica': lambda: feuille(50, 98, 94, 30, 'obovale', 'dente', dents=12, nerv=12, coul='#4E7A3A') + fruit('prune'),
  'diospyros-kaki': lambda: feuille(50, 94, 80, 40, 'elliptique', nerv=6, coul='#5E8A3E') + fruit('kaki'),
  'punica-granatum': lambda: feuille(50, 90, 56, 16, 'lanceolee', nerv=0, coul='#5E8A3E') + fruit('grenade'),
  'sequoia-sempervirens': lambda: isolees('peigne', '#4E7A3A', bandes=True) + fruit('cone_rond'),
  'metasequoia-glyptostroboides': lambda: isolees('peigne', '#9CC27A') + fruit('cone_rond'),
  'taxodium-distichum': lambda: isolees('peigne', '#8AB06A') + fruit('cone_rond'),
  'cryptomeria-japonica': lambda: ecailles('alene', '#4E7A3A') + fruit('cone_rond'),
  'araucaria-araucana': lambda: araucaria() + fruit('cone_rond'),
  'cedrus-deodara': lambda: rosettes(True, '#5E8A6A') + fruit('cone_dresse'),
  'quercus-palustris': lambda: feuille(50, 94, 76, 34, 'ovale', lobes=3, prof=.72, pointus=True, petiole=.14) + fruit('gland'),
  'quercus-coccinea': lambda: feuille(50, 96, 82, 36, 'ovale', lobes=3, prof=.8, pointus=True, petiole=.14, coul='#C0392B') + fruit('gland'),
  'pterocarya-fraxinifolia': lambda: composee(50, 98, 92, 8, True, (13, 4.5), 'lanceolee', 'dente', sessile=True) + fruit('grappe_ailee'),
  'zelkova-serrata': lambda: feuille(50, 92, 70, 26, 'acuminee', 'dente', dents=10, nerv=9) + fruit('micocoule'),
  'ulmus-pumila': lambda: feuille(50, 84, 44, 18, 'elliptique', 'dente', dents=14, nerv=7) + fruit('samare_ronde'),
  'celtis-occidentalis': lambda: feuille(50, 94, 74, 30, 'ovale', 'dente', dents=10, asym=.25, nerv=5) + fruit('micocoule'),
  'nyssa-sylvatica': lambda: feuille(50, 92, 66, 30, 'obovale', nerv=6, coul='#C9553A') + fruit('baies_bleues'),
  'parrotia-persica': lambda: feuille(50, 92, 68, 32, 'obovale', 'ondule', dents=5, asym=.3, nerv=6, coul='#C9A03A') + fruit('capsule'),
  'davidia-involucrata': lambda: feuille(50, 94, 76, 40, 'coeur', 'dente', dents=12, base_coeur=True, nerv=7) + fruit('mouchoir'),
  'magnolia-x-soulangeana': lambda: feuille(50, 96, 86, 36, 'obovale', nerv=7) + fruit('fleur_rose'),
  'cotinus-coggygria': lambda: feuille(50, 88, 50, 34, 'ronde', petiole=.3, nerv=6, coul='#8A5A6A') + fruit('panache'),
  'cornus-mas': lambda: feuille(50, 92, 66, 30, 'elliptique', nerv=5) + fruit('cornouille'),
}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for sid, dessin in A.items():
        corps = '\n'.join(dessin())
        open(os.path.join(OUT, sid + '.svg'), 'w', encoding='utf-8').write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-5 -5 110 110">\n{corps}\n</svg>\n')
    print(len(A), 'schémas')
