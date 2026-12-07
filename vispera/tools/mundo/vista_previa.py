#!/usr/bin/env python3
"""Vista previa del terreno: relieve sombreado con colores por región. Uso: vista_previa.py <carpeta_terreno> <salida.jpg>"""
import sys, os
import numpy as np
from PIL import Image
from scipy import ndimage
d, out = sys.argv[1], sys.argv[2]
h = np.load(os.path.join(d, "altura_m.npy"))
n = h.shape[0]; celda = 8000 / (n - 1)
gy, gx = np.gradient(h, celda)
az, alt = np.radians(315), np.radians(35)
sl = np.arctan(np.hypot(gx, gy)); asp = np.arctan2(-gx, gy)
sh = np.clip(np.sin(alt) * np.cos(sl) + np.cos(alt) * np.sin(sl) * np.cos(az - asp), 0, 1)
cols = {"nieve": (225, 228, 232), "adormideras": (130, 22, 20), "polvo": (176, 158, 124), "oxido": (128, 66, 34),
        "sal": (236, 234, 226), "brea": (14, 12, 12), "roca": (88, 84, 80), "ciudad": (205, 160, 70), "paramo": (92, 86, 74)}
rgb = np.zeros((n, n, 3), np.float32)
for k, c in cols.items():
    m = np.asarray(Image.open(os.path.join(d, "capas", k + ".png")).resize((n, n)), np.float32) / 255
    rgb += m[..., None] * np.array(c, np.float32)
rgb = rgb * (0.35 + 0.75 * sh[..., None])
img = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8))
img.thumbnail((2048, 2048)); img.save(out, quality=88); print(out, h.min(), h.max())
