"""Simulation : stickers posés sur le coffret de l'atelier de poterie (photo frontale).

À lancer depuis la racine du dépôt :
    python scripts/stickers/mockup.py <sortie.jpg> b50,b45,b40 c50,c45,c40

Chaque argument donne un panneau : les stickers de scripts/stickers/propositions/ (sticker-<clé>.svg) sont
posés côte à côte, à l'échelle, dans le bandeau bas du capot. Dépendances : opencv-python-headless, numpy,
et rsvg-convert dans le PATH.
"""
import re
import subprocess
import sys
import tempfile

import cv2
import numpy as np

PROPS = "scripts/stickers/propositions"
K = 1.8327            # facteur entre la vignette de repérage (618 px de large) et la photo d'origine
PX_MM = 464 / 250.0   # coffret 13 modules : environ 250 mm de large pour 464 px
ZOOM = 2.4
X0, YC, GAP_MM = 172, 600, 9.0   # départ à gauche et axe vertical du bandeau bas (repère vignette), écart


def load(key, tmp):
    svg = f"{PROPS}/sticker-{key}.svg"
    w_mm, h_mm = (float(v) for v in re.search(r'width="([\d.]+)mm" height="([\d.]+)mm"', open(svg).read()).groups())
    png = f"{tmp}/{key}.png"
    subprocess.run(["rsvg-convert", "-w", "1200", svg, "-o", png], check=True)
    return cv2.imread(png, cv2.IMREAD_UNCHANGED), w_mm, h_mm


def paste(img, st, x, y, sw, sh):
    st = cv2.resize(st, (sw, sh), interpolation=cv2.INTER_AREA).astype(np.float32)
    rgb, a = st[..., :3], st[..., 3] / 255.0
    roi = img[y:y + sh, x:x + sw]
    light = np.median(roi.reshape(-1, 3), axis=0) / 255.0        # teinte et lumière du capot à cet endroit
    rgb = np.clip(rgb * light * 1.025, 0, 255)                    # vinyle un rien plus clair que le plastique
    rim = np.clip((a - cv2.GaussianBlur(a, (0, 0), 1.2)) * 3.0, 0, 1)[..., None]
    rgb = cv2.GaussianBlur(rgb * (1 - 0.10 * rim), (0, 0), 0.8)   # liseré d'épaisseur, douceur de la photo
    a = cv2.GaussianBlur(a, (0, 0), 0.6)[..., None]
    img[y:y + sh, x:x + sw] = roi * (1 - a) + rgb * a


def main(out, panels):
    photo = cv2.imread("images/poterie/tableau.webp")
    cx0, cy0, cx1, cy1 = [int(v * K) for v in (140, 375, 435, 670)]
    crop = cv2.resize(photo[cy0:cy1, cx0:cx1], None, fx=ZOOM, fy=ZOOM, interpolation=cv2.INTER_LANCZOS4)
    s = PX_MM * ZOOM
    done = []
    with tempfile.TemporaryDirectory() as tmp:
        for keys in panels:
            img = crop.astype(np.float32).copy()
            x = (X0 * K - cx0) * ZOOM
            yc = (YC * K - cy0) * ZOOM
            for key in keys.split(","):
                st, w_mm, h_mm = load(key, tmp)
                sw, sh = int(round(w_mm * s)), int(round(h_mm * s))
                paste(img, st, int(x), int(yc - sh / 2), sw, sh)
                x += (w_mm + GAP_MM) * s
            done.append(np.clip(img, 0, 255).astype(np.uint8))
    sep = np.full((done[0].shape[0], 36, 3), 255, np.uint8)
    row = done[0]
    for d in done[1:]:
        row = np.hstack([row, sep, d])
    cv2.imwrite(out, row, [cv2.IMWRITE_JPEG_QUALITY, 90])
    print(out, row.shape[1], "x", row.shape[0])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
