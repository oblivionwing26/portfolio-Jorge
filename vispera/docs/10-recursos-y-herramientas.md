# 10 · Recursos, herramientas e instalación

## Decisión de motor: Unreal Engine 5.8.4, para PC

*(Diciembre de 2026. Sustituye a la decisión anterior de usar three.js en el navegador, que se tomó cuando la dirección de arte era tierna y estilizada.)*

**Actualización:** la dirección de arte final es estilizada (formas a lo Zelda con temática de Bloodborne), no realista. Unreal sigue siendo una buena elección: la luz (Lumen y MegaLights), la niebla volumétrica y los materiales con cel-shading dan un resultado de gran calidad, y el editor con Unreal MCP agiliza mucho el trabajo. Con un estilo estilizado, three.js en el navegador vuelve a ser viable, pero con menos calidad de luz y niebla; seguimos con Unreal salvo que quieras priorizar jugar con un enlace.

Motivos originales para elegir Unreal:
- **Iluminación y escala:** Lumen (iluminación global en tiempo real) y Nanite (millones de polígonos de arquitectura detallada sin hacer versiones de menor detalle a mano). Desde la 5.8 hay un Lumen más ligero para 60 fps y MegaLights para muchas luces a la vez, justo lo que pide una ciudad con miles de farolas de gas.
- **Recursos gratuitos:** la biblioteca completa de **Quixel Megascans** (unos 23.000 escaneos de piedra, adoquines, ruinas, escombros y vegetación) vuelve a ser gratuita en Fab desde noviembre de 2026, y su licencia permite usarla en cualquier motor. Para la exploración, el **Game Animation Sample** de Epic es gratuito e incluye cientos de animaciones de movimiento con *motion matching*.
- **Trabajo con Claude:** desde la 5.8 se incluye **Unreal MCP**, un plugin oficial (todavía experimental) que deja que Claude Code controle el editor: crear actores, montar escenas, ejecutar Python, hacer capturas.
- **Licencia:** gratuita para desarrollar. Epic cobra regalías solo a partir de cierta facturación bruta del juego (el umbral actual está en los términos de su web).
- **Unreal Engine 6** está anunciado, con acceso anticipado previsto para finales de 2027. Trabajamos en la 5.8.4 y decidiremos más adelante si migrar.

**Lo que cambia respecto al navegador:** el juego se descarga e instala (en Steam o en itch.io), no se juega con un enlace. Se desarrolla en tu PC.

## Cómo nos repartimos el trabajo

Unreal no puede ejecutarse en esta sesión en la nube, así que el trabajo se reparte en dos sitios:

| Dónde | Qué hago |
|---|---|
| **En la nube** (sesiones como esta) | La biblia y el guion, el arte conceptual y las fichas, la generación 3D con fal, la limpieza, el rig y las animaciones en Blender (como módulo de Python), los diálogos en Ink, y los scripts de Python y C++ del proyecto, que se suben al repositorio |
| **En tu PC** (sesión de Claude Code abierta en la carpeta del proyecto, con Unreal MCP) | Montar los niveles en el editor, importar recursos, configurar materiales y luz, probar el juego y hacer capturas para revisarlas |

Hay dos formas de que yo trabaje en tu PC:
1. **Claude Code en tu ordenador:** abres una sesión en la carpeta del proyecto de Unreal y trabajo ahí directamente.
2. **Remote Control:** en la app de escritorio de Claude activas *Settings → Claude Code → Remote Control* y compartes la carpeta del proyecto. Así una sesión en la nube como esta puede pedir permiso para conectarse a ella.

## Qué instalar en tu PC

### Requisitos recomendados
Windows 11, procesador de 4 núcleos o más, **32 GB de RAM**, tarjeta gráfica con **8 GB de VRAM o más** (con soporte de DirectX 12) y un SSD con unos 150 GB libres. Con 16 GB de RAM funciona, pero va justo. Dime qué PC tienes y te digo si llega.

### Pasos (en orden)

**1. Epic Games Launcher y Unreal Engine 5.8.4.** Descarga el lanzador desde https://www.unrealengine.com/download, inicia sesión, entra en la pestaña **Unreal Engine → Biblioteca**, pulsa **+** e instala la **5.8** (tienes la 5.8.4).

**2. Visual Studio 2022** (versión 17.14), necesario para el código C++ del proyecto. Instala la Community, que es gratuita, y en el instalador marca las cargas de trabajo **«Desarrollo de juegos con C++»** y **«Desarrollo para el escritorio con C++»**. En PowerShell:

```bash
winget install Microsoft.VisualStudio.2022.Community
```

**3. Git y Git LFS**, para guardar el proyecto con historial. Los archivos `.uasset` de Unreal son binarios y necesitan LFS:

```bash
winget install Git.Git GitHub.GitLFS
```

**4. Claude Code en tu PC.** Instala la app de escritorio de Claude (https://claude.ai/download) o Claude Code desde la terminal, siguiendo https://code.claude.com/docs.

**5. Activar Unreal MCP en el editor.** Con el proyecto abierto:
1. **Edit → Plugins**, busca **Unreal MCP** y **Editor Toolset**, actívalos y reinicia el editor.
2. **Edit → Editor Preferences → Unreal MCP**, activa **Auto Start Server**.
3. Abre Claude Code en la carpeta del proyecto: el plugin publica un servidor local y la documentación de Epic explica cómo registrarlo en `.mcp.json`. Epic también publica un plugin para Claude Code con habilidades de Unreal; las guías indican que se instala con `/plugin install unreal-engine-skills-for-claude-code@claude-plugins-official` (compruébalo en su documentación, porque es experimental y cambia rápido).

**6. Blender** (opcional para ti; yo lo uso en la nube):

```bash
winget install BlenderFoundation.Blender
```

**7. Remote Control** (opcional): en la app de escritorio de Claude, *Settings → Claude Code → Remote Control*, y comparte la carpeta del proyecto.

## Recursos

### Entornos: la ciudad gótica
- **Megascans** (gratis): piedra, adoquines, ladrillo, escombros, ruinas, hierro forjado y vegetación muerta. Es la base de casi todas las superficies.
- **Kit modular victoriano y gótico:** fachadas, ventanas, arcos, cornisas, chimeneas y tejados como piezas que encajan. Dos opciones:
  - **Generado por código** en Blender (gratis): un script que crea las piezas con medidas exactas y las texturas de Megascans. Da coherencia y control total.
  - **Un kit de pago de Fab** (suelen costar entre 20 y 60 €): ahorra semanas de trabajo. Es buen candidato para el presupuesto de un mes, una vez fijado el estilo.
- **PCG de Unreal** (gratis): el sistema de generación procedimental llena calles de farolas, escombros, cajas y cables siguiendo reglas.
- **La capa del sueño y la capa real:** cada material tiene un parámetro que mezcla la versión dorada (el sueño) con la oxidada (la realidad). El envés, las sombras verdaderas y la Lucidez se hacen con ese parámetro y con capas de material.

### Personajes
Mismo flujo que en los artículos de Kensei, adaptado a Unreal:
1. **Ficha de 4 vistas** (frente, derecha, espalda e izquierda), pose A, **manos vacías**, fondo blanco. La lámpara y los objetos van en una ficha aparte.
2. **Generar el 3D desde 3–4 vistas** con Tripo a través de fal (≈ 0,40–0,60 $ por personaje). Se puede comparar con Rodin o Hunyuan3D v3 en el mismo saldo.
3. **Limpieza en Blender:** reducir a 30.000–60.000 triángulos por personaje principal (el estilo estilizado necesita menos detalle) y cocer el detalle en mapas de normales. El cel-shading se hace con un material de Unreal o un posprocesado, no en la textura.
4. **Rig:** el esqueleto se monta con la misma jerarquía que el maniquí de Unreal, para que el **IK Retargeter** traslade las animaciones del Game Animation Sample (andar, correr, saltar, trepar) sin trabajo manual.
5. **Animaciones propias en código:** levantar la lámpara, inspeccionar, servir té, el kanashibari.
6. **Exportar en FBX** e importarlo en Unreal.

**Regla general:** código para lo que se mide con regla; generador para lo que hay que esculpir; **Megascans** para cualquier superficie realista.

### Diálogos
**Ink** (de inkle) con el plugin **Inkpot**, que es de código abierto y lleva Ink a Unreal. Los diálogos se escriben como texto con decisiones y variables, en el editor gratuito **Inky**.

### Sonido
- Efectos y ambiente: generados con fal (ElevenLabs) o de **Freesound** (revisando la licencia de cada uno).
- **MetaSounds**, el sistema de audio de Unreal, permite la decadencia acústica: desafinar y distorsionar la música en tiempo real según la luz de la zona y la Lucidez.

## Presupuesto: 30 € al mes

| Qué | Coste |
|---|---|
| Unreal Engine, Megascans, Game Animation Sample, Blender, Visual Studio Community, Inkpot | **0 €** |
| **Créditos de fal** (arte conceptual, fichas, modelos 3D de personajes, sonido) | **20–25 $** este mes |
| Reserva | ~5 € |
| *Más adelante:* un kit modular gótico o victoriano de Fab, o un mes de Tripo Studio Pro cuando toque producir todos los personajes | 20–60 € (en otro mes) |

Higgsfield (vídeo) queda para el tráiler, al final del proyecto.

## Plan de producción

0. **La página del juego** ([`GAME.md`](../GAME.md)). ✅
1. **Arte conceptual:** primera tanda (estilo tierno) y segunda (estilo crudo, el elegido). ✅ Siguiente: fichas de 4 vistas de los personajes, empezando por Fórnix.
2. **Instalación en tu PC** (pasos de arriba) y **proyecto base** de Unreal 5.8.4 (plantilla en tercera persona) en Git con LFS.
3. **Rebanada vertical del Prólogo:** la calle del Distrito del Té, el Callejón del Herbolario y el salón de Svapna; movimiento con cámara sobre el hombro; la lámpara; la inspección del reloj y su envés; Ignatius y su kanashibari; la campana de las cinco.
4. **Diálogos con Ink** y la libreta de casos.
5. **Actos I y II.**
6. **Actos III a V** y los cuatro finales.
7. **Fase posterior (decidida aparte):** combate y otras mecánicas.

## Fuentes
- Unreal Engine 5.8: [anuncio](https://forums.unrealengine.com/t/unreal-engine-5-8-released/2729274), [notas de la versión](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-5-8-release-notes), [resumen de novedades](https://ludusengine.com/blog/unreal-engine-5-8-whats-new)
- Unreal MCP: [documentación de Epic](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor?lang=en-US), [guía con Claude Code](https://enginewire.dev/claude-unreal-engine), [primera sesión segura](https://gamineai.com/blog/unreal-engine-5-8-mcp-claude-code-first-safe-editor-session-2026)
- Megascans gratis: [Digital Production](https://digitalproduction.com/2026/11/13/quixel-megascans-free-again/), [GameFromScratch](https://gamefromscratch.com/entire-quixel-megascans-library-goes-free-again/)
- Requisitos: [especificaciones de Epic](https://dev.epicgames.com/documentation/unreal-engine/hardware-and-software-specifications-for-unreal-engine)
- Precios de generadores 3D: [Tripo](https://affmaven.com/tripo-pricing/), [Meshy](https://www.meshy.ai/pricing), [Rodin](https://costbench.com/software/ai-3d-generation/rodin-hyper3d/), [comparativa para juegos](https://zeroatoms.com/blog/ai-3d-model-generators-for-games)
