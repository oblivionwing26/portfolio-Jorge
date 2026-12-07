#!/usr/bin/env python3
"""Genera el terreno del mundo de Víspera a partir de la plantilla (MUNDO.md).

Salida en vispera/mundo/terreno/:
  altura_<N>.png      mapa de alturas de 16 bits para importar como Landscape en Unreal
  capas/<capa>.png    máscaras de 8 bits por capa de material (suman 255 en cada píxel)
  altura_m.npy        alturas en metros a la resolución de trabajo (para previsualizar)
  importar_unreal.txt valores exactos de escala y posición para el Landscape

Coordenadas: kilómetros, x hacia el este, y hacia el sur, origen en la esquina noroeste.
Uso: python3 generar_terreno.py [--n 4033] [--semilla 7]
"""
import argparse, json, math, os
import numpy as np
from scipy import ndimage
from numba import njit
from PIL import Image

TAM_KM = 8.0           # lado del mundo
H_MIN, H_MAX = -500.0, 2060.0   # rango que cabe en 16 bits con escala Z 500 en Unreal

# ---------------------------------------------------------------- lugares (km)
CIUDAD = (4.0, 3.9)          # centro de la meseta
R_MESETA = 0.75
COTA_MESETA = 650.0
FONDO_GARGANTA = 20.0
ANCHO_GARGANTA = 0.5
POZO = (6.3, 6.1); R_POZO = 0.3
PILAR = (1.3, 4.7); R_PILAR = 0.18; COTA_PILAR = 460.0
ARBOL = (1.0, 3.0)
CRESTA_A, CRESTA_B = (5.55, 5.0), (6.25, 5.85)   # Cresta de Varolio
LAGO = (4.3, 0.9)
POBLADO = (2.6, 7.0)
CIPRES = (3.1, 6.85)
CATEDRALES = [(6.5, 2.8), (7.0, 3.6), (6.1, 4.3)]
ERMITAS = [(3.2, 1.0), (5.2, 1.3), (2.6, 1.6)]


def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def fbm(n, octavas, semilla, base=4, persistencia=0.5):
    """Ruido fractal en [-1, 1] aprox., suma de rejillas aleatorias suavizadas."""
    rng = np.random.default_rng(semilla)
    out = np.zeros((n, n), np.float32)
    amp, total = 1.0, 0.0
    for o in range(octavas):
        g = base * 2 ** o + 1
        if g >= n:
            break
        r = rng.standard_normal((g, g)).astype(np.float32)
        out += amp * ndimage.zoom(r, n / g, order=3)[:n, :n]
        total += amp
        amp *= persistencia
    return out / total


def deformar(campo, wx, wy, escala_px):
    n = campo.shape[0]
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    return ndimage.map_coordinates(campo, [yy + wy * escala_px, xx + wx * escala_px], order=1, mode="reflect")


def dist(X, Y, p):
    return np.hypot(X - p[0], Y - p[1])


def dist_segmento(X, Y, a, b):
    ax, ay = a; bx, by = b
    dx, dy = bx - ax, by - ay
    t = np.clip(((X - ax) * dx + (Y - ay) * dy) / (dx * dx + dy * dy), 0, 1)
    return np.hypot(X - (ax + t * dx), Y - (ay + t * dy)), t


# ------------------------------------------------------------ erosión hídrica
@njit(cache=True)
def erosion(h, gotas, semilla, celda):
    n = h.shape[0]
    np.random.seed(semilla)
    inercia, capacidad, deposito, erosiona, evapora, gravedad = 0.05, 4.0, 0.3, 0.3, 0.02, 4.0
    radio = 3
    for _ in range(gotas):
        x = np.random.random() * (n - 2); y = np.random.random() * (n - 2)
        dx = 0.0; dy = 0.0; vel = 1.0; agua = 1.0; sed = 0.0
        for _paso in range(80):
            ix = int(x); iy = int(y)
            if ix < 1 or iy < 1 or ix >= n - 2 or iy >= n - 2:
                break
            fx = x - ix; fy = y - iy
            h00 = h[iy, ix]; h10 = h[iy, ix + 1]; h01 = h[iy + 1, ix]; h11 = h[iy + 1, ix + 1]
            gx = (h10 - h00) * (1 - fy) + (h11 - h01) * fy
            gy = (h01 - h00) * (1 - fx) + (h11 - h10) * fx
            hact = h00 * (1 - fx) * (1 - fy) + h10 * fx * (1 - fy) + h01 * (1 - fx) * fy + h11 * fx * fy
            dx = dx * inercia - gx * (1 - inercia)
            dy = dy * inercia - gy * (1 - inercia)
            l = math.sqrt(dx * dx + dy * dy)
            if l < 1e-9:
                break
            dx /= l; dy /= l
            nx = x + dx; ny = y + dy
            jx = int(nx); jy = int(ny)
            if jx < 1 or jy < 1 or jx >= n - 2 or jy >= n - 2:
                break
            gfx = nx - jx; gfy = ny - jy
            hnue = (h[jy, jx] * (1 - gfx) * (1 - gfy) + h[jy, jx + 1] * gfx * (1 - gfy)
                    + h[jy + 1, jx] * (1 - gfx) * gfy + h[jy + 1, jx + 1] * gfx * gfy)
            dh = hnue - hact
            cap = max(-dh / celda, 0.01) * vel * agua * capacidad
            if sed > cap or dh > 0:
                dep = min(dh, sed) if dh > 0 else (sed - cap) * deposito
                sed -= dep
                h[iy, ix] += dep * (1 - fx) * (1 - fy); h[iy, ix + 1] += dep * fx * (1 - fy)
                h[iy + 1, ix] += dep * (1 - fx) * fy; h[iy + 1, ix + 1] += dep * fx * fy
            else:
                ero = min((cap - sed) * erosiona, -dh)
                tot = 0.0
                for oy in range(-radio, radio + 1):
                    for ox in range(-radio, radio + 1):
                        d = math.sqrt(ox * ox + oy * oy)
                        if d <= radio:
                            tot += radio - d
                for oy in range(-radio, radio + 1):
                    for ox in range(-radio, radio + 1):
                        d = math.sqrt(ox * ox + oy * oy)
                        px = ix + ox; py = iy + oy
                        if d <= radio and 0 <= px < n and 0 <= py < n:
                            h[py, px] -= ero * (radio - d) / tot
                sed += ero
            vel = math.sqrt(max(vel * vel + dh * -gravedad / celda * 10.0, 0.0))
            agua *= (1 - evapora)
            x = nx; y = ny
    return h


def termica(h, celda, angulo_grados, iteraciones):
    """Derrumbe de laderas más empinadas que el ángulo de reposo (taludes al pie de los acantilados)."""
    lim = math.tan(math.radians(angulo_grados)) * celda
    for _ in range(iteraciones):
        for sy, sx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            vec = np.roll(h, (sy, sx), axis=(0, 1))
            d = h - vec
            mover = np.where(d > lim, (d - lim) * 0.25, 0)
            h = h - mover + np.roll(mover, (-sy, -sx), axis=(0, 1))
    return h


# ----------------------------------------------------------------- terreno
def construir(n, semilla):
    k = TAM_KM / (n - 1)
    X, Y = np.meshgrid(np.arange(n) * k, np.arange(n) * k)
    X = X.astype(np.float32); Y = Y.astype(np.float32)
    N1 = fbm(n, 7, semilla + 1); N2 = fbm(n, 7, semilla + 2); N3 = fbm(n, 5, semilla + 3, base=2)
    W1 = fbm(n, 4, semilla + 4, base=2); W2 = fbm(n, 4, semilla + 5, base=2)
    W3 = fbm(n, 5, semilla + 9, base=8); W4 = fbm(n, 5, semilla + 10, base=8)
    Xw = X + 0.6 * W1 + 0.18 * W3; Yw = Y + 0.6 * W2 + 0.18 * W4   # coordenadas deformadas: bordes orgánicos

    def mancha(c, rx, ry, dentro=0.7, fuera=1.0):
        de = np.hypot((Xw - c[0]) / rx, (Yw - c[1]) / ry)
        return smoothstep(fuera, dentro, de)

    # Fondo: llanura rota a 150 m que se levanta en un anillo de tierras altas alrededor de la garganta
    r0 = dist(X, Y, CIUDAD)
    h = 150 + 45 * N1 + 25 * N2 + 90 * smoothstep(2.6, 1.5, r0 + 0.3 * W3)

    # Valle de las Adormideras (oeste): suave, ondulado
    w_valle = mancha((1.35, 4.4), 1.35, 2.0)
    h = h * (1 - w_valle) + (155 + 30 * N1 + 15 * N3) * w_valle

    # Mar de Polvo (este): dunas transversales al viento del oeste, cortadas e irregulares
    w_polvo = mancha((6.6, 3.4), 1.6, 1.7)
    fase = (Xw * 6.0 + 2.5 * N3 + 1.2 * W3) * math.pi
    amp = 0.55 + 0.45 * np.clip(N1 * 2, -1, 1)
    dunas = amp * (75 * (1 - np.abs(np.sin(fase))) ** 1.6 + 30 * (1 - np.abs(np.sin(fase * 2.3 + Yw * 4))))
    h = h * (1 - w_polvo) + (185 + dunas + 35 * N2) * w_polvo

    # Ciénaga de Herrumbre (sureste): casi plana, charcas
    w_cien = mancha((6.1, 6.4), 2.0, 1.5)
    h = h * (1 - w_cien) + (58 + 12 * N2 + 6 * N1) * w_cien

    # Costa Blanca y mar de brea (sur)
    linea = fbm(n, 5, semilla + 6, base=3)[n // 2:n // 2 + 1, :].repeat(n, 0)
    costa = 7.15 + 0.35 * linea + 0.15 * (X - 4) / 4
    w_costa = mancha((2.2, 7.5), 3.2, 1.5, 0.55, 0.85) * (1 - w_cien)
    sal = 4 + 14 * smoothstep(0, -1.0, Y - costa) + 2 * N3
    h = h * (1 - w_costa) + sal * w_costa
    mar = smoothstep(-0.02, 0.08, Y - costa) * smoothstep(5.6, 4.8, Xw)
    h = h * (1 - mar) + (-15 - 10 * smoothstep(0, 0.6, Y - costa)) * mar

    # Campo Sacroníveo (norte): meseta alta con escarpe de borde irregular
    w_nieve = smoothstep(2.2, 2.0, Yw + 0.15 * np.sin(Xw * 2.3))
    meseta_n = 960 + 90 * N1 + 50 * N3 + 120 * smoothstep(1.2, 0.2, Y)
    lago = smoothstep(0.55, 0.3, np.hypot((X - LAGO[0]) / 1.6, (Y - LAGO[1]) / 0.9))
    meseta_n = meseta_n * (1 - lago) + 935 * lago
    h = np.maximum(h, h * (1 - w_nieve) + meseta_n * w_nieve)

    # Cordilleras del borde (norte, oeste, este), que se abren hacia el sur
    d_borde = np.minimum(np.minimum(Xw, TAM_KM - Xw), Yw + 0.3)
    crestas = 1 - np.abs(fbm(n, 6, semilla + 7, base=6))
    w_mont = smoothstep(1.0, 0.2, d_borde) * smoothstep(7.4, 6.0, Yw)
    h = np.maximum(h, h * (1 - w_mont) + (900 + 1000 * crestas ** 2 + 150 * N1) * w_mont)
    w_costa = w_costa * (1 - w_mont)

    # Garganta y meseta de la ciudad
    th = np.arctan2(Y - CIUDAD[1], X - CIUDAD[0])
    r = dist(X, Y, CIUDAD)
    ang_ruido = fbm(n, 3, semilla + 8, base=2)
    R = R_MESETA + 0.06 * np.sin(3 * th + 1) + 0.04 * np.sin(7 * th) + 0.05 * ang_ruido
    Rg = R + ANCHO_GARGANTA + 0.15 * np.sin(2 * th + 2) + 0.1 * N3
    dg = r - Rg
    pared = FONDO_GARGANTA + 1400 * smoothstep(0, 0.35, dg) + 4000 * np.clip(dg - 0.35, 0, None) + 6 * N2
    h = np.minimum(h, pared)
    tope = COTA_MESETA + 28 * smoothstep(R, 0, r) + 8 * N2
    acantilado = tope - 900 * smoothstep(0, 0.09, r - R)
    h = np.maximum(h, acantilado)

    # Cresta de Varolio: el puente aterriza a 560 m y la cresta baja a la ciénaga
    dseg, t = dist_segmento(X, Y, CRESTA_A, CRESTA_B)
    cresta = (560 - 490 * t ** 1.2) - 2200 * dseg ** 1.6 + 10 * N2
    h = np.maximum(h, cresta)

    # Pilar de la Fortaleza del Anillo
    rp = dist(X, Y, PILAR) + 0.03 * N2
    h = np.maximum(h, COTA_PILAR + 6 * N1 - 900 * smoothstep(R_PILAR, R_PILAR + 0.1, rp))
    # Loma del Árbol Seco
    h += 45 * smoothstep(0.45, 0.0, dist(X, Y, ARBOL))

    # Aplanados: poblado Velante
    wp = smoothstep(0.18, 0.08, dist(X, Y, POBLADO))
    h = h * (1 - wp) + 6 * wp

    sitios = dict(R=R, r=r, w_valle=w_valle, w_polvo=w_polvo, w_cien=w_cien, w_costa=w_costa,
                  w_nieve=w_nieve, w_mont=w_mont, mar=mar, X=X, Y=Y)
    return h.astype(np.float32), sitios


def pozo(h, X, Y):
    rp = dist(X, Y, POZO)
    perfil = -420.0 + 480.0 * smoothstep(R_POZO * 0.55, R_POZO, rp) ** 0.5
    return np.minimum(h, np.where(rp < R_POZO, perfil, h))


def capas(h, s, celda):
    gy, gx = np.gradient(h, celda)
    pend = np.degrees(np.arctan(np.hypot(gx, gy)))
    roca = smoothstep(28, 42, pend)
    ciudad = (s["r"] < s["R"] + 0.01).astype(np.float32)
    w = {
        "nieve": np.maximum(s["w_nieve"], smoothstep(1050, 1250, h)) * (1 - roca * 0.8),
        "adormideras": s["w_valle"] * (1 - roca) * smoothstep(320, 250, h),
        "polvo": s["w_polvo"] * (1 - roca * 0.6),
        "oxido": s["w_cien"] * (1 - s["w_costa"]) * (1 - roca * 0.5),
        "sal": s["w_costa"] * smoothstep(30, 18, h) * (1 - s["mar"]),
        "brea": s["mar"],
        "roca": roca,
        "ciudad": ciudad,
    }
    w["paramo"] = np.full_like(h, 0.15)   # tierra muerta y hierba seca: lo que no es de ninguna región
    tot = sum(w.values()) + 1e-6
    return {k: np.clip(v / tot * 255 + 0.5, 0, 255).astype(np.uint8) for k, v in w.items()}, pend


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=4033, help="lado del mapa de alturas (4033 u 8129)")
    ap.add_argument("--trabajo", type=int, default=2049, help="resolución de la simulación de erosión")
    ap.add_argument("--gotas", type=int, default=600000)
    ap.add_argument("--semilla", type=int, default=7)
    ap.add_argument("--salida", default=os.path.join(os.path.dirname(__file__), "..", "..", "mundo", "terreno"))
    a = ap.parse_args()
    os.makedirs(os.path.join(a.salida, "capas"), exist_ok=True)

    nt = a.trabajo; celda = TAM_KM * 1000 / (nt - 1)
    print("Construyendo forma base", nt)
    h, s = construir(nt, a.semilla)
    print("Erosión hídrica", a.gotas, "gotas")
    fijo = (s["r"] < s["R"] - 0.02) | (s["mar"] > 0.5)
    h0 = h.copy()
    h = erosion(h.astype(np.float64), a.gotas, a.semilla, celda).astype(np.float32)
    h = termica(h, celda, 38, 40)
    h = np.where(fijo, h0, h)                      # la ciudad y el mar no se erosionan
    h = pozo(h, s["X"], s["Y"])

    print("Ampliando a", a.n)
    z = a.n / nt
    H = ndimage.zoom(h, z, order=3)[:a.n, :a.n]
    detalle = fbm(a.n, 9, a.semilla + 20, base=64, persistencia=0.55)
    gy, gx = np.gradient(H, TAM_KM * 1000 / (a.n - 1))
    pendiente = smoothstep(0.3, 1.2, np.hypot(gx, gy))
    H = H + detalle * (1.5 + 10 * pendiente)
    np.save(os.path.join(a.salida, "altura_m.npy"), ndimage.zoom(H, 2049 / a.n, order=1).astype(np.float32))

    v = np.clip((H - H_MIN) / (H_MAX - H_MIN), 0, 1) * 65535
    Image.fromarray(v.astype(np.uint16)).save(os.path.join(a.salida, f"altura_{a.n}.png"))

    print("Capas")
    s_big = {k: (ndimage.zoom(v_, z, order=1)[:a.n, :a.n] if isinstance(v_, np.ndarray) else v_) for k, v_ in s.items()}
    cap, pend = capas(H, s_big, TAM_KM * 1000 / (a.n - 1))
    for k, m in cap.items():
        Image.fromarray(m).save(os.path.join(a.salida, "capas", f"{k}.png"), optimize=True)

    escala_xy = TAM_KM * 100000 / (a.n - 1)          # cm por quad
    escala_z = (H_MAX - H_MIN) / 512 * 100           # % de Unreal (100 = 512 m de rango)
    z_loc = (H_MIN + (H_MAX - H_MIN) / 2) * 100      # cm, deja la cota 0 (mar de brea) en Z = 0
    info = {
        "fichero": f"altura_{a.n}.png", "lado_px": a.n, "lado_km": TAM_KM,
        "escala": {"X": round(escala_xy, 4), "Y": round(escala_xy, 4), "Z": round(escala_z, 4)},
        "posicion_cm": {"X": -TAM_KM * 50000, "Y": -TAM_KM * 50000, "Z": round(z_loc, 1)},
        "altura_min_m": float(H.min()), "altura_max_m": float(H.max()),
        "lugares_km": {"ciudad": CIUDAD, "pozo_nueve": POZO, "pilar_fortaleza": PILAR, "arbol_seco": ARBOL,
                        "puente_varolio": {"desde_meseta": [CIUDAD[0] + R_MESETA * 0.78, CIUDAD[1] + R_MESETA * 0.62],
                                           "hasta_cresta": CRESTA_A},
                        "lago_helado": LAGO, "poblado_velante": POBLADO, "cipres_blanco": CIPRES,
                        "catedrales": CATEDRALES, "ermitas": ERMITAS},
    }
    with open(os.path.join(a.salida, "terreno.json"), "w") as f:
        json.dump(info, f, indent=2, ensure_ascii=False)
    print(json.dumps(info["escala"]), info["posicion_cm"], "min", H.min(), "max", H.max())


if __name__ == "__main__":
    main()
