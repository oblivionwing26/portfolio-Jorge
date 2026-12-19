#!/usr/bin/env python3
"""glb2pts.py in.glb out.json N [concept.png]   (env: EFACES, EANG for edge extraction)
Samples N points on the surface (area-weighted), colours from the base-colour texture.
Output: magic 'PTS1', uint32 N, float32 bbox(min3,max3), then N*(int16 x3, uint8 rgb, int8 normal x3).
Positions are centred on the feet (x,z centre, y min = 0) and scaled so height = 1."""
import sys, struct, numpy as np, trimesh

src, dst, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
proj = sys.argv[4] if len(sys.argv) > 4 else None
sc = trimesh.load(src, force='scene')
pts_all, col_all, nrm_all, area_all = [], [], [], []
meshes = []
for name, g in sc.geometry.items():
    T = sc.graph.get(name)[0] if name in sc.graph.nodes else np.eye(4)
    m = g.copy()
    # apply node transform
    for node in sc.graph.nodes_geometry:
        tr, gname = sc.graph[node]
        if gname == name:
            m.apply_transform(tr); break
    meshes.append(m)
areas = np.array([m.area for m in meshes]); share = areas / areas.sum()
P, C, Nn = [], [], []
for m, sh in zip(meshes, share):
    k = max(1, int(round(n * sh)))
    pts, fi = trimesh.sample.sample_surface(m, k)
    # barycentric -> uv
    tri = m.triangles[fi]
    bary = trimesh.triangles.points_to_barycentric(tri, pts)
    vis = m.visual
    cols = None
    try:
        uv = vis.uv
        mat = vis.material
        img = getattr(mat, 'baseColorTexture', None) or getattr(mat, 'image', None)
        if uv is not None and img is not None:
            fuv = uv[m.faces[fi]]
            puv = (fuv * bary[:, :, None]).sum(1)
            im = np.asarray(img.convert('RGB'))
            h, w = im.shape[:2]
            u = np.clip((puv[:, 0] % 1) * (w - 1), 0, w - 1).astype(int)
            v = np.clip((1 - puv[:, 1] % 1) * (h - 1), 0, h - 1).astype(int)
            cols = im[v, u]
            fac = getattr(mat, 'baseColorFactor', None)
            if fac is not None:
                cols = (cols * (np.array(fac[:3]) / 255.0 if np.max(fac) > 1 else np.array(fac[:3]))).astype(np.uint8)
    except Exception as e:
        print('uv fail', e)
    if cols is None:
        try:
            vc = vis.to_color().vertex_colors[:, :3]
            cols = (vc[m.faces[fi]] * bary[:, :, None]).sum(1).astype(np.uint8)
        except Exception:
            cols = np.full((k, 3), 160, np.uint8)
    P.append(pts); C.append(cols); Nn.append(m.face_normals[fi])
P = np.concatenate(P); C = np.concatenate(C); Nn = np.concatenate(Nn)
import os
FACES = int(os.environ.get('EFACES', 40000)); ANG = float(os.environ.get('EANG', 65))
EV = np.zeros((0, 2, 3))
if FACES > 0:
    allm = trimesh.util.concatenate(meshes)
    mm = trimesh.Trimesh(allm.vertices, allm.faces, process=True)
    d = mm.simplify_quadric_decimation(face_count=min(FACES, len(mm.faces)))
    E = d.face_adjacency_edges[d.face_adjacency_angles > np.radians(ANG)]
    EV = d.vertices[E].copy(); EV[:, :, 0] *= -1
    print('edges', len(EV))
# trellis returns a mirror image of the concept, facing +z: undo the mirror
P[:, 0] *= -1; Nn[:, 0] *= -1
mn, mx = P.min(0), P.max(0)
# front of trellis models is +z. Optional: paint front-facing points with the concept image (keeps lit windows etc.)
if proj:
    from PIL import Image
    im = np.asarray(Image.open(proj).convert('RGB')).astype(float)
    bg = np.median(np.concatenate([im[:8].reshape(-1, 3), im[-8:].reshape(-1, 3), im[:, :8].reshape(-1, 3), im[:, -8:].reshape(-1, 3)]), 0)
    mask = np.abs(im - bg).sum(2) > 30
    ys, xs = np.where(mask); bx0, bx1, by0, by1 = xs.min(), xs.max(), ys.min(), ys.max()
    def px(flip):
        u = (P[:, 0] - mn[0]) / (mx[0] - mn[0]); u = 1 - u if flip else u
        v = 1 - (P[:, 1] - mn[1]) / (mx[1] - mn[1])
        return np.clip((bx0 + u * (bx1 - bx0)).astype(int), 0, im.shape[1] - 1), np.clip((by0 + v * (by1 - by0)).astype(int), 0, im.shape[0] - 1)
    # front faces +z: seen from +z the image's right is +x
    from scipy.ndimage import binary_erosion
    mask = binary_erosion(mask, iterations=6)
    X, Y = px(False); w = np.clip((Nn[:, 2] - .15) / .5, 0, 1) * mask[Y, X]; w = w[:, None]
    C = (C * (1 - w) + im[Y, X] * w).astype(np.uint8)
# ROLL=grados: tumba el modelo girándolo sobre su eje largo (z), p. ej. para un cuerpo varado de costado
import os
ROLL = float(os.environ.get('ROLL', '0'))
if ROLL:
    ca, sa = np.cos(np.radians(ROLL)), np.sin(np.radians(ROLL))
    Rz = np.array([[ca, -sa, 0], [sa, ca, 0], [0, 0, 1]])
    P = P @ Rz.T; Nn = Nn @ Rz.T
    if FACES > 0: EV = EV @ Rz.T
    mn, mx = P.min(0), P.max(0)
# normalise brightness: 95th percentile of luma -> 205
luma = C.astype(float) @ [.3, .59, .11]
g = min(1.6, max(1, 175 / max(1, np.percentile(luma, 95)))); print('gain %.2f' % g)
C = np.clip(C * g, 0, 255).astype(np.uint8)
print('bbox', mn, mx, 'points', len(P))
H = mx[1] - mn[1]
c = np.array([(mn[0] + mx[0]) / 2, mn[1], (mn[2] + mx[2]) / 2])
Q = (P - c) / H  # height 1, feet at 0
K = max(1.0, float(np.abs(Q).max()))  # models longer than tall (PTS3): quantize over the full extent
q = np.clip(np.round(Q * 32767 / K), -32767, 32767).astype(np.int16)
eq = np.clip(np.round((EV - c) / H * 32767 / K), -32767, 32767).astype('<i2')
nq = np.clip(np.round(Nn * 127), -127, 127).astype(np.int8)
rec = np.zeros(len(P), dtype=[('p', '<i2', 3), ('c', 'u1', 3), ('n', 'i1', 3)])
rec['p'] = q; rec['c'] = C; rec['n'] = nq
with open(dst, 'wb') as f:
    f.write(b'PTS3' if K > 1 else b'PTS2'); f.write(struct.pack('<I', len(P)))
    f.write(struct.pack('<6f', *(Q.min(0)), *(Q.max(0))))
    f.write(rec.tobytes())
    f.write(struct.pack('<I', len(eq))); f.write(eq.tobytes())
import base64, json
if dst.endswith('.json'):
    b = open(dst, 'rb').read(); json.dump({'formato': 'PTS2 en base64', 'datos': base64.b64encode(b).decode()}, open(dst, 'w'))
print('wrote', dst, len(P), 'bytes', 12 * len(P) + 32, 'extent', Q.min(0), Q.max(0))
