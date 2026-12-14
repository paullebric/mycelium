"""Schémas de Mue : silhouette vue de dessus de chaque espèce (tortue, lézard, serpent, grenouille ou crapaud,
triton ou salamandre) avec sa couleur et son dessin. Format des schémas de mycélium (SVG, viewBox -5 -5 110 110).
Écrit mue/data/schemas/<id>.svg.  Usage : python3 mue/scripts/schemas.py"""
import math, os

ICI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ICI, '..', 'data', 'schemas')
TRAIT = '#2A2E2A'


def f(x): return f'{x:.1f}'


def chemin(pts, ferme=True):
    return 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts) + (' Z' if ferme else '')


def lisse(pts, ferme=True):
    """Courbe lissée (Catmull-Rom) passant par les points."""
    n = len(pts); o = f'M{f(pts[0][0])},{f(pts[0][1])}'
    rng = range(n) if ferme else range(n - 1)
    for i in rng:
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        if not ferme:
            p0 = pts[max(i - 1, 0)]; p3 = pts[min(i + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        o += f' C{f(c1[0])},{f(c1[1])} {f(c2[0])},{f(c2[1])} {f(p2[0])},{f(p2[1])}'
    return o + (' Z' if ferme else '')


def corps_le_long(axe, largeur):
    """Contour d'un corps allongé : axe = points du museau à la queue, largeur(t) = demi-largeur."""
    g, d = [], []
    n = len(axe)
    for i, (x, y) in enumerate(axe):
        a, b = axe[max(i - 1, 0)], axe[min(i + 1, n - 1)]
        ang = math.atan2(b[1] - a[1], b[0] - a[0]); w = largeur(i / (n - 1))
        g.append((x - w * math.sin(ang), y + w * math.cos(ang))); d.append((x + w * math.sin(ang), y - w * math.cos(ang)))
    return g + d[::-1]


def oeil(x, y, r=1.8, fente=False):
    o = f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="#F4E9C8" stroke="{TRAIT}" stroke-width=".6"/>'
    if fente: o += f'<path d="M{f(x)},{f(y - r * .8)} L{f(x)},{f(y + r * .8)}" stroke="{TRAIT}" stroke-width=".9"/>'
    else: o += f'<circle cx="{f(x)}" cy="{f(y)}" r="{r * .5:.1f}" fill="{TRAIT}"/>'
    return o


# ---------------------------------------------------------------- serpent
def serpent(coul, motif='uni', motif_coul='#2A2A2A', vipere=False, ventre=None, taille=1.0, collier=None):
    axe = []
    for i in range(60):
        t = i / 59
        axe.append((14 + 74 * t, 50 + 22 * math.sin(t * 2 * math.pi * 1.25) * (1 - .35 * t)))
    larg = lambda t: (5.6 if t < .05 else (7.4 if vipere and t < .09 else 6.4) * (1 - .78 * max(0, t - .72) / .28)) * taille
    pts = corps_le_long(axe, larg)
    o = [f'<path d="{lisse(pts)}" fill="{coul}" stroke="{TRAIT}" stroke-width="1"/>']
    for k in range(3, 56, 3):
        x, y = axe[k]; a = math.atan2(axe[k + 1][1] - axe[k - 1][1], axe[k + 1][0] - axe[k - 1][0]); w = larg(k / 59) * .75
        nx, ny = -math.sin(a), math.cos(a)
        if motif == 'zigzag':
            s = 1 if (k // 3) % 2 else -1
            o.append(f'<path d="M{f(x - w * nx * s * .8)},{f(y - w * ny * s * .8)} L{f(axe[k + 2][0] + w * nx * s * .8)},{f(axe[k + 2][1] + w * ny * s * .8)}" stroke="{motif_coul}" stroke-width="2.6" stroke-linecap="round"/>')
        elif motif == 'barres' and k % 6 == 0:
            o.append(f'<path d="M{f(x - w * nx)},{f(y - w * ny)} L{f(x + w * nx)},{f(y + w * ny)}" stroke="{motif_coul}" stroke-width="2.2"/>')
        elif motif == 'points' and k % 6 == 3:
            o.append(f'<circle cx="{f(x + w * .55 * nx)}" cy="{f(y + w * .55 * ny)}" r="1.3" fill="{motif_coul}"/><circle cx="{f(x - w * .55 * nx)}" cy="{f(y - w * .55 * ny)}" r="1.3" fill="{motif_coul}"/>')
        elif motif == 'bandes':
            for s in (-.45, .45):
                o.append(f'<circle cx="{f(x + w * s * nx)}" cy="{f(y + w * s * ny)}" r="1.5" fill="{motif_coul}"/>')
        elif motif == 'damier' and k % 3 == 0:
            s = .5 if (k // 3) % 2 else -.5
            o.append(f'<rect x="{f(x + w * s * nx - 1.6)}" y="{f(y + w * s * ny - 1.6)}" width="3.2" height="3.2" fill="{motif_coul}"/>')
        elif motif == 'jaune' and k % 3 == 0:
            o.append(f'<path d="M{f(x - w * .7 * nx)},{f(y - w * .7 * ny)} L{f(x + w * .7 * nx)},{f(y + w * .7 * ny)}" stroke="{motif_coul}" stroke-width="1.4" stroke-dasharray="1.5 1.2"/>')
    hx, hy = axe[0]
    if collier:
        x, y = axe[5]; motif_coul = collier
        o.append(f'<path d="M{f(x)},{f(y - 6.5)} L{f(x)},{f(y + 6.5)}" stroke="{motif_coul}" stroke-width="3"/><path d="M{f(x + 2.4)},{f(y - 6.5)} L{f(x + 2.4)},{f(y + 6.5)}" stroke="{TRAIT}" stroke-width="1.6"/>')
    # tête
    if vipere:
        o.append(f'<path d="M{f(hx - 4)},{f(hy)} L{f(hx + 4)},{f(hy - 7.5)} L{f(hx + 9)},{f(hy)} L{f(hx + 4)},{f(hy + 7.5)} Z" fill="{coul}" stroke="{TRAIT}" stroke-width="1"/>')
        o.append(oeil(hx + 2, hy - 3.6, 1.8, True) + oeil(hx + 2, hy + 3.6, 1.8, True))
    else:
        o.append(f'<ellipse cx="{f(hx + 1)}" cy="{f(hy)}" rx="7" ry="5.4" fill="{coul}" stroke="{TRAIT}" stroke-width="1"/>')
        o.append(oeil(hx, hy - 3, 1.7) + oeil(hx, hy + 3, 1.7))
    o.append(f'<path d="M{f(hx - 6)},{f(hy)} l-5,0 l-2,-2 M{f(hx - 11)},{f(hy)} l-2,2" stroke="#C0392B" stroke-width=".9" fill="none"/>')
    return o


# ---------------------------------------------------------------- lézard
def lezard(coul, motif='uni', motif_coul='#2A2A2A', taille=1.0, gecko=False, flancs=None, sans_pattes=False, mini_pattes=False):
    s = taille
    axe = [(50, 10 + i * 85 / 39) for i in range(40)]
    larg = lambda t: s * (5 if t < .06 else 7.5 if t < .14 else 9.5 if t < .42 else 9.5 * (1 - (t - .42) / .58 * .92)) * (1.15 if gecko and t < .42 else 1) * (.62 if sans_pattes else 1)
    o = []
    # pattes
    if not sans_pattes:
        for (t, dy) in ((.17, -1), (.38, 1)):
            y = 10 + 85 * t
            for sx in (-1, 1):
                L = (13 if not mini_pattes else 5) * s
                k = (50 + sx * 7 * s, y); j = (50 + sx * (7 * s + L * .6), y - 4 * dy); p = (50 + sx * (7 * s + L), y + 4)
                o.append(f'<path d="M{f(k[0])},{f(k[1])} L{f(j[0])},{f(j[1])} L{f(p[0])},{f(p[1])}" stroke="{coul}" stroke-width="{3.6 * s if not mini_pattes else 2}" stroke-linecap="round" fill="none"/>')
                o.append(f'<path d="M{f(k[0])},{f(k[1])} L{f(j[0])},{f(j[1])} L{f(p[0])},{f(p[1])}" stroke="{TRAIT}" stroke-width=".6" fill="none" opacity=".6"/>')
                for dd in (-1, 0, 1) if not mini_pattes else (-1, 0, 1):
                    q = (p[0] + sx * 3.4 * s, p[1] + dd * 2.6 * s)
                    o.append(f'<path d="M{f(p[0])},{f(p[1])} L{f(q[0])},{f(q[1])}" stroke="{coul}" stroke-width="{1.4 * s}" stroke-linecap="round"/>')
                    if gecko: o.append(f'<circle cx="{f(q[0])}" cy="{f(q[1])}" r="{1.3 * s:.1f}" fill="{coul}" stroke="{TRAIT}" stroke-width=".4"/>')
    pts = corps_le_long(axe, larg)
    o.append(f'<path d="{lisse(pts)}" fill="{coul}" stroke="{TRAIT}" stroke-width="1"/>')
    if flancs:
        for sx in (-1, 1):
            o.append(f'<path d="M{f(50 + sx * 6 * s)},22 Q{f(50 + sx * 9 * s)},34 {f(50 + sx * 6 * s)},46" stroke="{flancs}" stroke-width="{2.6 * s}" fill="none" stroke-linecap="round"/>')
    for i in range(6, 36, 2):
        x, y = axe[i]; w = larg(i / 39)
        if motif == 'raies':
            for sx in (-.45, .45): o.append(f'<circle cx="{f(x + sx * w)}" cy="{f(y)}" r=".9" fill="{motif_coul}"/>')
        elif motif == 'reseau' and i % 4 == 2:
            o.append(f'<path d="M{f(x - w * .7)},{f(y)} L{f(x)},{f(y + 2.4)} L{f(x + w * .7)},{f(y)}" stroke="{motif_coul}" stroke-width=".9" fill="none"/>')
        elif motif == 'ocelles' and i % 4 == 2 and i < 18:
            for sx in (-.7, .7): o.append(f'<circle cx="{f(x + sx * w)}" cy="{f(y)}" r="{1.6 * s:.1f}" fill="#3A7BD5" stroke="{TRAIT}" stroke-width=".5"/>')
        elif motif == 'ligne':
            o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r=".9" fill="{motif_coul}"/>')
        elif motif == 'tubercules' and i % 3 == 0:
            for sx in (-.5, 0, .5): o.append(f'<circle cx="{f(x + sx * w)}" cy="{f(y)}" r=".9" fill="{motif_coul}"/>')
        elif motif == 'taches' and i % 3 == 0:
            for sx in (-.4, .4): o.append(f'<circle cx="{f(x + sx * w)}" cy="{f(y + (1 if sx > 0 else -1))}" r="1" fill="{motif_coul}"/>')
    hx, hy = axe[1]
    o.append(oeil(hx - 3.2 * s, hy + 2, 1.5 * s) + oeil(hx + 3.2 * s, hy + 2, 1.5 * s))
    return o


# ---------------------------------------------------------------- tortue
def tortue(coul, motif='points', motif_coul='#E8C440', terrestre=False, tache_oeil=None):
    o = []
    for (x, y, a) in ((26, 34, -40), (74, 34, 40), (28, 74, -140), (72, 74, 140)):
        rx, ry = (7, 5) if terrestre else (8, 4)
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({a} {x} {y})" fill="#7A6A4A" stroke="{TRAIT}" stroke-width=".8"/>')
    o.append('<path d="M50,84 L50,95" stroke="#7A6A4A" stroke-width="3" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="50" cy="16" rx="7" ry="8" fill="#7A6A4A" stroke="{TRAIT}" stroke-width=".8"/>')
    o.append(oeil(46, 13, 1.4) + oeil(54, 13, 1.4))
    if tache_oeil:
        for x in (42.5, 57.5): o.append(f'<ellipse cx="{x}" cy="18" rx="1.6" ry="3" fill="{tache_oeil}"/>')
    o.append(f'<ellipse cx="50" cy="54" rx="{27 if terrestre else 29}" ry="33" fill="{coul}" stroke="{TRAIT}" stroke-width="1.2"/>')
    if terrestre:
        for (x, y) in ((50, 42), (50, 56), (50, 70), (37, 48), (63, 48), (37, 64), (63, 64)):
            o.append(f'<path d="M{x - 6},{y} L{x - 3},{y - 6} L{x + 3},{y - 6} L{x + 6},{y} L{x + 3},{y + 6} L{x - 3},{y + 6} Z" fill="{motif_coul}" stroke="{TRAIT}" stroke-width="1.2"/>')
    else:
        for i in range(26):
            a = i * 2.4; r = 6 + (i * 37 % 23)
            x, y = 50 + r * math.cos(a), 54 + r * 1.25 * math.sin(a)
            if motif == 'points': o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="1.1" fill="{motif_coul}"/>')
            elif motif == 'rayures' and i % 3 == 0: o.append(f'<path d="M{f(x - 2)},{f(y)} l4,2" stroke="{motif_coul}" stroke-width="1.2"/>')
        o.append(f'<path d="M50,24 L50,84 M34,36 L66,36 M28,54 L72,54 M34,72 L66,72" stroke="{TRAIT}" stroke-width=".6" opacity=".5"/>')
    return o


# ---------------------------------------------------------------- grenouille / crapaud
def anoure(coul, motif='uni', motif_coul='#2A2A2A', crapaud=False, ventouses=False, pupille_fente=False, ventre=None, aplati=False):
    o = []
    jambe = '#000'
    for sx in (-1, 1):  # pattes arrière repliées
        o.append(f'<path d="M{50 + sx * 10},70 Q{50 + sx * 36},72 {50 + sx * 30},88 Q{50 + sx * 20},92 {50 + sx * 30},96" stroke="{coul}" stroke-width="{8 if crapaud else 7}" fill="none" stroke-linecap="round"/>')
        o.append(f'<path d="M{50 + sx * 30},96 l{sx * 8},3 M{50 + sx * 30},96 l{sx * 6},6 M{50 + sx * 30},96 l{sx * 2},7" stroke="{coul}" stroke-width="2" stroke-linecap="round"/>')
        if aplati:
            o.append(f'<path d="M{50 + sx * 32},96 l{sx * 4},-1" stroke="#1A1A1A" stroke-width="1.6"/>')
        o.append(f'<path d="M{50 + sx * 12},40 Q{50 + sx * 26},44 {50 + sx * 24},56" stroke="{coul}" stroke-width="5" fill="none" stroke-linecap="round"/>')
        for dd in (-1, 0, 1):
            q = (50 + sx * 24 + sx * 3 + dd * 2, 60)
            o.append(f'<path d="M{50 + sx * 24},56 L{f(q[0])},{q[1]}" stroke="{coul}" stroke-width="1.6" stroke-linecap="round"/>')
            if ventouses: o.append(f'<circle cx="{f(q[0])}" cy="{q[1]}" r="1.7" fill="{coul}" stroke="{TRAIT}" stroke-width=".4"/>')
    ry = 27 if not aplati else 24
    o.append(f'<ellipse cx="50" cy="52" rx="{22 if crapaud else 19}" ry="{ry}" fill="{coul}" stroke="{TRAIT}" stroke-width="1.1"/>')
    o.append(f'<path d="M{34 if crapaud else 36},34 Q50,14 {66 if crapaud else 64},34" fill="{coul}" stroke="{TRAIT}" stroke-width="1.1"/>')
    for i in range(22):
        a = i * 2.39; r = 3 + (i * 31 % 17)
        x, y = 50 + r * math.cos(a), 54 + r * 1.3 * math.sin(a)
        if motif == 'verrues': o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="1.4" fill="{motif_coul}" opacity=".8"/>')
        elif motif == 'taches' and i % 2 == 0: o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="2.6" fill="{motif_coul}"/>')
        elif motif == 'points' and i % 2 == 0: o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="1.1" fill="{motif_coul}"/>')
        elif motif == 'ocelles' and i % 3 == 0: o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="2.6" fill="{motif_coul}" stroke="#F4E9C8" stroke-width=".8"/>')
    if motif == 'ligne': o.append(f'<path d="M50,32 L50,76" stroke="{motif_coul}" stroke-width="2"/>')
    if motif == 'masque':
        for sx in (-1, 1): o.append(f'<path d="M{50 + sx * 8},28 L{50 + sx * 16},38" stroke="{motif_coul}" stroke-width="3.4" stroke-linecap="round"/>')
    if motif == 'bande':
        for sx in (-1, 1): o.append(f'<path d="M{50 + sx * 9},30 Q{50 + sx * 19},50 {50 + sx * 15},72" stroke="{motif_coul}" stroke-width="2" fill="none"/>')
    if motif == 'bande_courte':
        for sx in (-1, 1): o.append(f'<path d="M{50 + sx * 9},30 L{50 + sx * 16},42" stroke="{motif_coul}" stroke-width="2"/>')
    if crapaud:
        for sx in (-1, 1): o.append(f'<ellipse cx="{50 + sx * 11}" cy="38" rx="3" ry="5" fill="{motif_coul if motif == "verrues" else coul}" stroke="{TRAIT}" stroke-width=".6" opacity=".9"/>')
    o.append(oeil(42, 30, 3, pupille_fente) + oeil(58, 30, 3, pupille_fente))
    if ventre:
        o.append(f'<path d="M30,96 L36,90" stroke="{ventre}" stroke-width="3"/>')
    return o


# ---------------------------------------------------------------- triton / salamandre
def urodele(coul, motif='uni', motif_coul='#E8C440', crete=False, trapu=False, ventre=None, palme=False):
    axe = [(50, 8 + i * 88 / 39) for i in range(40)]
    larg = lambda t: (6 if t < .07 else 7 if t < .12 else (8.6 if trapu else 7.2) if t < .45 else (7.2 if trapu else 6) * (1 - (t - .45) / .55 * .9))
    o = []
    for (t, dy) in ((.16, -1), (.42, 1)):
        y = 8 + 88 * t
        for sx in (-1, 1):
            k = (50 + sx * 6, y); p = (50 + sx * 17, y + 5 * dy)
            o.append(f'<path d="M{f(k[0])},{f(k[1])} L{f(p[0])},{f(p[1])}" stroke="{coul}" stroke-width="3.4" stroke-linecap="round"/>')
            for dd in (-1, 0, 1):
                o.append(f'<path d="M{f(p[0])},{f(p[1])} l{sx * 3},{dd * 2.4}" stroke="{coul}" stroke-width="1.3" stroke-linecap="round"/>')
            if palme and dy > 0: o.append(f'<path d="M{f(p[0])},{f(p[1])} l{sx * 3},-2.4 l0,4.8 z" fill="#1A1A1A"/>')
    pts = corps_le_long(axe, larg)
    o.append(f'<path d="{lisse(pts)}" fill="{coul}" stroke="{TRAIT}" stroke-width="1"/>')
    if ventre:
        o.append(f'<path d="M{50 - 4},24 L{50 + 4},24 L{50 + 3},48 L{50 - 3},48 Z" fill="{ventre}" opacity=".0"/>')
        for sx in (-1, 1): o.append(f'<path d="M{50 + sx * 6.5},22 L{50 + sx * 6.5},50" stroke="{ventre}" stroke-width="1.6"/>')
    if crete:
        o.append(f'<path d="{lisse([(50, 18), (50, 50), (50, 92)], False)}" stroke="{TRAIT}" stroke-width="1.8" stroke-dasharray="2 1.4" fill="none"/>')
    for i in range(5, 36, 3):
        x, y = axe[i]; w = larg(i / 39)
        if motif == 'taches_jaunes':
            for sx in (-.45, .45):
                o.append(f'<ellipse cx="{f(x + sx * w)}" cy="{f(y + (2 if sx > 0 else 0))}" rx="{1.8 if i < 30 else 1.2}" ry="2.4" fill="{motif_coul}"/>')
        elif motif == 'marbre' and i % 2 == 1:
            o.append(f'<path d="M{f(x - w * .6)},{f(y)} Q{f(x)},{f(y - 3)} {f(x + w * .5)},{f(y + 2)}" stroke="{motif_coul}" stroke-width="2.4" fill="none"/>')
        elif motif == 'points':
            for sx in (-.6, .6): o.append(f'<circle cx="{f(x + sx * w)}" cy="{f(y)}" r=".9" fill="{motif_coul}"/>')
        elif motif == 'ligne':
            o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="1" fill="{motif_coul}"/>')
    hx, hy = axe[1]
    o.append(oeil(hx - 3.4, hy + 3, 1.6) + oeil(hx + 3.4, hy + 3, 1.6))
    return o


NOIR, BRUN, GRIS, OLIVE, VERT = '#2A2A2A', '#8A6A4A', '#9A9A8E', '#7A7A4A', '#5FA04A'
J = '#E8C440'
A = {
  # tortues
  'emys-orbicularis': lambda: tortue('#2E2E2A', 'points', J),
  'mauremys-leprosa': lambda: tortue('#6E6A3E', 'rayures', '#E8A040'),
  'testudo-hermanni': lambda: tortue('#3A3428', terrestre=True, motif_coul='#D8B84A'),
  'trachemys-scripta': lambda: tortue('#4E6A3A', 'rayures', J, tache_oeil='#D8342A'),
  # geckos et lézards
  'tarentola-mauritanica': lambda: lezard('#8E887A', 'tubercules', '#5A564A', .95, gecko=True),
  'hemidactylus-turcicus': lambda: lezard('#D8B8A8', 'tubercules', '#F4EEE6', .8, gecko=True),
  'euleptes-europaea': lambda: lezard('#8A7A6A', 'taches', '#5A4E40', .7, gecko=True),
  'podarcis-muralis': lambda: lezard('#8A7A62', 'reseau', NOIR, .85),
  'podarcis-siculus': lambda: lezard('#7A9A4A', 'raies', NOIR, .95),
  'podarcis-tiliguerta': lambda: lezard('#7A8A50', 'reseau', NOIR, .85),
  'podarcis-liolepis': lambda: lezard('#7A6A52', 'raies', '#E8DCB8', .8),
  'lacerta-bilineata': lambda: lezard('#4FA83A', 'taches', NOIR, 1.1),
  'lacerta-agilis': lambda: lezard('#8A6A48', 'ligne', '#E8DCB8', 1.0, flancs='#5FA04A'),
  'timon-lepidus': lambda: lezard('#5E9A3A', 'ocelles', NOIR, 1.25),
  'zootoca-vivipara': lambda: lezard('#7A5E42', 'ligne', NOIR, .8),
  'iberolacerta-bonnali': lambda: lezard('#8A8678', 'taches', NOIR, .8),
  'iberolacerta-aranica': lambda: lezard('#8A9478', 'taches', NOIR, .8),
  'iberolacerta-aurelioi': lambda: lezard('#7E7462', 'reseau', NOIR, .8),
  'archaeolacerta-bedriagae': lambda: lezard('#6E8050', 'reseau', NOIR, .95),
  'algyroides-fitzingeri': lambda: lezard('#5E4A3A', 'uni', NOIR, .65),
  'psammodromus-algirus': lambda: lezard('#9A7A52', 'raies', '#F2E6C0', 1.0),
  'psammodromus-edwarsianus': lambda: lezard('#B8A07A', 'raies', '#F4ECD0', .7),
  'anguis-fragilis': lambda: lezard('#A87A48', 'ligne', '#5A3A1E', .9, sans_pattes=True),
  'chalcides-striatus': lambda: lezard('#9A8A62', 'raies', '#4A3E2A', .9, sans_pattes=False, mini_pattes=True),
  # serpents
  'natrix-helvetica': lambda: serpent('#6E7A5A', 'barres', NOIR, collier='#F2E06A'),
  'natrix-maura': lambda: serpent('#8A7A52', 'zigzag', '#3A3020'),
  'natrix-tessellata': lambda: serpent('#7A806A', 'damier', '#2E2E22'),
  'zamenis-longissimus': lambda: serpent('#6E5E3A', 'points', '#F4F0E0'),
  'zamenis-scalaris': lambda: serpent('#A08A5A', 'bandes', '#3A2E1E'),
  'hierophis-viridiflavus': lambda: serpent('#1E1E1A', 'jaune', J),
  'coronella-austriaca': lambda: serpent('#8A6E52', 'points', '#3A2A1E', taille=.8),
  'coronella-girondica': lambda: serpent('#9A8A72', 'barres', '#3A2A1E', taille=.8),
  'malpolon-monspessulanus': lambda: serpent('#6E7056', 'uni', taille=1.1),
  'vipera-aspis': lambda: serpent('#A08A62', 'barres', '#3A2A1A', vipere=True),
  'vipera-berus': lambda: serpent('#9A9A8E', 'zigzag', '#1E1E1A', vipere=True),
  'vipera-ursinii': lambda: serpent('#B8A882', 'zigzag', '#4A3A2A', vipere=True, taille=.8),
  'vipera-seoanei': lambda: serpent('#8A7A60', 'zigzag', '#3A2E22', vipere=True, taille=.85),
  # crapauds
  'bufo-bufo': lambda: anoure('#8A6A48', 'verrues', '#6A4E32', crapaud=True),
  'bufo-spinosus': lambda: anoure('#9A6A40', 'verrues', '#5A3A1E', crapaud=True),
  'epidalea-calamita': lambda: anoure('#8A8A62', 'ligne', J, crapaud=True),
  'bufotes-viridis': lambda: anoure('#E6E2D0', 'taches', '#5E9A4A', crapaud=True),
  'alytes-obstetricans': lambda: anoure('#9A948A', 'points', '#C0603A', crapaud=True, pupille_fente=True),
  'bombina-variegata': lambda: anoure('#6E6650', 'verrues', '#4A4434', crapaud=True, ventre=J),
  'pelobates-cultripes': lambda: anoure('#C8BC9A', 'taches', '#6A5A3A', pupille_fente=True),
  'pelobates-fuscus': lambda: anoure('#B8A88A', 'taches', '#7A5E3E', pupille_fente=True),
  'pelodytes-punctatus': lambda: anoure('#B0A88A', 'points', '#5E9A4A', pupille_fente=True),
  # rainettes
  'hyla-arborea': lambda: anoure('#5EB84A', 'bande', '#3A3A2A', ventouses=True),
  'hyla-meridionalis': lambda: anoure('#5EB84A', 'bande_courte', '#3A3A2A', ventouses=True),
  'hyla-sarda': lambda: anoure('#7AA85A', 'points', '#3A4A2A', ventouses=True),
  # grenouilles
  'rana-temporaria': lambda: anoure('#A07A50', 'masque', '#4A3020'),
  'rana-dalmatina': lambda: anoure('#B89070', 'masque', '#5A3A22'),
  'rana-arvalis': lambda: anoure('#A08060', 'masque', '#4A3020'),
  'rana-pyrenaica': lambda: anoure('#9A7A5A', 'masque', '#6A4A30'),
  'pelophylax-ridibundus': lambda: anoure('#7A8A5A', 'taches', '#3A4228'),
  'pelophylax-lessonae': lambda: anoure('#6AB84A', 'taches', '#2E4A22'),
  'pelophylax-esculentus': lambda: anoure('#6AA04A', 'taches', '#2E3E22'),
  'pelophylax-perezi': lambda: anoure('#7A904E', 'taches', '#3A3E22'),
  'lithobates-catesbeianus': lambda: anoure('#5E7A3A', 'points', '#2E3A1E', crapaud=True),
  'discoglossus-pictus': lambda: anoure('#A08A6A', 'ocelles', '#5A3A22'),
  'discoglossus-sardus': lambda: anoure('#8A7A62', 'points', '#4A3A2A'),
  'xenopus-laevis': lambda: anoure('#7A7A62', 'points', '#4A4A3A', aplati=True),
  # tritons et salamandres
  'salamandra-salamandra': lambda: urodele('#1E1E1A', 'taches_jaunes', J, trapu=True),
  'salamandra-atra': lambda: urodele('#141414', 'uni', trapu=True),
  'salamandra-corsica': lambda: urodele('#1E1E1A', 'taches_jaunes', '#E8B040', trapu=True),
  'triturus-cristatus': lambda: urodele('#2E2E28', 'points', '#F4F0E0', crete=True, ventre='#E88A2A'),
  'triturus-marmoratus': lambda: urodele('#2E3A22', 'marbre', '#7AB84A', crete=True),
  'ichthyosaura-alpestris': lambda: urodele('#4A5A6A', 'points', NOIR, ventre='#F07A2A'),
  'lissotriton-helveticus': lambda: urodele('#7A7A52', 'points', '#3A3A22', palme=True),
  'lissotriton-vulgaris': lambda: urodele('#7A6A50', 'points', NOIR, crete=True),
  'calotriton-asper': lambda: urodele('#5E5A48', 'ligne', J),
  'euproctus-montanus': lambda: urodele('#6A5A42', 'uni'),
  'speleomantes-strinatii': lambda: urodele('#6A5E52', 'marbre', '#8A7E6E'),
}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for sid, dessin in A.items():
        open(os.path.join(OUT, sid + '.svg'), 'w', encoding='utf-8').write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-5 -5 110 110">\n' + '\n'.join(dessin()) + '\n</svg>\n')
    print(len(A), 'schémas')
