"""Schémas d'Estran : dessin simple de chaque espèce (coquille, crabe, crevette, oursin, étoile, méduse, anémone,
poisson, poulpe, algue, plante) avec sa couleur et ses signes distinctifs. Format des schémas de mycélium
(viewBox -5 -5 110 110). Écrit estran/data/schemas/<id>.svg.  Usage : python3 estran/scripts/schemas.py"""
import math, os

ICI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ICI, '..', 'data', 'schemas')
T = '#24323C'


def f(x): return f'{x:.1f}'


def trait(w=1.2): return f'stroke="{T}" stroke-width="{w}" stroke-linejoin="round"'


# ---------- coquillages à deux valves ----------
def valve(coul, forme='ovale', cotes=0, cercles=0, quadrille=False, raye=None, oreilles=False, l=1.0, h=1.0):
    o = []
    cx, cy, rx, ry = 50, 55, 34 * l, 28 * h
    if forme == 'couteau':
        o.append(f'<rect x="8" y="42" width="84" height="16" rx="7" fill="{coul}" {trait()}/>')
        for x in range(18, 90, 9): o.append(f'<path d="M{x},43 q-2,7 0,14" stroke="{T}" stroke-width=".5" opacity=".4" fill="none"/>')
        return o
    if forme == 'courbe':
        o.append(f'<path d="M8,56 Q50,34 92,46 L92,60 Q50,48 8,70 Z" fill="{coul}" {trait()}/>')
        return o
    if forme == 'moule':
        o.append(f'<path d="M20,80 Q12,40 46,16 Q60,10 64,22 Q86,62 30,86 Z" fill="{coul}" {trait()}/>')
        for k in range(1, 5): o.append(f'<path d="M{20 + k * 4},{80 - k * 2} Q{16 + k * 6},{46} {46 + k},{20 + k * 4}" stroke="#FFF" stroke-width=".6" opacity=".35" fill="none"/>')
        return o
    if forme == 'huitre':
        o.append(f'<path d="M30,14 Q66,8 78,30 Q90,60 70,86 Q46,96 28,80 Q12,58 18,36 Q20,20 30,14 Z" fill="{coul}" {trait()}/>')
        for k in range(1, 5): o.append(f'<path d="M{30 + k * 2},{18 + k * 8} Q{70 - k * 3},{20 + k * 9} {72 - k * 4},{40 + k * 9}" stroke="{T}" stroke-width=".6" opacity=".4" fill="none"/>')
        return o
    if forme == 'jambon':
        o.append(f'<path d="M44,92 L20,20 Q50,4 80,20 L56,92 Z" fill="{coul}" {trait()}/>')
        for k in range(1, 6): o.append(f'<path d="M{24 + k * 2},{20 + k * 12} Q50,{12 + k * 12} {76 - k * 2},{20 + k * 12}" stroke="{T}" stroke-width=".6" opacity=".4" fill="none"/>')
        return o
    if forme == 'datte':
        o.append(f'<ellipse cx="50" cy="50" rx="40" ry="13" fill="{coul}" {trait()}/>')
        return o
    # ovale, rond, coeur, triangle, éventail
    if forme == 'eventail':
        o.append(f'<path d="M50,84 L14,34 Q50,4 86,34 Z" fill="{coul}" {trait()}/>')
        if oreilles: o.append(f'<path d="M40,84 L28,84 L36,72 Z M60,84 L72,84 L64,72 Z" fill="{coul}" {trait(1)}/>')
        n = cotes or 14
        for i in range(n + 1):
            a = math.pi * (1.31 + .38 * i / n)
            o.append(f'<path d="M50,84 L{f(50 + 52 * math.cos(a))},{f(84 + 56 * math.sin(a))}" stroke="{T}" stroke-width=".7" opacity=".45"/>')
        return o
    if forme == 'triangle':
        d = f'M{f(cx - rx)},{f(cy + ry * .4)} Q{f(cx - rx * .3)},{f(cy - ry)} {f(cx)},{f(cy - ry)} Q{f(cx + rx * .4)},{f(cy - ry)} {f(cx + rx)},{f(cy + ry * .2)} Q{f(cx)},{f(cy + ry * 1.1)} {f(cx - rx)},{f(cy + ry * .4)} Z'
        o.append(f'<path d="{d}" fill="{coul}" {trait()}/>')
    else:
        o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{f(rx)}" ry="{f(ry)}" fill="{coul}" {trait()}/>')
        o.append(f'<path d="M{f(cx - 8)},{f(cy - ry + 2)} Q{cx},{f(cy - ry - 8)} {f(cx + 8)},{f(cy - ry + 2)}" fill="{coul}" {trait(1)}/>')
    if raye: o.append(f'<path d="M{cx},{f(cy - ry)} L{f(cx - 20)},{f(cy + ry)} M{cx},{f(cy - ry)} L{f(cx + 20)},{f(cy + ry)}" stroke="{raye}" stroke-width="5" opacity=".5"/>')
    for i in range(cotes):
        a = math.pi * (1.15 + .7 * i / max(1, cotes - 1))
        o.append(f'<path d="M{cx},{f(cy - ry + 4)} L{f(cx + rx * 1.05 * math.cos(a + math.pi))},{f(cy - ry + 4 - ry * 2 * math.sin(a + math.pi))}" stroke="{T}" stroke-width=".7" opacity=".45"/>')
    for k in range(1, cercles + 1):
        t = k / (cercles + 1)
        o.append(f'<ellipse cx="{cx}" cy="{f(cy - ry * (1 - t) * .6)}" rx="{f(rx * t)}" ry="{f(ry * t)}" fill="none" stroke="{T}" stroke-width=".7" opacity=".45"/>')
    if quadrille:
        for k in range(-3, 4): o.append(f'<path d="M{f(cx + k * 9)},{f(cy - ry)} L{f(cx + k * 11)},{f(cy + ry)}" stroke="{T}" stroke-width=".4" opacity=".35"/>')
    return o


# ---------- coquillages d'une pièce ----------
def spirale(coul, haut=1.0, large=1.0, epines=False, canal=0, raye=None, quadrille=False):
    o = []
    w, h = 26 * large, 58 * haut
    top = 50 - h * .55
    o.append(f'<path d="M50,{f(top)} L{f(50 + w)},{f(top + h * .7)} Q{f(50 + w)},{f(top + h)} 50,{f(top + h + 4)} Q{f(50 - w)},{f(top + h)} {f(50 - w)},{f(top + h * .7)} Z" fill="{coul}" {trait()}/>')
    for k in range(1, 5):
        y = top + h * k / 5.5
        o.append(f'<path d="M{f(50 - w * k / 5)},{f(y + 4)} Q50,{f(y - 2)} {f(50 + w * k / 5)},{f(y + 4)}" stroke="{T}" stroke-width=".8" fill="none" opacity=".6"/>')
        if epines: o.append(f'<path d="M{f(50 + w * k / 5)},{f(y + 4)} l6,-4 M{f(50 - w * k / 5)},{f(y + 4)} l-6,-4" stroke="{T}" stroke-width="1.2"/>')
        if raye: o.append(f'<path d="M{f(50 - w * k / 5)},{f(y + 8)} Q50,{f(y + 2)} {f(50 + w * k / 5)},{f(y + 8)}" stroke="{raye}" stroke-width="2.5" fill="none" opacity=".6"/>')
    o.append(f'<ellipse cx="{f(50 + w * .25)}" cy="{f(top + h * .8)}" rx="{f(w * .45)}" ry="{f(h * .17)}" fill="#F5EEDF" {trait(1)}/>')
    if canal: o.append(f'<path d="M{f(50 + w * .1)},{f(top + h)} L{f(50 + w * .1)},{f(top + h + canal)}" stroke="{coul}" stroke-width="5" stroke-linecap="round"/>')
    if quadrille:
        for k in range(-2, 3): o.append(f'<path d="M{f(50 + k * 7)},{f(top + 6)} L{f(50 + k * 10)},{f(top + h)}" stroke="{T}" stroke-width=".5" opacity=".4"/>')
    return o


def toupie(coul, raye=None):
    o = [f'<path d="M50,18 L84,70 Q50,86 16,70 Z" fill="{coul}" {trait()}/>']
    for k in range(1, 4): o.append(f'<path d="M{50 - k * 10},{f(26 + k * 13)} L{50 + k * 10},{f(26 + k * 13)}" stroke="{T}" stroke-width=".8" opacity=".6"/>')
    if raye:
        for k in range(-3, 4): o.append(f'<path d="M{50 + k * 4},{30} L{50 + k * 11},{74}" stroke="{raye}" stroke-width="2" opacity=".6"/>')
    return o


def chapeau(coul, etoile=False, trous=False, cloison=False):
    if trous:
        o = [f'<path d="M14,60 Q14,24 52,22 Q88,24 88,56 Q84,82 50,84 Q18,82 14,60 Z" fill="{coul}" {trait()}/>']
        for k in range(6): o.append(f'<circle cx="{f(24 + k * 11)}" cy="{f(36 - math.sin(k / 5 * math.pi) * 8)}" r="2.6" fill="{T}"/>')
        o.append('<path d="M60,40 Q72,48 70,64" stroke="#FFF" stroke-width="1" opacity=".5" fill="none"/>')
        return o
    if cloison:
        return [f'<ellipse cx="50" cy="55" rx="36" ry="26" fill="{coul}" {trait()}/>', f'<path d="M20,58 Q50,46 80,58" stroke="#FFF" stroke-width="3" fill="none"/>']
    o = [f'<path d="M10,76 Q50,62 90,76 L50,24 Z" fill="{coul}" {trait()}/>']
    n = 14 if etoile else 9
    for i in range(n):
        x = 10 + 80 * i / (n - 1)
        o.append(f'<path d="M50,26 L{f(x)},{f(76 - 14 * math.sin(i / (n - 1) * math.pi))}" stroke="{T}" stroke-width="{1.2 if etoile else .6}" opacity=".5"/>')
    return o


# ---------- crustacés ----------
def crabe(coul, ovale=False, epineux=False, pinces_noires=False, yeux_rouges=False, carre=False, petit=False, poils=False):
    o = []
    s = .7 if petit else 1
    rx, ry = (34 if ovale else 26) * s, (20 if ovale else 20) * s
    for side in (-1, 1):
        for k in range(4):
            x0 = 50 + side * rx * .7
            o.append(f'<path d="M{f(x0)},{f(56 + k * 5 * s)} l{f(side * 14 * s)},{f(4 * s)} l{f(side * 4 * s)},{f(10 * s)}" stroke="{coul}" stroke-width="{3 * s}" fill="none" stroke-linecap="round"/>')
        px = 50 + side * (rx + 4)
        o.append(f'<path d="M{f(50 + side * rx * .6)},{f(48)} Q{f(px)},{f(30)} {f(px - side * 4)},{f(26)}" stroke="{coul}" stroke-width="{5 * s}" fill="none" stroke-linecap="round"/>')
        o.append(f'<ellipse cx="{f(px - side * 4)}" cy="{f(24)}" rx="{f(7 * s)}" ry="{f(5 * s)}" fill="{coul}" {trait(1)}/>')
        if pinces_noires: o.append(f'<path d="M{f(px - side * 4)},{f(19)} l0,-5" stroke="{T}" stroke-width="3"/>')
    if carre:
        o.append(f'<rect x="{f(50 - rx)}" y="{f(52 - ry)}" width="{f(2 * rx)}" height="{f(2 * ry)}" rx="5" fill="{coul}" {trait()}/>')
    elif epineux:
        o.append(f'<path d="M50,{f(30)} Q{f(50 + rx)},{f(38)} 50,{f(80)} Q{f(50 - rx)},{f(38)} 50,{f(30)} Z" fill="{coul}" {trait()}/>')
        for k in range(10): o.append(f'<circle cx="{f(42 + (k % 4) * 5)}" cy="{f(40 + (k // 4) * 10)}" r="1.4" fill="{T}" opacity=".6"/>')
    else:
        o.append(f'<ellipse cx="50" cy="52" rx="{f(rx)}" ry="{f(ry)}" fill="{coul}" {trait()}/>')
        if ovale:
            for k in range(9): o.append(f'<path d="M{f(50 - rx + 4 + k * 3)},{f(52 - ry * .9 + (abs(4 - k)) * 1.2)} a2,2 0 0 1 3,0" stroke="{T}" stroke-width=".8" fill="none"/>')
    if poils: o.append(f'<ellipse cx="50" cy="52" rx="{f(rx * .8)}" ry="{f(ry * .7)}" fill="none" stroke="{T}" stroke-width=".6" stroke-dasharray="1 2" opacity=".6"/>')
    ey = 52 - ry - 1
    for side in (-1, 1): o.append(f'<circle cx="{f(50 + side * 5)}" cy="{f(ey)}" r="2.4" fill="{"#D0303A" if yeux_rouges else T}"/>')
    return o


def long_crustace(coul, pinces='non', antennes=1.0, transparent=False, raye=False):
    o = []
    o.append(f'<path d="M14,50 Q30,38 62,42 Q82,44 92,54 Q78,62 60,60 Q30,62 14,50 Z" fill="{coul}" {"fill-opacity=\".55\"" if transparent else ""} {trait()}/>')
    for k in range(1, 5): o.append(f'<path d="M{24 + k * 8},43 q-2,8 0,17" stroke="{T}" stroke-width=".7" fill="none" opacity=".5"/>')
    o.append(f'<path d="M14,50 l-6,-6 m6,6 l-6,6" stroke="{T}" stroke-width="1.4"/>')
    o.append(f'<path d="M84,46 Q96,20 {f(60 - 40 * antennes)},{f(16 - 8 * antennes)}" stroke="{T}" stroke-width="{1 + antennes}" fill="none"/>')
    if raye:
        for k in range(5): o.append(f'<path d="M{30 + k * 10},45 l-2,13" stroke="{T}" stroke-width="1" opacity=".6"/>')
    if pinces == 'grosses':
        o.append(f'<path d="M72,56 Q84,74 96,74" stroke="{coul}" stroke-width="5" fill="none"/><ellipse cx="92" cy="76" rx="9" ry="5" fill="{coul}" {trait(1)}/>')
    if pinces == 'fines':
        o.append(f'<path d="M78,56 L98,64" stroke="{coul}" stroke-width="3"/>')
    o.append(f'<circle cx="80" cy="47" r="2" fill="{T}"/>')
    return o


def fixe(coul, kind):
    if kind == 'balane':
        return [f'<path d="M{x},{y} l-10,0 l3,-14 l14,0 l3,14 Z" fill="{coul}" {trait(1)}/>' for x, y in ((30, 70), (52, 74), (72, 68), (42, 50), (64, 48))]
    if kind == 'pouce':
        o = []
        for x in (34, 50, 66):
            o.append(f'<path d="M{x - 6},90 L{x - 6},56 L{x + 6},56 L{x + 6},90 Z" fill="#6E5E50" {trait(1)}/>')
            o.append(f'<path d="M{x - 8},56 L{x},34 L{x + 8},56 Z" fill="{coul}" {trait(1)}/>')
        return o
    o = [f'<path d="M50,92 Q46,70 50,50" stroke="#5A4A40" stroke-width="6" fill="none"/>',
         f'<path d="M38,50 Q50,14 62,50 Z" fill="{coul}" {trait()}/>']
    return o


# ---------- autres animaux ----------
def oursin(coul, piquants=1.0, pointe=None):
    o = []
    for i in range(36):
        a = i / 36 * 2 * math.pi
        l = 24 + 20 * piquants
        o.append(f'<path d="M{f(50 + 20 * math.cos(a))},{f(54 + 20 * math.sin(a))} L{f(50 + l * math.cos(a))},{f(54 + l * math.sin(a))}" stroke="{coul}" stroke-width="2.2" stroke-linecap="round"/>')
        if pointe: o.append(f'<circle cx="{f(50 + l * math.cos(a))}" cy="{f(54 + l * math.sin(a))}" r="1.4" fill="{pointe}"/>')
    o.append(f'<circle cx="50" cy="54" r="22" fill="{coul}" {trait()}/>')
    return o


def etoile(coul, bras=1.0, epines=False, fins=False):
    o = []
    if fins:
        for i in range(5):
            a = -math.pi / 2 + i * 2 * math.pi / 5
            o.append(f'<path d="M50,52 Q{f(50 + 30 * math.cos(a + .3))},{f(52 + 30 * math.sin(a + .3))} {f(50 + 44 * math.cos(a))},{f(52 + 44 * math.sin(a))}" stroke="{coul}" stroke-width="3" fill="none" stroke-linecap="round"/>')
        o.append(f'<circle cx="50" cy="52" r="9" fill="{coul}" {trait(1)}/>')
        return o
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        r = (44 * bras if i % 2 == 0 else 15 + (1 - bras) * 14)
        pts.append(f'{f(50 + r * math.cos(a))},{f(54 + r * math.sin(a))}')
    o.append(f'<polygon points="{" ".join(pts)}" fill="{coul}" {trait()}/>')
    if epines:
        for i in range(5):
            a = -math.pi / 2 + i * 2 * math.pi / 5
            for k in (16, 26, 36): o.append(f'<circle cx="{f(50 + k * bras * math.cos(a))}" cy="{f(54 + k * bras * math.sin(a))}" r="1.8" fill="#FFF" stroke="{T}" stroke-width=".5"/>')
    return o


def meduse(coul, flotteur=False, rayures=False, anneaux=False, bras_epais=False, verrues=False, filaments=1.0):
    o = []
    if flotteur:
        o.append(f'<path d="M14,52 Q20,22 56,24 Q86,26 86,46 Q70,56 14,52 Z" fill="{coul}" fill-opacity=".85" {trait()}/>')
        o.append('<path d="M24,30 Q50,12 80,30" stroke="#E07AA0" stroke-width="4" fill="none"/>')
        for k in range(7): o.append(f'<path d="M{24 + k * 8},52 q4,16 -2,40" stroke="#3B5EB0" stroke-width="1.4" fill="none"/>')
        return o
    for k in range(int(8 * filaments)):
        x = 22 + k * 56 / max(1, int(8 * filaments) - 1)
        o.append(f'<path d="M{f(x)},52 q{(-1) ** k * 6},20 {(-1) ** k * 2},44" stroke="{T}" stroke-width=".7" fill="none" opacity=".5"/>')
    if bras_epais:
        for x in (40, 50, 60): o.append(f'<path d="M{x},50 L{x},86" stroke="{coul}" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<path d="M14,52 Q14,16 50,16 Q86,16 86,52 Z" fill="{coul}" fill-opacity=".75" {trait()}/>')
    if rayures:
        for i in range(8): o.append(f'<path d="M50,20 L{f(18 + i * 9.5)},50" stroke="#8A5A30" stroke-width="2" opacity=".7"/>')
    if anneaux:
        for x, y in ((40, 34), (60, 34), (40, 44), (60, 44)): o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="none" stroke="#8A6AB0" stroke-width="2"/>')
    if verrues:
        for k in range(14): o.append(f'<circle cx="{f(24 + (k * 37) % 52)}" cy="{f(26 + (k * 13) % 22)}" r="1.5" fill="#C04880"/>')
    return o


def anemone(coul, longs=False, pied=None):
    o = []
    if longs:
        for i in range(16):
            a = math.pi * (1.05 + .9 * i / 15)
            o.append(f'<path d="M50,58 Q{f(50 + 24 * math.cos(a + .3))},{f(58 + 30 * math.sin(a + .3))} {f(50 + 42 * math.cos(a))},{f(58 + 44 * math.sin(a))}" stroke="{coul}" stroke-width="3.4" fill="none" stroke-linecap="round"/>')
            o.append(f'<circle cx="{f(50 + 42 * math.cos(a))}" cy="{f(58 + 44 * math.sin(a))}" r="2" fill="#A050B0"/>')
        o.append(f'<path d="M34,90 L38,58 L62,58 L66,90 Z" fill="{pied or coul}" {trait(1)}/>')
        return o
    o.append(f'<path d="M22,84 Q18,40 50,36 Q82,40 78,84 Z" fill="{coul}" {trait()}/>')
    o.append('<circle cx="34" cy="48" r="2" fill="#3B7BD0"/><circle cx="66" cy="48" r="2" fill="#3B7BD0"/><circle cx="50" cy="42" r="2" fill="#3B7BD0"/>')
    return o


def poisson(coul, dorsale_noire=False, tete_ronde=False, grand=False):
    l = 1.0 if grand else .8
    o = [f'<path d="M{f(50 - 40 * l)},50 Q50,{f(50 - 18 * l)} {f(50 + 38 * l)},50 Q50,{f(50 + 16 * l)} {f(50 - 40 * l)},50 Z" fill="{coul}" {trait()}/>',
         f'<path d="M{f(50 - 38 * l)},50 l-10,-10 l0,20 Z" fill="{coul}" {trait(1)}/>']
    if dorsale_noire: o.append(f'<path d="M{f(50 + 10 * l)},{f(50 - 14 * l)} l6,-10 l6,10 Z" fill="{T}"/>')
    if tete_ronde: o.append(f'<circle cx="{f(50 + 28 * l)}" cy="48" r="{f(12 * l)}" fill="{coul}" {trait(1)}/>')
    o.append(f'<circle cx="{f(50 + 28 * l)}" cy="45" r="2.2" fill="{T}"/>')
    return o


def poulpe(coul):
    o = []
    for i in range(8):
        a = math.pi * (.05 + .9 * i / 7)
        o.append(f'<path d="M50,50 Q{f(50 + 30 * math.cos(a - .5))},{f(50 + 30 * math.sin(a))} {f(50 + 44 * math.cos(a))},{f(50 + 42 * math.sin(a))}" stroke="{coul}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="50" cy="34" rx="20" ry="22" fill="{coul}" {trait()}/>')
    o.append(f'<circle cx="42" cy="42" r="2.4" fill="{T}"/><circle cx="58" cy="42" r="2.4" fill="{T}"/>')
    return o


def limace(coul):
    return [f'<path d="M10,66 Q20,40 56,40 Q86,42 90,64 Q60,74 10,66 Z" fill="{coul}" {trait()}/>',
            f'<path d="M76,44 l6,-14 M84,48 l10,-10" stroke="{coul}" stroke-width="4" stroke-linecap="round"/>']


# ---------- algues et plantes ----------
def algue(coul, kind):
    o = []
    if kind == 'feuille':
        o.append(f'<path d="M50,92 Q14,74 18,40 Q26,12 50,16 Q78,10 84,40 Q88,72 50,92 Z" fill="{coul}" fill-opacity=".8" {trait()}/>')
        o.append(f'<path d="M50,90 Q46,60 52,20" stroke="{T}" stroke-width=".6" opacity=".3" fill="none"/>')
    elif kind == 'eventail':
        for a in (-50, -25, 0, 25, 50):
            o.append(f'<path d="M50,92 Q{f(50 + a * .3)},60 {f(50 + a)},{f(18 + abs(a) * .3)}" stroke="{coul}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    elif kind == 'touffe':
        for i in range(9):
            a = math.pi * (1.1 + .8 * i / 8)
            o.append(f'<path d="M50,90 L{f(50 + 34 * math.cos(a))},{f(70 + 50 * math.sin(a))}" stroke="{coul}" stroke-width="4" stroke-linecap="round"/>')
            o.append(f'<circle cx="{f(50 + 34 * math.cos(a))}" cy="{f(70 + 50 * math.sin(a))}" r="4" fill="{coul}"/>')
    elif kind == 'fucus' or kind == 'fucus-dente':
        def br(x, y, a, l, d):
            if d == 0: return
            x2, y2 = x + l * math.cos(a), y + l * math.sin(a)
            o.append(f'<path d="M{f(x)},{f(y)} L{f(x2)},{f(y2)}" stroke="{coul}" stroke-width="{7 - d}" stroke-linecap="round" {"stroke-dasharray=\"2 1\"" if kind == "fucus-dente" else ""}/>')
            if kind == 'fucus' and d == 2:
                for s in (-1, 1): o.append(f'<circle cx="{f(x2 + s * 4)}" cy="{f(y2 + 4)}" r="3" fill="{coul}" stroke="{T}" stroke-width=".6"/>')
            br(x2, y2, a - .45, l * .8, d - 1); br(x2, y2, a + .45, l * .8, d - 1)
        br(50, 94, -math.pi / 2, 24, 4)
    elif kind == 'chapelet':
        for x in (36, 50, 64):
            o.append(f'<path d="M50,94 Q{x},60 {x + (x - 50) * .6},12" stroke="{coul}" stroke-width="4" fill="none"/>')
            for t in (.35, .65): o.append(f'<ellipse cx="{f(50 + (x - 50) * (1 + .6 * t) * t)}" cy="{f(94 - 82 * t)}" rx="3" ry="5" fill="{coul}" stroke="{T}" stroke-width=".6"/>')
    elif kind == 'flotteurs':
        o.append(f'<path d="M50,94 L50,12" stroke="{coul}" stroke-width="2.5"/>')
        for k in range(8):
            y = 20 + k * 9
            o.append(f'<path d="M50,{y} l{(-1) ** k * 14},-4" stroke="{coul}" stroke-width="1.6"/><circle cx="{50 + (-1) ** k * 15}" cy="{y - 5}" r="2" fill="{coul}"/>')
    elif kind == 'gouttiere':
        for a in (-30, 0, 30): o.append(f'<path d="M50,90 Q{50 + a * .5},70 {50 + a},48" stroke="{coul}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    elif kind == 'lanieres':
        o.append(f'<circle cx="50" cy="86" r="7" fill="{coul}" {trait(1)}/>')
        for a in (-1, 0, 1): o.append(f'<path d="M50,82 Q{50 + a * 30},50 {50 + a * 10},8" stroke="{coul}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    elif kind == 'doigts':
        o.append(f'<path d="M50,94 L50,60" stroke="{coul}" stroke-width="5"/>')
        for a in (-24, -12, 0, 12, 24): o.append(f'<path d="M50,62 Q{50 + a * .6},40 {50 + a},10" stroke="{coul}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    elif kind == 'lame':
        o.append(f'<path d="M50,94 L50,74 Q30,60 36,30 Q42,10 50,6 Q58,10 64,30 Q70,60 50,74" fill="{coul}" {trait()}/>')
        o.append(f'<path d="M36,30 q-4,4 0,8 m28,-8 q4,4 0,8 M34,46 q-4,4 0,8 m32,-8 q4,4 0,8" stroke="{T}" stroke-width=".8" fill="none"/>')
    elif kind == 'nervure-ailes' or kind == 'nervure':
        o.append(f'<path d="M50,94 L50,8" stroke="{T}" stroke-width="2"/>')
        if kind == 'nervure':
            o.append(f'<path d="M50,90 Q30,60 44,10 L56,10 Q70,60 50,90 Z" fill="{coul}" fill-opacity=".85" {trait()}/>')
        else:
            for k in range(5):
                y = 20 + k * 14
                o.append(f'<path d="M50,{y} L{f(20 + k * 2)},{y - 6} L{f(22 + k * 2)},{y + 4} Z M50,{y} L{f(80 - k * 2)},{y - 6} L{f(78 - k * 2)},{y + 4} Z" fill="{coul}" {trait(.8)}/>')
        o.append(f'<path d="M50,94 L50,8" stroke="{T}" stroke-width="2"/>')
    elif kind == 'membrane':
        o.append(f'<path d="M50,92 Q8,70 20,36 Q34,8 60,18 Q92,30 80,64 Q72,86 50,92 Z" fill="{coul}" fill-opacity=".55" {trait()}/>')
    elif kind == 'calcaire':
        for a in (-30, -10, 10, 30):
            for k in range(6):
                t = k / 6
                o.append(f'<ellipse cx="{f(50 + a * t)}" cy="{f(88 - 70 * t)}" rx="3" ry="4.5" fill="{coul}" stroke="{T}" stroke-width=".5"/>')
    elif kind == 'salicorne':
        for x in (34, 50, 66):
            for k in range(6): o.append(f'<rect x="{x - 4}" y="{86 - k * 12}" width="8" height="11" rx="3" fill="{coul}" stroke="{T}" stroke-width=".6"/>')
    elif kind == 'criste':
        for i in range(7):
            a = math.pi * (1.1 + .8 * i / 6)
            o.append(f'<path d="M50,92 Q50,60 {f(50 + 40 * math.cos(a))},{f(70 + 50 * math.sin(a))}" stroke="{coul}" stroke-width="4" fill="none" stroke-linecap="round"/>')
        o.append('<circle cx="50" cy="20" r="7" fill="#D8D060"/>')
    elif kind == 'herbe':
        for a in (-24, -12, 0, 12, 24): o.append(f'<path d="M50,94 Q{50 + a},50 {50 + a * 1.8},8" stroke="{coul}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    return o


S = {
  # bivalves
  'cerastoderma-edule': valve('#E8DCC0', 'rond', cotes=12, h=1.1),
  'ruditapes-decussatus': valve('#C9BBA2', 'ovale', quadrille=True, l=1.1, h=.8),
  'ruditapes-philippinarum': valve('#B8A48A', 'ovale', quadrille=True, raye='#6E5A44', l=1.05, h=.85),
  'polititapes-aureus': valve('#E2C27A', 'ovale', cercles=3, l=1.05, h=.8),
  'venus-verrucosa': valve('#C8B89E', 'rond', cercles=5),
  'glycymeris-glycymeris': valve('#C49A6C', 'rond', raye='#7A4A2A'),
  'callista-chione': valve('#B86F4A', 'ovale', raye='#8A4630', l=1.2, h=.85),
  'spisula-solida': valve('#EFE6D2', 'triangle', cercles=3),
  'donax-trunculus': valve('#D8C4A8', 'triangle', raye='#9A6AA0', l=1.2, h=.6),
  'scrobicularia-plana': valve('#E0DCCF', 'ovale', cercles=2, h=.85),
  'mya-arenaria': valve('#D6D0C0', 'ovale', cercles=2, l=1.15, h=.8),
  'ensis-siliqua': valve('#B89A62', 'couteau'),
  'ensis-ensis': valve('#B89A62', 'courbe'),
  'solen-marginatus': valve('#D2B678', 'couteau'),
  'mytilus-edulis': valve('#2E3A52', 'moule'),
  'mytilus-galloprovincialis': valve('#3A2E48', 'moule'),
  'magallana-gigas': valve('#A8A096', 'huitre'),
  'ostrea-edulis': valve('#9AA08A', 'rond', cercles=4),
  'pecten-maximus': valve('#E0B48A', 'eventail', cotes=15, oreilles=True),
  'mimachlamys-varia': valve('#6A3A5A', 'eventail', cotes=22, oreilles=True),
  'aequipecten-opercularis': valve('#E8C8A0', 'eventail', cotes=19, oreilles=True),
  'pinna-nobilis': valve('#9A5A40', 'jambon'),
  'lithophaga-lithophaga': valve('#6A4A30', 'datte'),
  # une pièce
  'littorina-littorea': spirale('#4A4E52', haut=.8, large=1.1),
  'littorina-obtusata': spirale('#C8B040', haut=.45, large=1.3),
  'patella-vulgata': chapeau('#B8AE98'),
  'patella-ferruginea': chapeau('#A46A40', etoile=True),
  'phorcus-lineatus': toupie('#7A7A6A', raye='#3A3A2E'),
  'steromphala-umbilicalis': toupie('#C8B8A8', raye='#9A3A5A'),
  'haliotis-tuberculata': chapeau('#8A6A4A', trous=True),
  'crepidula-fornicata': chapeau('#D8C8B0', cloison=True),
  'buccinum-undatum': spirale('#D8C8A8', haut=1.2),
  'hexaplex-trunculus': spirale('#B8A080', epines=True, raye='#5A4A3A', canal=8),
  'bolinus-brandaris': spirale('#C8B090', haut=.9, epines=True, canal=20),
  'charonia-lampas': spirale('#C89A6A', haut=1.4, large=1.2, raye='#7A4A2A'),
  'nucella-lapillus': spirale('#E8DCB8', haut=.9, canal=4),
  'tritia-reticulata': spirale('#A8906A', haut=1.0, large=.8, quadrille=True),
  'aplysia-punctata': limace('#8A4A3A'),
  # crustacés
  'cancer-pagurus': crabe('#C06A40', ovale=True, pinces_noires=True),
  'maja-brachydactyla': crabe('#B05A3A', epineux=True),
  'necora-puber': crabe('#5A5A48', yeux_rouges=True, poils=True),
  'carcinus-maenas': crabe('#6E7A3A'),
  'pachygrapsus-marmoratus': crabe('#5A4A5A', carre=True),
  'porcellana-platycheles': crabe('#8A7A6A', petit=True, poils=True),
  'pagurus-bernhardus': spirale('#D8C8A8', haut=.9) + crabe('#D06040', petit=True)[-6:],
  'homarus-gammarus': long_crustace('#2E3E6A', pinces='grosses'),
  'palinurus-elephas': long_crustace('#A0402E', antennes=1.6),
  'crangon-crangon': long_crustace('#B8AA90', antennes=.6),
  'palaemon-serratus': long_crustace('#D8C8B0', antennes=1.2, transparent=True, raye=True),
  'galathea-squamifera': long_crustace('#6A6A4A', pinces='fines'),
  'pollicipes-pollicipes': fixe('#E8E0D0', 'pouce'),
  'semibalanus-balanoides': fixe('#EDE8DA', 'balane'),
  'lepas-anatifera': fixe('#E0E4EA', 'anatife'),
  'ligia-oceanica': long_crustace('#6A706A', antennes=.9),
  'talitrus-saltator': long_crustace('#D8C8A8', antennes=.5),
  # autres
  'paracentrotus-lividus': oursin('#5A2E5A'),
  'psammechinus-miliaris': oursin('#6A8A4A', piquants=.4, pointe='#7A3A7A'),
  'arbacia-lixula': oursin('#1E1E22', piquants=.8),
  'centrostephanus-longispinus': oursin('#4A2A4A', piquants=2.0),
  'asterias-rubens': etoile('#E07A3A'),
  'marthasterias-glacialis': etoile('#8A9A7A', bras=1.0, epines=True),
  'asterina-gibbosa': etoile('#C0A040', bras=.6),
  'ophiothrix-fragilis': etoile('#9A6A8A', fins=True),
  'physalia-physalis': meduse('#7A90D8', flotteur=True),
  'pelagia-noctiluca': meduse('#E0A0C8', verrues=True),
  'cyanea-capillata': meduse('#B0603A', filaments=2.0),
  'chrysaora-hysoscella': meduse('#F0E8D0', rayures=True),
  'rhizostoma-pulmo': meduse('#F0F0F4', bras_epais=True, filaments=0),
  'aurelia-aurita': meduse('#E8F0F8', anneaux=True, filaments=.6),
  'actinia-equina': anemone('#B0283A'),
  'anemonia-viridis': anemone('#7AA060', longs=True, pied='#8A9A6A'),
  'echiichthys-vipera': poisson('#D8C090', dorsale_noire=True),
  'trachinus-draco': poisson('#C8B890', dorsale_noire=True, grand=True),
  'lipophrys-pholis': poisson('#6A7A4A', tete_ronde=True),
  'octopus-vulgaris': poulpe('#B06A50'),
  # algues et plantes
  'palmaria-palmata': algue('#8A2E3A', 'eventail'),
  'ulva-lactuca': algue('#5ABA4A', 'feuille'),
  'porphyra-umbilicalis': algue('#6A3A5A', 'membrane'),
  'chondrus-crispus': algue('#7A2A4A', 'touffe'),
  'himanthalia-elongata': algue('#7A6A3A', 'lanieres'),
  'fucus-vesiculosus': algue('#6A6030', 'fucus'),
  'fucus-serratus': algue('#8A6A30', 'fucus-dente'),
  'ascophyllum-nodosum': algue('#5A5A2A', 'chapelet'),
  'pelvetia-canaliculata': algue('#7A6A3A', 'gouttiere'),
  'undaria-pinnatifida': algue('#5A5A30', 'nervure-ailes'),
  'alaria-esculenta': algue('#6A6030', 'nervure'),
  'laminaria-digitata': algue('#6A5A2A', 'doigts'),
  'saccharina-latissima': algue('#8A7A3A', 'lame'),
  'sargassum-muticum': algue('#9A7A3A', 'flotteurs'),
  'corallina-officinalis': algue('#E0A0B0', 'calcaire'),
  'salicornia-europaea': algue('#6AA04A', 'salicorne'),
  'crithmum-maritimum': algue('#7AA07A', 'criste'),
  'zostera-marina': algue('#4A8A4A', 'herbe'),
}

if __name__ == '__main__':
    liste = [l.split('\t')[0] for l in open(os.path.join(ICI, '..', 'data', 'liste.tsv'), encoding='utf8') if l.strip() and not l.startswith('#')]
    manque = set(liste) - set(S)
    assert not manque, manque
    os.makedirs(OUT, exist_ok=True)
    for sid in liste:
        open(os.path.join(OUT, sid + '.svg'), 'w', encoding='utf-8').write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-5 -5 110 110">' + ''.join(S[sid]) + '</svg>')
    print(f'schémas : {len(liste)}')
