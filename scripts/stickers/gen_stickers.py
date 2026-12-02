#!/usr/bin/env python3
"""Stickers de tableau électrique L'artisan 2.0.

Contenu : logo (picto + L'ARTISAN 2.0), date de réalisation à remplir au marqueur, QR code
vers le site. Rien d'autre : l'adresse e-mail, validée le 01/12/2026, a été retirée le 02/12/2026
(« il y a le QR code de toute façon »).

Unités : 1 = 1 mm. Textes vectorisés (HarfBuzz + contours), QR en carrés pleins.

Usage :
    python gen_stickers.py <dossier_sortie> [variantes...] [--fond-perdu 2] [--coins 0] [--date 08/12/2026]

Sans variante : toutes + planche « planche.svg ». Formats réduits : B50, B45, B40, C50, C45, C40. Sans date : E55, E50.
Sans e-mail : F50, F45 (blanc), G50 (bandeau noir). Dépendances : segno, uharfbuzz, fonttools.
Rendu PNG : rsvg-convert -d 600 -p 600 fichier.svg -o fichier.png

Retenu le 02/12/2026 : F50, blanc, 50 x 33 mm, avec la date et sans e-mail (40 x 27 et 45 x 30 écartés
pour la lisibilité ; le bandeau noir G50, essayé pour coller à la DA du site, écarté après comparaison sur
un tableau). Fichiers d'impression dans images/stickers/
(sticker-tableau.* et sticker-tableau-fond-perdu.*, en SVG, PNG 1200 dpi et PDF) :
    format fini  : gen_stickers.py <tmp> F50 --coins 0        (50 x 33 mm, coins droits)
    fond perdu   : gen_stickers.py <tmp> F50 --fond-perdu 2   (54 x 37 mm)
    PDF          : rsvg-convert -f pdf fichier.svg -o fichier.pdf (sans risque, il n'y a plus de texte vivant)
"""
import os
import sys

import segno
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONT = os.path.expanduser("~/Library/Fonts/InterTight[wght].ttf")
URL = "https://lartisan20.fr"
EMAIL = "contact@lartisan20.fr"

INK = "#0f0f10"
GOLD = "#E8B547"
WHITE = "#fafaf7"
PAPER = "#ffffff"
GUIDE = "#b4b2ab"

# ---------------------------------------------------------------- texte vectorisé
_face = hb.Face(hb.Blob.from_file_path(FONT))
UPM = _face.upem
CAP = TTFont(FONT)["OS/2"].sCapHeight / UPM
_fonts = {}


def _font(weight):
    if weight not in _fonts:
        f = hb.Font(_face)
        f.set_variations({"wght": weight})
        _fonts[weight] = f
    return _fonts[weight]


def _n(v):
    return f"{v:.3f}".rstrip("0").rstrip(".")


def shape(s, size, weight, tracking=0.0):
    """Retourne ([(gid, x, y)], largeur) ; tracking en em."""
    f = _font(weight)
    buf = hb.Buffer()
    buf.add_str(s)
    buf.guess_segment_properties()
    hb.shape(f, buf, {"kern": True, "liga": False})
    k = size / UPM
    x, out = 0.0, []
    n = len(buf.glyph_infos)
    for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
        out.append((info.codepoint, x + pos.x_offset * k, pos.y_offset * k))
        x += pos.x_advance * k + (tracking * size if i < n - 1 else 0)
    return out, x


def text(s, x, y, size, weight=700, fill=WHITE, tracking=0.0, anchor="start"):
    """Texte en contours. (x, y) = origine sur la ligne de base. Retourne (svg, largeur)."""
    glyphs, w = shape(s, size, weight, tracking)
    x0 = x - (w if anchor == "end" else w / 2 if anchor == "middle" else 0)
    k = size / UPM
    f = _font(weight)
    pen = SVGPathPen(None, ntos=_n)
    for gid, gx, gy in glyphs:
        f.draw_glyph_with_pen(gid, TransformPen(pen, (k, 0, 0, -k, x0 + gx, y - gy)))
    return f'<path d="{pen.getCommands()}" fill="{fill}"/>', w


# ---------------------------------------------------------------- logo
PICTO = (
    '<path d="M522.3,848.2c-13.5,0-27-3.5-39.1-10.4l-199.3-115.1c-24.1-13.9-39.1-39.8-39.1-67.6v-230.1c0-27.8,15-53.7,39.1-67.6l199.3-115.1c24.1-13.9,54-13.9,78.1,0l199.3,115.1c24.1,13.9,39.1,39.8,39.1,67.6v230.1c0,27.8-15,53.7-39.1,67.6l-199.3,115.1c-12,7-25.5,10.4-39.1,10.4ZM522.3,247.9c-10.7,0-21.4,2.8-31,8.3l-199.3,115.1c-19.1,11-31,31.6-31,53.7v230.1c0,22.1,11.9,42.6,31,53.7l199.3,115.1c19.1,11,42.9,11,62,0l199.3-115.1c19.1-11,31-31.6,31-53.7v-230.1c0-22.1-11.9-42.6-31-53.7l-199.3-115.1c-9.6-5.5-20.3-8.3-31-8.3Z"/>'
    '<path d="M522.3,570c-4.5,0-8.1-3.6-8.1-8.1v-191.9c0-4.5,3.6-8.1,8.1-8.1s8.1,3.6,8.1,8.1v191.9c0,4.5-3.6,8.1-8.1,8.1Z"/>'
    '<path d="M641.1,618.1h-229.1c-4.5,0-8.1-3.6-8.1-8.1s3.6-8.1,8.1-8.1h229.1c4.5,0,8.1,3.6,8.1,8.1s-3.6,8.1-8.1,8.1Z"/>'
    '<path d="M607.4,681.9h-161.5c-4.5,0-8.1-3.6-8.1-8.1s3.6-8.1,8.1-8.1h161.5c4.5,0,8.1,3.6,8.1,8.1s-3.6,8.1-8.1,8.1Z"/>'
    '<path d="M676.4,547.1h-308.2c-4.5,0-8.1-3.6-8.1-8.1s3.6-8.1,8.1-8.1h308.2c4.5,0,8.1,3.6,8.1,8.1s-3.6,8.1-8.1,8.1Z"/>'
)
# Boîte englobante du picto, trait compris, dans son repère d'origine.
PX0, PY0, PW, PH = 241.8, 228.7, 561.0, 622.5


def picto(x, y, h, color):
    s = h / PH
    g = (f'<g transform="translate({_n(x - PX0 * s)} {_n(y - PY0 * s)}) scale({s:.5f})" fill="{color}" '
         f'stroke="{color}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">{PICTO}</g>')
    return g, PW * s


def _rsb(ch, size, weight=700):
    """Approche droite du glyphe : pour caler le bord d'encre et non l'avance."""
    f = _font(weight)
    gid = f.get_nominal_glyph(ord(ch))
    ext = f.get_glyph_extents(gid)
    return (f.get_glyph_h_advance(gid) - ext.x_bearing - ext.width) * size / UPM


def logo_width(size):
    cap = CAP * size
    return (PW * cap * 1.37 / PH + cap * 0.40 + shape("L\u2019ARTISAN", size, 700, -0.03)[1] + 0.24 * size
            + shape("2.0", size, 700, -0.03)[1] - _rsb("0", size))


def logo(x, y, ink, size=None, width=None, gold=GOLD):
    """Picto + L'ARTISAN 2.0 sur une ligne. y = haut du picto. Donner le corps (size) ou la largeur
    d'encre voulue (width). Retourne (svg, largeur, hauteur)."""
    if size is None:
        size = width / logo_width(1.0)
    cap = CAP * size
    ph = cap * 1.37
    pw = PW * ph / PH
    _, w1 = shape("L\u2019ARTISAN", size, 700, -0.03)
    base = y + ph / 2 + cap / 2
    xt = x + pw + cap * 0.40
    p, _ = picto(x, y, ph, ink)
    t1, _ = text("L\u2019ARTISAN", xt, base, size, 700, ink, -0.03)
    t2, _ = text("2.0", xt + w1 + 0.24 * size, base, size, 700, gold, -0.03)
    return p + t1 + t2, logo_width(size), ph


# ---------------------------------------------------------------- QR
_qr = segno.make(URL, error="m", boost_error=False)  # version 2, 25 modules : modules plus gros
QR_N = len(_qr.matrix)


def qr(x, y, side, color=INK):
    """Modules en carrés pleins, sans zone de silence. (x, y) = coin haut-gauche, side = côté."""
    u = side / QR_N
    d = []
    for r, row in enumerate(_qr.matrix):
        c = 0
        while c < QR_N:
            if row[c]:
                run = 1
                while c + run < QR_N and row[c + run]:
                    run += 1
                d.append(f"M{c} {r}h{run}v1h-{run}z")
                c += run
            else:
                c += 1
    return (f'<path transform="translate({_n(x)} {_n(y)}) scale({u:.5f})" d="{"".join(d)}" fill="{color}" '
            f'shape-rendering="crispEdges"/>')


def qr_tile(x, y, side, radius, tile=WHITE, color=INK):
    """Tuile claire avec zone de silence de 4 modules. Retourne (svg, taille d'un module)."""
    u = side / (QR_N + 8)
    return (f'<rect x="{_n(x)}" y="{_n(y)}" width="{_n(side)}" height="{_n(side)}" rx="{_n(radius)}" fill="{tile}"/>'
            + qr(x + 4 * u, y + 4 * u, QR_N * u, color)), u


# ---------------------------------------------------------------- e-mail et date
def envelope(x, y, w, color, cut):
    h = w * 0.72
    sw = w * 0.085
    return (f'<rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" rx="{_n(h * 0.17)}" fill="{color}"/>'
            f'<path d="M{_n(x + w * 0.14)} {_n(y + h * 0.24)}L{_n(x + w * 0.5)} {_n(y + h * 0.60)}'
            f'L{_n(x + w * 0.86)} {_n(y + h * 0.24)}" fill="none" stroke="{cut}" stroke-width="{_n(sw)}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'), h


def email(x, base, size, ink, icon, cut, anchor="start"):
    """Icône enveloppe + adresse. base = ligne de base du texte. Retourne (svg, largeur)."""
    iw = size * 1.45
    gap = size * 0.50
    _, tw = shape(EMAIL, size, 600)
    total = iw + gap + tw
    x0 = x - (total if anchor == "end" else total / 2 if anchor == "middle" else 0)
    xh = 0.53 * size  # centre optique des minuscules
    ih = iw * 0.72
    e, _ = envelope(x0, base - xh / 2 - ih / 2, iw, icon, cut)
    t, _ = text(EMAIL, x0 + iw + gap, base, size, 600, ink)
    return e + t, total


def email_fit(x, base, width, max_size, ink, icon, cut, anchor="start"):
    size = max_size
    _, tw = shape(EMAIL, 1.0, 600)
    size = min(max_size, width / (1.45 + 0.50 + tw))
    return email(x, base, size, ink, icon, cut, anchor)


def date_label(x, base, size, color):
    return text("RÉALISÉ LE", x, base, size, 700, color, 0.14)[0]


def _slashes(x, y, w, h, color, fxs=(0.29, 0.56)):
    out = ""
    for fx in fxs:
        cx = x + w * fx
        out += (f'<path d="M{_n(cx + h * 0.11)} {_n(y + h * 0.24)}L{_n(cx - h * 0.11)} {_n(y + h * 0.76)}" '
                f'stroke="{color}" stroke-width="0.3" stroke-linecap="round" fill="none"/>')
    return out


def date_box(x, y, w, h, date=None, fill=WHITE):
    """Champ blanc à remplir au marqueur (ou date imprimée si fournie)."""
    out = f'<rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" rx="1.1" fill="{fill}"/>'
    if date:
        size = h * 0.52
        return out + text(date, x + w / 2, y + h / 2 + CAP * size / 2, size, 600, INK, 0.02, "middle")[0]
    return out + _slashes(x, y, w, h, GUIDE)


def date_line(x, y, w, h, date=None, color=INK):
    """Ligne d'écriture sur fond blanc : trois segments et deux barres."""
    if date:
        size = h * 0.62
        return text(date, x, y + h, size, 600, color, 0.02)[0]
    out = _slashes(x, y - h * 0.05, w, h * 1.05, color, (0.27, 0.60))
    for a, b in ((0.0, 0.21), (0.33, 0.54), (0.66, 1.0)):
        out += (f'<path d="M{_n(x + w * a)} {_n(y + h)}H{_n(x + w * b)}" stroke="{color}" stroke-width="0.3" '
                f'stroke-linecap="round" fill="none"/>')
    return out


# ---------------------------------------------------------------- variantes
def variant_a(date=None):
    """A · Noir, 60 x 40 mm."""
    W, H, m = 60.0, 40.0, 4.0
    lg, _, lh = logo(m, m, WHITE, width=W - 2 * m)
    body = lg
    side = 20.4
    qy = H - m - side
    body += qr_tile(W - m - side, qy, side, 1.5)[0]
    cw = W - 2 * m - side - 3.6
    body += date_label(m, qy + CAP * 2.05, 2.05, GOLD)
    body += date_box(m, qy + 3.3, cw, side - 3.3 - 6.0, date)
    body += email_fit(m, H - m - 0.5, cw, 2.75, WHITE, GOLD, INK)[0]
    return W, H, [("rect", 0, 0, W, H, INK)], body


def _light(W, H, m, top, date, mail=True):
    """Bas commun aux variantes claires : QR sans tuile, ligne d'écriture, e-mail. top = bas de l'en-tête.

    Sans e-mail : le libellé s'aligne sur le haut du QR, la ligne d'écriture sur le bas.
    """
    side = min(18.5, H - m - top - 4.4)
    qx, qy = W - m - side, H - m - side
    cw = qx - m - 4.4
    if not mail:
        return (qr(qx, qy, side, INK) + date_label(m, qy + CAP * 2.3, 2.3, INK)
                + date_line(m, qy + side - 0.15 - 9.0, cw, 9.0, date))
    return (qr(qx, qy, side, INK) + date_label(m, qy + CAP * 2.05, 2.05, INK)
            + date_line(m, qy + 4.8, cw, 6.2, date) + email_fit(m, H - m - 0.2, cw, 2.75, INK, GOLD, PAPER)[0])


def variant_b(date=None, logo_w=40.0, H=40.0, mail=True):
    """B · Bicolore, 60 x 40 mm : bandeau noir pour le logo, bas blanc à écrire."""
    W, m = 60.0, 4.0
    lh = logo(0, 0, WHITE, width=logo_w)[2]
    band = lh + 7.2
    body = logo(m, (band - lh) / 2, WHITE, width=logo_w)[0] + _light(W, H, m, band + 0.9, date, mail)
    bg = [("rect", 0, 0, W, H, PAPER), ("rect", 0, 0, W, band, INK), ("rule", 0, band, W, 0.9, GOLD)]
    return W, H, bg, body


def variant_c(date=None, logo_w=40.0, H=40.0, mail=True):
    """C · Blanc, 60 x 40 mm : discret sur un tableau blanc, toute la surface s'écrit."""
    W, m = 60.0, 4.0
    lg, _, lh = logo(m, m + 0.4, INK, width=logo_w)
    rule = m + 0.4 + lh + 2.6
    body = lg + f'<rect x="{_n(m)}" y="{_n(rule)}" width="9" height="0.8" fill="{GOLD}"/>'
    body += _light(W, H, m, rule + 0.8, date, mail)
    return W, H, [("rect", 0, 0, W, H, PAPER)], body


def variant_f(date=None, logo_w=40.0, H=40.0):
    """F · Blanc sans e-mail : logo, date et QR, rien d'autre (le QR mène au site, donc au contact)."""
    return variant_c(date, logo_w, H, mail=False)


def variant_g(date=None, logo_w=40.0, H=40.0):
    """G · Bicolore sans e-mail : le bandeau noir de B (la DA du site), logo, date et QR."""
    return variant_b(date, logo_w, H, mail=False)


def variant_d(date=None):
    """D · Bandeau noir, 100 x 25 mm : pour le bord du capot ou la porte."""
    W, H, m = 100.0, 25.0, 3.6
    side = H - 2 * m
    body = qr_tile(W - m - side, m, side, 1.4)[0]
    lg, lw, lh = logo(m, m, WHITE, width=39.0)
    body += lg
    body += email_fit(m, H - m - 0.5, lw, 2.75, WHITE, GOLD, INK)[0]
    dx = m + lw + 5.4
    dw = W - m - side - 4.4 - dx
    body += date_label(dx, m + CAP * 2.05, 2.05, GOLD)
    body += date_box(dx, m + 3.5, dw, side - 3.5, date)
    return W, H, [("rect", 0, 0, W, H, INK)], body


def variant_e(date=None, W=50.0, H=20.0):
    """E · Blanc sans date : logo et e-mail à gauche sur la même largeur, QR à droite."""
    m = 3.0 if H <= 20 else 3.5
    side = H - 2 * m
    qx = W - m - side
    cw = qx - 2 * m
    lg, _, lh = logo(m, m, INK, width=cw)
    body = lg + f'<rect x="{_n(m)}" y="{_n(m + lh + 1.9)}" width="7" height="0.6" fill="{GOLD}"/>'
    body += qr(qx, m, side, INK) + email_fit(m, H - m - 0.15, cw, 2.75, INK, GOLD, PAPER)[0]
    return W, H, [("rect", 0, 0, W, H, PAPER)], body


def scaled(fn, width, height):
    """Le même dessin dans un format plus petit : échelle uniforme calée sur la largeur (base 60 mm)."""
    def f(date=None):
        k = width / 60.0
        _, _, bg, body = fn(date, H=height / k)
        bg = [(kind, x * k, y * k, w * k, h * k, c) for kind, x, y, w, h, c in bg]
        return float(width), float(height), bg, f'<g transform="scale({k:.5f})">{body}</g>'
    return f


VARIANTS = {
    "A": ("Noir", variant_a),
    "B1": ("Bicolore, logo de 40 mm", lambda date=None: variant_b(date, 40.0)),
    "B2": ("Bicolore, logo de 33 mm", lambda date=None: variant_b(date, 33.0)),
    "C1": ("Blanc, logo de 40 mm", lambda date=None: variant_c(date, 40.0)),
    "C2": ("Blanc, logo de 33 mm", lambda date=None: variant_c(date, 33.0)),
    "D": ("Bandeau", variant_d),
    "B50": ("Bicolore", scaled(variant_b, 50, 33)),
    "B45": ("Bicolore", scaled(variant_b, 45, 30)),
    "B40": ("Bicolore", scaled(variant_b, 40, 27)),
    "C50": ("Blanc", scaled(variant_c, 50, 33)),
    "C45": ("Blanc", scaled(variant_c, 45, 30)),
    "C40": ("Blanc", scaled(variant_c, 40, 27)),
    "E55": ("Blanc sans date", lambda date=None: variant_e(date, 55.0, 22.0)),
    "E50": ("Blanc sans date", lambda date=None: variant_e(date, 50.0, 20.0)),
    "F50": ("Blanc sans e-mail", scaled(variant_f, 50, 33)),
    "F45": ("Blanc sans e-mail", scaled(variant_f, 45, 30)),
    "G50": ("Bicolore sans e-mail", scaled(variant_g, 50, 33)),
}


# ---------------------------------------------------------------- assemblage
def _background(bg, W, H, bleed, radius):
    """Fond perdu : les aplats débordent, coins droits. Aperçu : coins arrondis."""
    out = ""
    if bleed:
        for kind, x, y, w, h, c in bg:
            x0 = x - bleed if abs(x) < 1e-6 else x
            x1 = x + w + bleed if abs(x + w - W) < 1e-6 else x + w
            y0 = y - bleed if abs(y) < 1e-6 else y
            y1 = y + h + bleed if abs(y + h - H) < 1e-6 else y + h
            out += f'<rect x="{_n(x0)}" y="{_n(y0)}" width="{_n(x1 - x0)}" height="{_n(y1 - y0)}" fill="{c}"/>'
        return out, ""
    clip = f'<clipPath id="trim"><rect x="0" y="0" width="{_n(W)}" height="{_n(H)}" rx="{_n(radius)}"/></clipPath>'
    for kind, x, y, w, h, c in bg:
        out += f'<rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" fill="{c}"/>'
    return f'<g clip-path="url(#trim)">{out}</g>', clip


def sticker_svg(key, bleed=0.0, date=None, radius=2.0):
    name, fn = VARIANTS[key]
    W, H, bg, body = fn(date)
    back, defs = _background(bg, W, H, bleed, radius)
    b = bleed
    head = (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<!-- L’artisan 2.0 · sticker de tableau · variante {key} ({name}) · {_n(W)} x {_n(H)} mm'
            f'{f" + {_n(b)} mm de fond perdu" if b else ""} · 1 unité = 1 mm · textes vectorisés · QR {URL}. '
            f'Généré par scripts/stickers/gen_stickers.py. -->\n')
    return (head + f'<svg xmlns="http://www.w3.org/2000/svg" width="{_n(W + 2 * b)}mm" height="{_n(H + 2 * b)}mm" '
            f'viewBox="{_n(-b)} {_n(-b)} {_n(W + 2 * b)} {_n(H + 2 * b)}">\n'
            f'{"<defs>" + defs + "</defs>" if defs else ""}{back}\n{body}\n</svg>\n'), W, H


def sheet_svg(keys, date=None):
    """Planche d'aperçus : les variantes à la même échelle, sur un gris de tableau."""
    pad, gap, cap_h = 12.0, 12.0, 8.0
    items = []
    for k in keys:
        name, fn = VARIANTS[k]
        W, H, bg, body = fn(date)
        items.append((k, name, W, H, bg, body))
    rows, row, roww = [], [], 0.0
    for it in items:
        if row and (it[0][0] != row[-1][0][0] or roww + gap + it[2] > 240.0):
            rows.append(row)
            row, roww = [], 0.0
        roww += (gap if row else 0) + it[2]
        row.append(it)
    if row:
        rows.append(row)
    SW = 2 * pad + max(sum(i[2] for i in r) + gap * (len(r) - 1) for r in rows)
    out, defs, y = "", "", pad
    for r in rows:
        x = pad
        for k, name, W, H, bg, body in r:
            out += text(k, x, y + 4.4, 4.6, 700, INK)[0]
            kw = text(k, x, y + 4.4, 4.6, 700, INK)[1]
            out += text(f"{name} · {_n(W)} x {_n(H)} mm", x + kw + 2.0, y + 4.4, 3.0, 500, "#55534e")[0]
            defs += (f'<clipPath id="trim{k}"><rect x="0" y="0" width="{_n(W)}" height="{_n(H)}" rx="2"/></clipPath>')
            back = "".join(f'<rect x="{_n(a)}" y="{_n(b)}" width="{_n(w)}" height="{_n(h)}" fill="{c}"/>'
                           for _, a, b, w, h, c in bg)
            out += (f'<g transform="translate({_n(x)} {_n(y + cap_h)})">'
                    f'<rect x="0.35" y="0.5" width="{_n(W)}" height="{_n(H)}" rx="2" fill="#000" opacity="0.10"/>'
                    f'<g clip-path="url(#trim{k})">{back}</g>{body}</g>')
            x += W + gap
        y += cap_h + max(i[3] for i in r) + gap
    SH = y - gap + pad
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{_n(SW)}mm" '
            f'height="{_n(SH)}mm" viewBox="0 0 {_n(SW)} {_n(SH)}"><defs>{defs}</defs>'
            f'<rect width="{_n(SW)}" height="{_n(SH)}" fill="#e4e2dc"/>{out}</svg>\n')


def main(argv):
    args, bleed, date, radius = [], 0.0, None, 2.0
    it = iter(argv)
    for a in it:
        if a == "--fond-perdu":
            bleed = float(next(it))
        elif a == "--date":
            date = next(it)
        elif a == "--coins":
            radius = float(next(it))
        else:
            args.append(a)
    if not args:
        sys.exit(__doc__)
    out = args[0]
    keys = [k.upper() for k in args[1:]] or list(VARIANTS)
    os.makedirs(out, exist_ok=True)
    for k in keys:
        svg, W, H = sticker_svg(k, bleed, date, radius)
        path = os.path.join(out, f"sticker-{k.lower()}.svg")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(svg)
        print(f"{path}  {_n(W)} x {_n(H)} mm" + (f" + {_n(bleed)} mm de fond perdu" if bleed else ""))
    if len(keys) > 1 and not bleed:
        path = os.path.join(out, "planche.svg")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(sheet_svg(keys, date))
        print(path)
    print(f"QR : {URL} · {QR_N} modules")


if __name__ == "__main__":
    main(sys.argv[1:])
