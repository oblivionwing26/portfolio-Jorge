#!/usr/bin/env python3
"""Render 3D rápido del terreno con Blender (bpy) para comprobar la escala y la composición.
Uso: python3 render_3d.py <carpeta_terreno> <salida.png> [camara_x_km camara_y_km camara_z_m]
Por defecto, la cámara imita la vista aérea de referencia (desde el sureste, mirando a la ciudad)."""
import sys, os, math
import numpy as np
from PIL import Image
import bpy

d, out = sys.argv[1], sys.argv[2]
cam_km = tuple(map(float, sys.argv[3:6])) if len(sys.argv) >= 6 else (7.0, 6.9, 820.0)
RES = 900                                   # vértices por lado del mallado de previsualización
h = np.load(os.path.join(d, "altura_m.npy"))
idx = np.linspace(0, h.shape[0] - 1, RES).astype(int)
h = h[np.ix_(idx, idx)]

cols = {"nieve": (0.62, 0.63, 0.66), "adormideras": (0.30, 0.02, 0.02), "polvo": (0.42, 0.36, 0.26),
        "oxido": (0.25, 0.10, 0.05), "sal": (0.75, 0.74, 0.70), "brea": (0.01, 0.01, 0.01),
        "roca": (0.13, 0.12, 0.11), "ciudad": (0.35, 0.25, 0.10), "paramo": (0.16, 0.14, 0.12)}
rgb = np.zeros((RES, RES, 3), np.float32)
for k, c in cols.items():
    m = np.asarray(Image.open(os.path.join(d, "capas", k + ".png")).resize((RES, RES), Image.BILINEAR), np.float32) / 255
    rgb += m[..., None] * np.array(c, np.float32)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
paso = 8000 / (RES - 1)
xs = (np.arange(RES) * paso - 4000).astype(np.float32)
X, Y = np.meshgrid(xs, -xs)                 # y de Blender hacia el norte
verts = np.stack([X.ravel(), Y.ravel(), h.ravel()], 1)
i = np.arange(RES - 1)
a = (i[:, None] * RES + i[None, :]).ravel()
caras = np.stack([a, a + 1, a + RES + 1, a + RES], 1)
me = bpy.data.meshes.new("terreno")
me.vertices.add(len(verts)); me.vertices.foreach_set("co", verts.ravel())
me.loops.add(caras.size); me.loops.foreach_set("vertex_index", caras.ravel().astype(np.int32))
me.polygons.add(len(caras)); me.polygons.foreach_set("loop_start", np.arange(0, caras.size, 4, dtype=np.int32))
me.update(); me.validate()
attr = me.color_attributes.new("col", "FLOAT_COLOR", "POINT")
c4 = np.concatenate([rgb.reshape(-1, 3), np.ones((RES * RES, 1), np.float32)], 1)
attr.data.foreach_set("color", c4.ravel())
for p in me.polygons: p.use_smooth = True
ob = bpy.data.objects.new("terreno", me); sc.collection.objects.link(ob)
mat = bpy.data.materials.new("terreno"); mat.use_nodes = True
nt = mat.node_tree; bsdf = nt.nodes["Principled BSDF"]
ca = nt.nodes.new("ShaderNodeVertexColor"); ca.layer_name = "col"
nt.links.new(ca.outputs["Color"], bsdf.inputs["Base Color"]); bsdf.inputs["Roughness"].default_value = 0.95
me.materials.append(mat)

def emisivo(nombre, color, fuerza, alpha=1.0):
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Emission Color"].default_value = (*color, 1); b.inputs["Emission Strength"].default_value = fuerza
    b.inputs["Alpha"].default_value = alpha
    return m

# Marcadores de escala: la ciudad (bloques y torre), el velo, el puente y el árbol
cx, cy = (4.0 - 4) * 1000, (4 - 3.9) * 1000
oro = emisivo("ciudad", (1.0, 0.62, 0.25), 1.2)
rng = np.random.default_rng(3)
for _ in range(260):
    r = 650 * math.sqrt(rng.random()); t = rng.random() * 2 * math.pi
    alto = 20 + 90 * rng.random() ** 3
    bpy.ops.mesh.primitive_cube_add(size=1, location=(cx + r * math.cos(t), cy + r * math.sin(t), 670 + alto / 2))
    o = bpy.context.object; o.scale = (25 + 30 * rng.random(), 25 + 30 * rng.random(), alto); o.data.materials.append(oro)
bpy.ops.mesh.primitive_cylinder_add(radius=28, depth=350, location=(cx, cy, 670 + 175)); bpy.context.object.data.materials.append(oro)
bpy.ops.mesh.primitive_uv_sphere_add(radius=900, location=(cx, cy, 600), segments=64, ring_count=32)
velo = bpy.context.object; velo.data.materials.append(emisivo("velo", (1.0, 0.75, 0.35), 0.06, 0.05))
# Puente de Varolio: de la meseta (borde este) a la Cresta (5.55, 5.0)
p0 = np.array([(4.58 - 4) * 1000, (4 - 4.37) * 1000, 655.0]); p1 = np.array([(5.55 - 4) * 1000, (4 - 5.0) * 1000, 560.0])
v = p1 - p0; L = np.linalg.norm(v)
bpy.ops.mesh.primitive_cube_add(size=1, location=tuple((p0 + p1) / 2))
pu = bpy.context.object; pu.scale = (L, 18, 30)
pu.rotation_euler = (0, -math.atan2(v[2], math.hypot(v[0], v[1])), math.atan2(v[1], v[0]))
piedra = emisivo("puente", (0.05, 0.045, 0.04), 0.0); pu.data.materials.append(piedra)
bpy.ops.mesh.primitive_cone_add(radius1=40, radius2=5, depth=200, location=((1.0 - 4) * 1000, (4 - 3.0) * 1000, 300))
bpy.context.object.data.materials.append(piedra)

# Luz, cielo y niebla
sol = bpy.data.lights.new("sol", "SUN"); sol.energy = 4.0; sol.color = (1.0, 0.85, 0.7); sol.angle = math.radians(3)
so = bpy.data.objects.new("sol", sol); so.rotation_euler = (math.radians(62), 0, math.radians(205)); sc.collection.objects.link(so)
w = bpy.data.worlds.new("cielo"); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes["Background"]; bg.inputs["Color"].default_value = (0.20, 0.17, 0.15, 1); bg.inputs["Strength"].default_value = 0.6
# Niebla en una caja que cubre el mundo (un volumen en el cielo infinito apagaría el sol)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 1000)); caja = bpy.context.object; caja.scale = (24000, 24000, 2600)
mn = bpy.data.materials.new("niebla"); mn.use_nodes = True; nn = mn.node_tree
nn.nodes.remove(nn.nodes["Principled BSDF"])
vol = nn.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Density"].default_value = 0.00009
vol.inputs["Color"].default_value = (0.78, 0.70, 0.62, 1)
nn.links.new(vol.outputs[0], nn.nodes["Material Output"].inputs["Volume"]); caja.data.materials.append(mn)

cam = bpy.data.cameras.new("cam"); cam.lens = 24; cam.clip_end = 30000
co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co
co.location = ((cam_km[0] - 4) * 1000, (4 - cam_km[1]) * 1000, cam_km[2])
obj = np.array([cx, cy, 420.0]); dv = obj - np.array(co.location)
co.rotation_euler = (math.atan2(math.hypot(dv[0], dv[1]), -dv[2]), 0, math.atan2(dv[1], dv[0]) - math.pi / 2)

sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 24; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1600, 900
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
print("ok", out)
