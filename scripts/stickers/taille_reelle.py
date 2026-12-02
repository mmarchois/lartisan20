"""Planche A4 à imprimer à 100 % : le sticker retenu en taille réelle, avec la taille à saisir pour la commande.

    python scripts/stickers/taille_reelle.py scripts/stickers/propositions/taille-reelle-a4.svg
    rsvg-convert -f pdf taille-reelle-a4.svg -o taille-reelle-a4.pdf
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_stickers as g  # noqa: E402

KEY = "F50"          # format retenu le 02/12/2026 (blanc, sans e-mail)
BLEED = 2.0
GREY = "#55534e"
CUT = "#9a9892"


def sticker(key, x, y):
    _, fn = g.VARIANTS[key]
    W, H, bg, body = fn(None)
    back = "".join(f'<rect x="{g._n(a)}" y="{g._n(b)}" width="{g._n(w)}" height="{g._n(h)}" fill="{c}"/>'
                   for _, a, b, w, h, c in bg)
    cut = (f'<rect x="0" y="0" width="{g._n(W)}" height="{g._n(H)}" fill="none" stroke="{CUT}" '
           f'stroke-width="0.15" stroke-dasharray="1 0.8"/>')
    return f'<g transform="translate({g._n(x)} {g._n(y)})">{back}{body}{cut}</g>', W, H


def main(path):
    out, m = "", 20.0
    W, H = g.VARIANTS[KEY][1](None)[:2]
    size = f"{g._n(W)} x {g._n(H)} mm"
    bleed = f"{g._n(W + 2 * BLEED)} x {g._n(H + 2 * BLEED)} mm"

    out += g.text("Sticker de tableau, taille réelle", m, 26, 6.0, 700, g.INK)[0]
    out += g.text("Imprimer à 100 %, sans « ajuster à la page ». Le trait ci-dessous doit mesurer 50 mm à la règle.",
                  m, 33, 3.0, 500, GREY)[0]

    # trait de contrôle de 50 mm
    ry = 43.0
    out += (f'<path d="M{m} {ry}h50M{m} {ry - 1.5}v3M{m + 50} {ry - 1.5}v3" fill="none" stroke="{g.INK}" '
            f'stroke-width="0.25"/>')
    out += g.text("50 mm", m + 53, ry + 1.1, 3.0, 600, g.INK)[0]

    # le format retenu, en deux exemplaires (un à découper, un à garder)
    y = 60.0
    t, w = g.text(size, m, y, 4.2, 700, g.INK)
    out += t + g.text("format retenu, un peu moins de 3 modules de large", m + w + 2.5, y, 3.0, 500, GREY)[0]
    s, sw, sh = sticker(KEY, m, y + 5)
    out += s + sticker(KEY, m + sw + 12, y + 5)[0]

    # la taille à saisir chez l'imprimeur
    y = y + 5 + sh + 22
    bw, bh = 170.0, 52.0
    out += (f'<rect x="{m}" y="{g._n(y)}" width="{bw}" height="{bh}" rx="2" fill="none" stroke="{g.INK}" '
            f'stroke-width="0.3"/>')
    out += g.text("POUR LA COMMANDE", m + 7, y + 9.5, 2.6, 700, GREY, 0.14)[0]
    t, w = g.text(size, m + 7, y + 23, 10.0, 700, g.INK)
    out += t + g.text("largeur x hauteur", m + 7 + w + 4, y + 23, 3.4, 500, GREY)[0]
    out += g.text("Taille à saisir dans « Taille personnalisée ». Fichier à envoyer : sticker-tableau.pdf",
                  m + 7, y + 33, 3.2, 500, g.INK)[0]
    out += g.text(f"Si l'imprimeur demande du fond perdu : sticker-tableau-fond-perdu.pdf, {bleed}",
                  m + 7, y + 40, 3.2, 500, g.INK)[0]
    out += g.text(f"({g._n(BLEED)} mm de plus de chaque côté, le sticker fini fait toujours {size}).",
                  m + 7, y + 45.5, 3.2, 500, g.INK)[0]

    svg = ('<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="210mm" '
           f'height="297mm" viewBox="0 0 210 297"><rect width="210" height="297" fill="#ffffff"/>{out}</svg>\n')
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(svg)
    print(path, "·", size, "· fond perdu", bleed)


if __name__ == "__main__":
    main(sys.argv[1])
