# Terreno del mundo

Generado con `tools/mundo/generar_terreno.py` a partir de las medidas de [MUNDO.md](../../MUNDO.md). Se puede regenerar con otra semilla o a más resolución:

```bash
python3 vispera/tools/mundo/generar_terreno.py --n 8129 --semilla 7
```

| Fichero | Qué es |
|---|---|
| `altura_4033.png` | Mapa de alturas de 16 bits, 4033 × 4033, para el Landscape de Unreal. 8 × 8 km, 2 m por píxel. |
| `capas/*.png` | Máscaras de 8 bits por material. En cada píxel suman 255. |
| `terreno.json` | Escala, posición y coordenadas de cada lugar (ciudad, puente, pozo, catedrales…). |
| `vista_previa.jpg` | Planta con relieve sombreado y colores por región. |
| `render_comprobacion.jpg` | Maqueta en Blender desde el ángulo de la vista aérea de referencia, con bloques provisionales para la ciudad, el velo y el puente. Solo sirve para comprobar escala y encuadre. |

## Alturas reales

Cota 0 = mar de brea. Fondo del Pozo Nueve: −430 m. Garganta: 20 m. Meseta de la ciudad: 650 m. Cresta de Varolio: 560 m. Campo Sacroníveo: 950–1100 m. Cumbres del borde: hasta 1990 m.

## Capas

| Capa | Dónde |
|---|---|
| `nieve` | Campo Sacroníveo y cumbres |
| `adormideras` | Valle de las Adormideras (oeste) |
| `polvo` | Mar de Polvo (este) |
| `oxido` | Ciénaga de Herrumbre (sureste) |
| `sal` | Salinas de la Costa Blanca |
| `brea` | Mar de brea |
| `roca` | Toda pendiente de más de unos 35° (acantilados, garganta, paredes del pozo) |
| `ciudad` | Lo alto de la meseta |
| `paramo` | Tierra muerta y hierba seca: lo que no es de ninguna región |

## Importarlo en Unreal Engine 5.8.4

1. Crea el nivel con la plantilla **Open World** (ya trae World Partition), o usa uno vacío y activa World Partition.
2. Borra el terreno de ejemplo. Entra en el modo **Landscape** (Shift+2) → **Manage** → **New** → **Import from File** y elige `altura_4033.png`.
3. Pon estos valores (están también en `terreno.json`):
   - **Location:** X −400000, Y −400000, Z 78000
   - **Scale:** X 198,4127, Y 198,4127, Z 500
   - **Section Size** 63×63 y **Sections Per Component** 2×2. Unreal debería proponer por sí mismo la resolución de 4033.
4. En **Layers**, crea las nueve capas con los nombres de la tabla e importa a cada una su PNG de `capas/`. Necesitan un material de Landscape con esas capas. Lo haré yo cuando tenga acceso al editor.
5. Pulsa **Import**. El mar de brea queda a Z = 0 y la ciudad a 650 m.

Con Unreal MCP activo y una carpeta compartida, estos pasos los hago yo con un script de Python del editor.
