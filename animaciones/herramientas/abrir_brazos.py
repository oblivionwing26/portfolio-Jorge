"""Abre los brazos de un modelo de puntos girándolos (con la capa) desde los hombros.
Uso: python3 herramientas/abrir_brazos.py entrada.json salida.json [grados] [hombro_x hombro_y]"""
import base64, json, struct, sys, numpy as np
src, dst = sys.argv[1:3]
g = np.radians(float(sys.argv[3]) if len(sys.argv) > 3 else 42)
sx, sy = (float(v) for v in sys.argv[4:6]) if len(sys.argv) > 5 else (.12, .81)
d = json.load(open(src)); b = bytearray(base64.b64decode(d['datos'])); n = struct.unpack('<I', b[4:8])[0]
e = struct.unpack('<6f', b[8:32]); K = max(1., max(abs(v) for v in e)) if b[:4] == b'PTS3' else 1.
r = np.frombuffer(b, dtype=[('p', '<i2', 3), ('c', 'u1', 3), ('n', 'i1', 3)], count=n, offset=32)
P = r['p'] / 32767 * K; N = r['n'].astype(float)
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
s = np.where(P[:, 0] < 0, -1., 1.); M = P.copy(); M[:, 0] *= s
mano = np.median(M[(M[:, 0] > .28) & (M[:, 1] > .53) & (M[:, 1] < .63)], 0); eje = mano - [sx, sy, mano[2]]; largo = np.hypot(*eje[:2]); eje = eje[:2] / largo
u = (M[:, 0] - sx) * eje[0] + (M[:, 1] - sy) * eje[1]                 # a lo largo del brazo
v = (M[:, 0] - sx) * eje[1] - (M[:, 1] - sy) * eje[0]                 # a través (positivo: hacia abajo)
cz = np.array([np.median(M[(abs(u - k) < .02) & (abs(v) < .03), 2]) for k in (.08, .16, .24)])
z = M[:, 2] - np.interp(u, (.08, .16, .24), cz)
print('mano', mano.round(3), 'z del brazo', cz.round(3))
w = g * ss(-.03, .07, u) * (u < .37) * ((u > 0) * (np.hypot(v * 1.0, z * .9) < np.interp(u, (0, .1, .2, .3, .4), (.09, .066, .062, .06, .07))) | (u <= 0))
x, y = M[:, 0] - sx, M[:, 1] - sy; c, q = np.cos(w), np.sin(w)
P[:, 0] = s * (sx + c * x - q * y); P[:, 1] = sy + q * x + c * y
nx = s * N[:, 0]; N[:, 0], N[:, 1] = s * (c * nx - q * N[:, 1]), q * nx + c * N[:, 1]
K2 = max(1., float(np.abs(P).max()))
r['p'][:] = np.round(P / K2 * 32767); r['n'][:] = np.clip(np.round(N), -127, 127)
b[:4] = b'PTS3' if K2 > 1 else b'PTS2'; b[8:32] = struct.pack('<6f', *P.min(0), *P.max(0))
d['datos'] = base64.b64encode(bytes(b)).decode(); json.dump(d, open(dst, 'w'), separators=(',', ':'))
print(n, 'puntos', P.min(0).round(3), P.max(0).round(3))
