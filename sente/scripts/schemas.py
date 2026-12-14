"""Schémas de Sente : silhouette de profil de chaque mammifère (ou vue de face pour les chauves-souris), avec sa couleur
et ses signes distinctifs (bois, cornes, queue, oreilles, masque). Format des schémas de mycélium (viewBox -5 -5 110 110).
Écrit sente/data/schemas/<id>.svg.  Usage : python3 sente/scripts/schemas.py"""
import math, os

ICI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ICI, '..', 'data', 'schemas')
T = '#2A2620'


def f(x): return f'{x:.1f}'


def ell(cx, cy, rx, ry, coul, rot=0, trait=True):
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" transform="rotate({rot} {f(cx)} {f(cy)})" fill="{coul}"' + (f' stroke="{T}" stroke-width="1"/>' if trait else '/>')


def patte(x, y0, y1, w, coul, sabot=None):
    o = f'<path d="M{f(x)},{f(y0)} L{f(x)},{f(y1)}" stroke="{coul}" stroke-width="{w}" stroke-linecap="round"/>'
    o += f'<path d="M{f(x)},{f(y0)} L{f(x)},{f(y1)}" stroke="{T}" stroke-width=".5" opacity=".4"/>'
    if sabot: o += f'<path d="M{f(x - w / 2)},{f(y1)} h{f(w)}" stroke="{sabot}" stroke-width="2.4"/>'
    return o


def oeil(x, y, r=1.4):
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{T}"/><circle cx="{f(x + r * .3)}" cy="{f(y - r * .3)}" r="{r * .3:.1f}" fill="#FFF"/>'


def quadrupede(coul, L=1.0, H=1.0, pattes=1.0, cou=0.0, tete=1.0, museau=1.0, oreilles='pointues', queue='fine', queue_coul=None,
               sabots=None, ventre=None, masque=None, bout_queue=None, taches=None, groin=False, bosse=False, trapu=False):
    """Mammifère de profil tourné vers la droite. Renvoie les éléments SVG."""
    o = []
    bx, by = 48, 52
    rx, ry = 26 * L, 12 * H * (1.15 if trapu else 1)
    sol = by + ry + 22 * pattes
    qc = queue_coul or coul
    # queue
    qx, qy = bx - rx * .95, by - ry * .3
    if queue == 'touffue':
        o.append(f'<path d="M{f(qx)},{f(qy)} Q{f(qx - 18)},{f(qy + 4)} {f(qx - 24)},{f(qy + 18)}" stroke="{qc}" stroke-width="9" stroke-linecap="round" fill="none"/>')
        if bout_queue: o.append(f'<circle cx="{f(qx - 24)}" cy="{f(qy + 19)}" r="4.2" fill="{bout_queue}"/>')
    elif queue == 'panache':
        o.append(f'<path d="M{f(qx)},{f(qy + 6)} Q{f(qx - 20)},{f(qy - 4)} {f(qx - 10)},{f(qy - 26)} Q{f(qx - 2)},{f(qy - 36)} {f(qx + 6)},{f(qy - 30)}" stroke="{qc}" stroke-width="10" stroke-linecap="round" fill="none"/>')
    elif queue == 'courte':
        o.append(f'<path d="M{f(qx)},{f(qy)} l-5,2" stroke="{qc}" stroke-width="4.5" stroke-linecap="round"/>')
        if bout_queue: o.append(f'<circle cx="{f(qx - 5)}" cy="{f(qy + 2)}" r="2.3" fill="{bout_queue}"/>')
    elif queue == 'annelee':
        for k in range(6):
            t0, t1 = k / 6, (k + 1) / 6
            p0 = (qx - 30 * t0, qy + 16 * t0 * t0); p1 = (qx - 30 * t1, qy + 16 * t1 * t1)
            o.append(f'<path d="M{f(p0[0])},{f(p0[1])} L{f(p1[0])},{f(p1[1])}" stroke="{coul if k % 2 else (bout_queue or T)}" stroke-width="{6 - k * .5}" stroke-linecap="round"/>')
    elif queue == 'plate':
        o.append(f'<ellipse cx="{f(qx - 12)}" cy="{f(qy + 10)}" rx="12" ry="4.5" transform="rotate(-20 {f(qx - 12)} {f(qy + 10)})" fill="#4A4038" stroke="{T}" stroke-width=".8"/>')
    elif queue == 'nue':
        o.append(f'<path d="M{f(qx)},{f(qy + 2)} Q{f(qx - 20)},{f(qy + 18)} {f(qx - 34)},{f(qy + 12)}" stroke="#C8A898" stroke-width="2" fill="none"/>')
    else:  # fine
        o.append(f'<path d="M{f(qx)},{f(qy)} Q{f(qx - 14)},{f(qy + 10)} {f(qx - 18)},{f(qy + 22)}" stroke="{qc}" stroke-width="3.2" stroke-linecap="round" fill="none"/>')
        if bout_queue: o.append(f'<circle cx="{f(qx - 18)}" cy="{f(qy + 22)}" r="2.6" fill="{bout_queue}"/>')
    # pattes (arrière-plan puis premier plan)
    w = 5.5 * (1.25 if trapu else 1) * (.8 if pattes > 1.2 else 1)
    for (x, dy, op) in ((bx - rx * .6, 0, .75), (bx + rx * .55, 0, .75), (bx - rx * .45, 2, 1), (bx + rx * .7, 2, 1)):
        o.append(f'<g opacity="{op}">' + patte(x, by + ry * .5, sol + dy, w, coul, sabots) + '</g>')
    # corps
    o.append(ell(bx, by, rx, ry, coul))
    if bosse: o.append(ell(bx + rx * .55, by - ry * .75, rx * .35, ry * .45, coul, trait=False))
    if ventre: o.append(f'<path d="M{f(bx - rx * .7)},{f(by + ry * .55)} Q{f(bx)},{f(by + ry * 1.05)} {f(bx + rx * .7)},{f(by + ry * .55)}" stroke="{ventre}" stroke-width="3.4" fill="none"/>')
    if taches:
        for k in range(12):
            a = k * 2.4; r = .3 + (k * 37 % 10) / 16
            o.append(f'<circle cx="{f(bx + rx * .75 * r * math.cos(a))}" cy="{f(by + ry * .6 * r * math.sin(a) - 2)}" r="1.5" fill="{taches}"/>')
    # cou et tête
    hx, hy = bx + rx * .95 + 6 * tete, by - ry * .6 - 10 * cou
    if cou: o.append(f'<path d="M{f(bx + rx * .6)},{f(by - ry * .2)} L{f(hx - 2)},{f(hy + 2)}" stroke="{coul}" stroke-width="{11 * tete}" stroke-linecap="round"/>')
    tr, tH = 9 * tete, 7.2 * tete
    o.append(ell(hx, hy, tr, tH, coul, -8))
    mx, my = hx + tr * .6 + 6 * museau * tete, hy + tH * .25
    o.append(ell(mx, my, 6 * museau * tete, 4.2 * tete, coul, 6))
    if groin: o.append(f'<ellipse cx="{f(mx + 5.6 * museau * tete)}" cy="{f(my)}" rx="1.6" ry="3" fill="#6A5048" stroke="{T}" stroke-width=".6"/>')
    else: o.append(f'<circle cx="{f(mx + 5.4 * museau * tete)}" cy="{f(my - .5)}" r="1.5" fill="{T}"/>')
    if masque:
        o.append(f'<path d="M{f(hx - 4 * tete)},{f(hy - 3 * tete)} L{f(mx + 4 * tete)},{f(my - 1)}" stroke="{masque[0]}" stroke-width="{3.2 * tete}" stroke-linecap="round"/>')
        if len(masque) > 1: o.append(f'<path d="M{f(hx - 2 * tete)},{f(hy + 3.5 * tete)} L{f(mx)},{f(my + 2.2 * tete)}" stroke="{masque[1]}" stroke-width="{2.4 * tete}" stroke-linecap="round"/>')
    o.append(oeil(hx + tr * .35, hy - tH * .2, 1.4 * tete))
    # oreilles
    ox, oy = hx - tr * .3, hy - tH * .8
    if oreilles in ('pointues', 'pinceaux'):
        o.append(f'<path d="M{f(ox - 3)},{f(oy + 2)} L{f(ox)},{f(oy - 9 * tete)} L{f(ox + 4)},{f(oy + 2)} Z" fill="{coul}" stroke="{T}" stroke-width=".8"/>')
        if oreilles == 'pinceaux': o.append(f'<path d="M{f(ox)},{f(oy - 9 * tete)} l0,-5" stroke="{T}" stroke-width="1.4"/>')
    elif oreilles == 'longues':
        for d in (0, 3):
            o.append(f'<ellipse cx="{f(ox - 4 + d)}" cy="{f(oy - 11)}" rx="3" ry="11" transform="rotate(-18 {f(ox - 4 + d)} {f(oy - 11)})" fill="{coul}" stroke="{T}" stroke-width=".8"/>')
    elif oreilles == 'longues_noires':
        for d in (0, 3):
            o.append(f'<ellipse cx="{f(ox - 4 + d)}" cy="{f(oy - 11)}" rx="3" ry="11" transform="rotate(-18 {f(ox - 4 + d)} {f(oy - 11)})" fill="{coul}" stroke="{T}" stroke-width=".8"/>')
        o.append(f'<circle cx="{f(ox - 10)}" cy="{f(oy - 20)}" r="2.3" fill="{T}"/>')
    elif oreilles == 'rondes':
        o.append(f'<circle cx="{f(ox)}" cy="{f(oy - 1)}" r="{3.4 * tete}" fill="{coul}" stroke="{T}" stroke-width=".8"/>')
    elif oreilles == 'grandes':
        o.append(f'<ellipse cx="{f(ox)}" cy="{f(oy - 3)}" rx="{4.4 * tete}" ry="{5.4 * tete}" fill="{coul}" stroke="{T}" stroke-width=".8"/>')
    return o, (hx, hy, tr, tH)


def bois(o, hx, hy, style):
    c = '#8A7258'
    b = (hx - 2, hy - 7)
    if style == 'cerf':
        pts = [(b[0] - 6, b[1] - 14), (b[0] - 10, b[1] - 26), (b[0] - 8, b[1] - 36)]
        o.append(f'<path d="M{f(b[0])},{f(b[1])} L{f(pts[0][0])},{f(pts[0][1])} L{f(pts[1][0])},{f(pts[1][1])} L{f(pts[2][0])},{f(pts[2][1])}" stroke="{c}" stroke-width="2.6" fill="none" stroke-linecap="round"/>')
        for (x, y), d in zip(pts, ((8, -4), (9, -3), (6, -6))):
            o.append(f'<path d="M{f(x)},{f(y)} l{d[0]},{d[1]}" stroke="{c}" stroke-width="2" stroke-linecap="round"/>')
        o.append(f'<path d="M{f(pts[2][0])},{f(pts[2][1])} l-5,-4 M{f(pts[2][0])},{f(pts[2][1])} l3,-6" stroke="{c}" stroke-width="2" stroke-linecap="round"/>')
    elif style == 'chevreuil':
        o.append(f'<path d="M{f(b[0])},{f(b[1])} l-2,-14 m0,0 l4,-4 m-4,4 l-3,-4 M{f(b[0] - 1)},{f(b[1] - 7)} l4,-2" stroke="{c}" stroke-width="2.2" fill="none" stroke-linecap="round"/>')
    elif style == 'palme':
        o.append(f'<path d="M{f(b[0])},{f(b[1])} l-4,-10 l-2,-6 q4,-10 14,-8 l-2,4 l3,2 l-3,3 l2,3 l-6,2 z" fill="{c}" stroke="{T}" stroke-width=".7"/>')
    elif style == 'sika':
        o.append(f'<path d="M{f(b[0])},{f(b[1])} l-4,-12 l-2,-10 M{f(b[0] - 4)},{f(b[1] - 12)} l6,-4 M{f(b[0] - 6)},{f(b[1] - 22)} l4,-4" stroke="{c}" stroke-width="2.2" fill="none" stroke-linecap="round"/>')


def cornes(o, hx, hy, style):
    c = '#2A2622' if style == 'crochet' else '#8A7A62'
    b = (hx - 1, hy - 7)
    if style == 'crochet':
        o.append(f'<path d="M{f(b[0])},{f(b[1])} l0,-10 q0,-4 -4,-3" stroke="{c}" stroke-width="2.2" fill="none" stroke-linecap="round"/>')
    elif style == 'arc':
        o.append(f'<path d="M{f(b[0])},{f(b[1])} Q{f(b[0] - 6)},{f(b[1] - 26)} {f(b[0] - 26)},{f(b[1] - 16)}" stroke="{c}" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-dasharray="3 1"/>')
    elif style == 'spirale':
        o.append(f'<path d="M{f(b[0])},{f(b[1])} q-10,-10 -14,0 q-2,10 6,10 q6,-2 4,-8" stroke="{c}" stroke-width="4" fill="none" stroke-linecap="round"/>')


def chauve_souris(coul, oreilles='petites', fer=False, taille=1.0, ventre=None):
    s = taille
    o = []
    for sx in (-1, 1):
        pts = [(50, 46), (50 + sx * 14 * s, 30), (50 + sx * 30 * s, 26), (50 + sx * 44 * s, 36), (50 + sx * 38 * s, 50), (50 + sx * 32 * s, 46),
               (50 + sx * 27 * s, 58), (50 + sx * 20 * s, 54), (50 + sx * 12 * s, 64), (50, 62)]
        o.append('<path d="M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts) + f' Z" fill="#4A403A" stroke="{T}" stroke-width=".8"/>')
        for (x, y) in pts[3:8:2]:
            o.append(f'<path d="M{f(50 + sx * 14 * s)},30 L{f(x)},{f(y)}" stroke="#7A6A5E" stroke-width=".7"/>')
    o.append(ell(50, 50, 7 * s, 12 * s, coul))
    if ventre: o.append(ell(50, 54, 4 * s, 7 * s, ventre, trait=False))
    o.append(ell(50, 36, 6 * s, 5.4 * s, coul))
    for sx in (-1, 1):
        if oreilles == 'immenses':
            o.append(f'<ellipse cx="{f(50 + sx * 5)}" cy="{f(36 - 14)}" rx="4" ry="14" transform="rotate({sx * 10} {f(50 + sx * 5)} 22)" fill="#8A6A5A" stroke="{T}" stroke-width=".8"/>')
        elif oreilles == 'grandes':
            o.append(f'<path d="M{f(50 + sx * 2)},32 L{f(50 + sx * 7)},{f(22)} L{f(50 + sx * 7)},33 Z" fill="#6A5448" stroke="{T}" stroke-width=".8"/>')
        else:
            o.append(f'<path d="M{f(50 + sx * 2)},33 L{f(50 + sx * 6)},{f(27)} L{f(50 + sx * 7)},34 Z" fill="#6A5448" stroke="{T}" stroke-width=".8"/>')
        o.append(oeil(50 + sx * 2.4, 35.5, .9))
    if fer: o.append('<path d="M47,38 q3,6 6,0" stroke="#C09080" stroke-width="1.6" fill="none"/>')
    return o


def petit(coul, kind='souris', ventre=None, queue='nue', oreilles='grandes', museau=1.0, collier=None, masque=None, piquants=False):
    """Petit mammifère de profil, plus gros dans le cadre."""
    o = []
    L = {'souris': .9, 'campagnol': .95, 'musaraigne': .85, 'taupe': 1.0, 'loir': .9, 'herisson': 1.0}[kind]
    oo, (hx, hy, tr, tH) = quadrupede(coul, L=L, H=1.15 if kind in ('campagnol', 'taupe', 'herisson') else 1, pattes=.35, tete=1.25,
                                      museau=museau, oreilles=oreilles, queue=queue, ventre=ventre, masque=masque)
    o += oo
    if collier: o.append(f'<path d="M{f(hx - 6)},{f(hy + 6)} q4,4 8,2" stroke="{collier}" stroke-width="3" fill="none"/>')
    if kind == 'taupe':
        o.append(f'<ellipse cx="{f(hx + 6)}" cy="{f(hy + 14)}" rx="6" ry="3.4" fill="#E8C8B8" stroke="{T}" stroke-width=".7"/>')
    if piquants:
        for k in range(26):
            a = math.pi * (.05 + .9 * k / 25); x0 = 48 + 26 * math.cos(a) * .95; y0 = 52 - 14 * math.sin(a) * 1.1
            o.append(f'<path d="M{f(x0)},{f(y0)} l{f(5 * math.cos(a))},{f(-6 * math.sin(a))}" stroke="#4A3A2A" stroke-width="1.6" stroke-linecap="round"/>')
    return o


def onguler(coul, L=1.0, H=1.0, pattes=1.0, bois_style=None, cornes_style=None, **k):
    o, (hx, hy, tr, tH) = quadrupede(coul, L=L, H=H, pattes=pattes, cou=1.0, sabots='#2A2622', **k)
    if bois_style: bois(o, hx, hy, bois_style)
    if cornes_style: cornes(o, hx, hy, cornes_style)
    return o


ROUX, BRUN, GRIS, FAUVE, NOIR, BLANC = '#B8703A', '#7A5A3E', '#8E8A80', '#B89A6A', '#2E2A26', '#F2EEE6'
A = {
  # ongulés
  'cervus-elaphus': lambda: onguler('#9A6A42', 1.05, 1.1, 1.25, 'cerf', queue='courte', bout_queue='#E8D8B8'),
  'capreolus-capreolus': lambda: onguler('#B0764A', .8, .9, 1.1, 'chevreuil', queue='courte', bout_queue=BLANC),
  'dama-dama': lambda: onguler('#B88A56', .95, 1.0, 1.15, 'palme', queue='fine', bout_queue=NOIR, taches=BLANC),
  'cervus-nippon': lambda: onguler('#8A6A4A', .95, 1.0, 1.1, 'sika', queue='courte', bout_queue=BLANC, taches='#E8DCC8'),
  'sus-scrofa': lambda: onguler('#4A3E34', 1.05, 1.25, .7, groin=True, queue='courte', bosse=True, trapu=True, museau=1.4),
  'rupicapra-rupicapra': lambda: onguler('#7A5A3A', .9, 1.0, 1.05, cornes_style='crochet', queue='courte', masque=(BLANC, NOIR)),
  'rupicapra-pyrenaica': lambda: onguler('#9A7A52', .85, .95, 1.05, cornes_style='crochet', queue='courte', masque=(BLANC, NOIR)),
  'capra-ibex': lambda: onguler('#8A806E', 1.0, 1.15, .95, cornes_style='arc', queue='courte', trapu=True),
  'ovis-gmelini': lambda: onguler('#9A6A42', .95, 1.05, .95, cornes_style='spirale', queue='courte', ventre=BLANC),
  # carnivores
  'vulpes-vulpes': lambda: quadrupede(ROUX, .95, .85, .75, museau=1.4, queue='touffue', bout_queue=BLANC, ventre=BLANC)[0],
  'canis-lupus': lambda: quadrupede('#8E8472', 1.05, 1.0, 1.0, museau=1.3, queue='touffue', bout_queue=NOIR, ventre='#D8CCB8')[0],
  'lynx-lynx': lambda: quadrupede('#B8966A', .95, 1.0, 1.0, museau=.6, oreilles='pinceaux', queue='courte', bout_queue=NOIR, taches='#6A5A42')[0],
  'ursus-arctos': lambda: quadrupede('#6A4A30', 1.15, 1.35, .7, museau=1.0, oreilles='rondes', queue='courte', bosse=True, trapu=True, tete=1.2)[0],
  'felis-silvestris': lambda: quadrupede('#9A8A6E', .85, .85, .7, museau=.5, queue='annelee', bout_queue=NOIR, taches='#5A4E3E')[0],
  'genetta-genetta': lambda: quadrupede('#B8AE98', 1.0, .7, .55, museau=1.1, oreilles='grandes', queue='annelee', bout_queue=NOIR, taches=NOIR)[0],
  'meles-meles': lambda: quadrupede('#8E8A80', 1.0, 1.0, .5, museau=1.2, oreilles='rondes', queue='courte', trapu=True, masque=(NOIR, BLANC))[0],
  'martes-martes': lambda: quadrupede('#6A4A30', 1.0, .7, .5, museau=1.0, oreilles='rondes', queue='touffue', ventre='#E8B04A')[0],
  'martes-foina': lambda: quadrupede('#7A6450', 1.0, .7, .5, museau=1.0, oreilles='rondes', queue='touffue', ventre=BLANC)[0],
  'mustela-putorius': lambda: quadrupede('#4A3A2E', .95, .7, .45, museau=.9, oreilles='rondes', queue='fine', masque=('#E8E0D0', NOIR))[0],
  'mustela-nivalis': lambda: quadrupede('#9A6A42', .9, .5, .35, museau=.8, oreilles='rondes', queue='courte', ventre=BLANC, tete=.8)[0],
  'mustela-erminea': lambda: quadrupede('#8A5E3A', .95, .55, .38, museau=.8, oreilles='rondes', queue='fine', bout_queue=NOIR, ventre=BLANC, tete=.85)[0],
  'lutra-lutra': lambda: quadrupede('#5A4434', 1.15, .7, .4, museau=.8, oreilles='rondes', queue='fine', ventre='#A89A88')[0],
  'mustela-lutreola': lambda: quadrupede('#3E2E24', .95, .65, .4, museau=.8, oreilles='rondes', queue='fine', masque=(None or '#3E2E24', BLANC))[0],
  'neogale-vison': lambda: quadrupede('#2E241E', .95, .65, .4, museau=.8, oreilles='rondes', queue='fine')[0],
  'procyon-lotor': lambda: quadrupede('#8A847A', .95, .9, .6, museau=.9, oreilles='grandes', queue='annelee', bout_queue=NOIR, masque=(NOIR,))[0],
  'nyctereutes-procyonoides': lambda: quadrupede('#8A7A62', .9, .95, .5, museau=1.1, oreilles='rondes', queue='courte', masque=(NOIR,), trapu=True)[0],
  # lièvres
  'lepus-europaeus': lambda: quadrupede('#A07A52', .9, 1.0, .75, museau=.8, oreilles='longues_noires', queue='courte', bout_queue=BLANC)[0],
  'oryctolagus-cuniculus': lambda: quadrupede('#8A7A68', .8, 1.0, .45, museau=.7, oreilles='longues', queue='courte', bout_queue=BLANC)[0],
  'lepus-timidus': lambda: quadrupede('#EAE6DE', .9, 1.0, .7, museau=.8, oreilles='longues_noires', queue='courte')[0],
  # rongeurs moyens
  'sciurus-vulgaris': lambda: quadrupede('#B8602A', .75, .9, .45, museau=.7, oreilles='pinceaux', queue='panache', ventre=BLANC)[0],
  'tamias-sibiricus': lambda: quadrupede('#A07A4A', .7, .85, .4, museau=.7, oreilles='rondes', queue='panache', masque=(NOIR, BLANC))[0],
  'marmota-marmota': lambda: quadrupede('#8A7052', .95, 1.25, .35, museau=.7, oreilles='rondes', queue='courte', trapu=True)[0],
  'castor-fiber': lambda: quadrupede('#6A4A32', 1.05, 1.2, .3, museau=.8, oreilles='rondes', queue='plate', trapu=True)[0],
  'myocastor-coypus': lambda: quadrupede('#7A604A', 1.0, 1.1, .32, museau=.9, oreilles='rondes', queue='nue', trapu=True)[0],
  'ondatra-zibethicus': lambda: quadrupede('#6A5036', .85, 1.05, .3, museau=.8, oreilles='rondes', queue='plate', trapu=True)[0],
  'rattus-norvegicus': lambda: quadrupede('#7A6A5A', .85, .9, .35, museau=1.1, oreilles='rondes', queue='nue')[0],
  'rattus-rattus': lambda: quadrupede('#4A423A', .75, .8, .35, museau=1.1, oreilles='grandes', queue='nue')[0],
  'mus-musculus': lambda: petit('#8E867A', 'souris', ventre='#B8B0A4', oreilles='grandes'),
  'glis-glis': lambda: petit('#9A968E', 'loir', ventre=BLANC, queue='touffue', oreilles='rondes'),
  'eliomys-quercinus': lambda: petit('#9A7A5A', 'loir', ventre=BLANC, queue='fine', oreilles='grandes', masque=(NOIR,)),
  'muscardinus-avellanarius': lambda: petit('#D08A3A', 'loir', queue='touffue', oreilles='rondes'),
  'cricetus-cricetus': lambda: petit('#B07A4A', 'campagnol', ventre=NOIR, queue='courte', oreilles='rondes'),
  'apodemus-sylvaticus': lambda: petit('#9A6E46', 'souris', ventre='#D8D0C4', oreilles='grandes'),
  'apodemus-flavicollis': lambda: petit('#B0703A', 'souris', ventre=BLANC, oreilles='grandes', collier='#E8B83A'),
  'micromys-minutus': lambda: petit('#C8803A', 'souris', ventre=BLANC, oreilles='rondes'),
  'clethrionomys-glareolus': lambda: petit('#A8603A', 'campagnol', ventre='#B8B0A4', queue='courte', oreilles='rondes', museau=.7),
  'microtus-arvalis': lambda: petit('#9A8A6E', 'campagnol', queue='courte', oreilles='rondes', museau=.7),
  'microtus-agrestis': lambda: petit('#6A5A44', 'campagnol', queue='courte', oreilles='rondes', museau=.7),
  'arvicola-amphibius': lambda: petit('#6A5642', 'campagnol', queue='fine', oreilles='rondes', museau=.7),
  'arvicola-sapidus': lambda: petit('#7A6A56', 'campagnol', queue='fine', oreilles='rondes', museau=.7),
  'chionomys-nivalis': lambda: petit('#A8A496', 'campagnol', queue='fine', oreilles='rondes', museau=.7),
  # insectivores
  'erinaceus-europaeus': lambda: petit('#9A8A70', 'herisson', queue='courte', oreilles='rondes', museau=1.2, piquants=True),
  'talpa-europaea': lambda: petit('#2E2A2A', 'taupe', queue='courte', oreilles=None, museau=1.3),
  'galemys-pyrenaicus': lambda: petit('#6A5A4A', 'musaraigne', queue='fine', oreilles=None, museau=2.0),
  'crocidura-russula': lambda: petit('#8A7A6A', 'musaraigne', queue='fine', oreilles='rondes', museau=1.7),
  'sorex-coronatus': lambda: petit('#5A4636', 'musaraigne', ventre='#A89A8A', queue='fine', oreilles=None, museau=1.7),
  'sorex-minutus': lambda: petit('#7A5E46', 'musaraigne', queue='fine', oreilles=None, museau=1.6),
  'neomys-fodiens': lambda: petit('#1E1C1C', 'musaraigne', ventre=BLANC, queue='fine', oreilles=None, museau=1.7),
  'suncus-etruscus': lambda: petit('#9A8E80', 'musaraigne', queue='fine', oreilles='grandes', museau=1.6),
  # chauves-souris
  'pipistrellus-pipistrellus': lambda: chauve_souris('#7A5E46', 'petites', taille=.75),
  'eptesicus-serotinus': lambda: chauve_souris('#5A4434', 'petites', taille=1.0),
  'nyctalus-noctula': lambda: chauve_souris('#B0783E', 'petites', taille=1.0),
  'plecotus-auritus': lambda: chauve_souris('#8A7260', 'immenses', taille=.85),
  'rhinolophus-ferrumequinum': lambda: chauve_souris('#8A7A6A', 'grandes', fer=True, taille=1.0),
  'rhinolophus-hipposideros': lambda: chauve_souris('#8A7A6A', 'grandes', fer=True, taille=.7),
  'myotis-daubentonii': lambda: chauve_souris('#7A6450', 'petites', taille=.85, ventre='#D8D0C4'),
  'myotis-myotis': lambda: chauve_souris('#7A6450', 'grandes', taille=1.1, ventre=BLANC),
}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for sid, dessin in A.items():
        open(os.path.join(OUT, sid + '.svg'), 'w', encoding='utf-8').write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-5 -5 110 110">\n' + '\n'.join(dessin()) + '\n</svg>\n')
    print(len(A), 'schémas')
