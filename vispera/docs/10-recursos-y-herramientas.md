# 10 · Recursos, herramientas e instalación

## Decisión de motor: three.js, no Unity, Unreal ni Godot

El juego es **para navegador**, tiene que cargar rápido y debe funcionar en el móvil. Con esas condiciones:

| Opción | Veredicto | Por qué |
|---|---|---|
| **three.js + Vite + TypeScript** | ✅ **Recomendado** | Es la web nativa: carga en segundos, pesa poco y funciona en el móvil. Ya lo conoces del portfolio. Es lo que usan los juegos de navegador de los enlaces que mandaste |
| Godot 4 (exportación web) | Alternativa válida | Tiene un editor visual cómodo y su exportación web funciona, pero solo con GDScript (C# no se exporta a web, al menos hasta donde llega mi información). Carga más lenta que three.js y requiere cabeceras especiales en el servidor para los hilos |
| Unity (WebGL) | ❌ No compensa | Las compilaciones web pesan decenas de MB, cargan lentas y van mal en el móvil |
| Unreal | ❌ No | Dejó de exportar a HTML5 hace años |
| **Blender** | ✅ **Imprescindible** | No es un motor: es para modelar, texturizar y animar. Exporta en GLB, que three.js lee directamente |

El portfolio carga three.js desde un CDN en un solo `index.html`. Para el juego conviene un proyecto con **npm + Vite + TypeScript**, para poder dividir el código en módulos, tener recarga instantánea y optimizar los recursos al compilar.

## Librerías (pila propuesta)

| Para qué | Librería | Notas |
|---|---|---|
| Motor 3D | `three` | Con `WebGLRenderer`; se puede pasar a `WebGPURenderer` más adelante |
| Posprocesado (el *look* acogedor) | `postprocessing` (pmndrs) | Bloom suave para las farolas, viñeta, grano, gradación de color y profundidad de campo. Agrupa los efectos en una sola pasada, así que es rápido |
| Colisiones y suelo | `three-mesh-bvh` | Para caminar por la ciudad y para los rayos de la lámpara sin motor de física. Suficiente para un juego sin combate |
| Física (solo si hace falta) | `@dimforge/rapier3d-compat` | Para objetos que caen, telas o carruajes. Probablemente no haga falta al principio |
| Diálogos y ramas | `inkjs` (lenguaje **Ink** de inkle) | Se escriben los diálogos como texto con decisiones y variables, en el editor gratuito **Inky**. Perfecto para una historia con cuatro finales |
| Animación de interfaz y cámara | `gsap` | Transiciones suaves, aparición de textos, movimiento de la lámpara |
| Cinemáticas | `@theatre/core` + `@theatre/studio` | Editor visual con línea de tiempo para las escenas del reloj y de los finales |
| Audio | `howler` | Música, ambientes en bucle y sonido posicional sencillo. Para la decadencia acústica (desafinar en tiempo real), Web Audio directo o `tone` |
| Texto 3D | `troika-three-text` | Letreros, etiquetas de frascos y páginas de libros dentro del mundo |
| Herramientas de depuración | `lil-gui` o `tweakpane` | Ajustar luces y colores en vivo |
| Optimización de modelos | `@gltf-transform/cli` | Comprime los GLB (meshopt, Draco y texturas KTX2): de MB a KB |
| Guardado | `localStorage` o IndexedDB (`idb-keyval`) | Sin servidor |

**Cuando me pegues los posts de X** comparo esta lista con las librerías que mencionan y la ajusto.

## Recursos gráficos y sonoros

### Ya disponibles en esta sesión
- **fal.ai está conectado.** Puedo generar arte conceptual, texturas, sprites, modelos 3D a partir de imágenes, efectos de sonido y música sin que configures nada. Lo ideal es empezar con 4–6 imágenes conceptuales (el salón de té, el callejón con el reloj, la Ópera parasitaria y la Costa Blanca) para fijar el estilo antes de modelar nada. Cada generación tiene un coste en tu cuenta de fal.
- **Habilidades de Blender, three.js y diseño de juego** instaladas en el repositorio (art bible, especificaciones de recursos, exportación a GLB, etc.).

### Gratuitos y con licencia libre
- **Poly Haven** (CC0): texturas, HDRI y modelos. Ya lo usas en el portfolio.
- **ambientCG** (CC0): texturas PBR.
- **Quaternius** y **Kenney** (CC0): modelos *low poly* y personajes con animaciones.
- **Mixamo** (gratuito con cuenta de Adobe): animaciones de captura de movimiento para personajes humanoides.
- **Freesound**: efectos de sonido. Revisa la licencia de cada uno (CC0 o CC-BY con atribución).
- Fuentes tipográficas: **Google Fonts**, por ejemplo IM Fell English (victoriana) o Cormorant Garamond.

### Dirección de arte propuesta (para la *art bible*)
- **Estilo:** *low poly* pintado a mano, como un diorama de porcelana. Luz de gas muy cálida y mucha niebla. Formas redondeadas y suaves.
- **Personajes:** proporciones ligeramente estilizadas (cabezas un poco grandes, manos expresivas). Sin realismo, para que el horror sea sugerido y nunca desagradable.
- **Dos materiales por cosa:** cada objeto importante necesita su versión «sueño» y su versión «real». Es la clave técnica de toda la producción.

## Qué tienes que instalar en tu PC

Las instrucciones valen para Windows (con `winget`) y macOS (con Homebrew). Si usas Linux, dímelo y te las adapto.

### 1. Lo básico para programar (obligatorio)

| Programa | Para qué |
|---|---|
| **Node.js LTS** | Ejecutar Vite y las librerías |
| **Git** | Control de versiones |
| **Visual Studio Code** | Editor de código |
| **Chrome o Edge** | Probar el juego (las herramientas de desarrollo de WebGL son mejores) |

En Windows, abre PowerShell y ejecuta:

```bash
winget install OpenJS.NodeJS.LTS Git.Git Microsoft.VisualStudioCode
```

En macOS (con Homebrew instalado):

```bash
brew install node git && brew install --cask visual-studio-code
```

### 2. Blender (obligatorio para los modelos)

Descárgalo gratis de https://www.blender.org/download/ (la última versión estable), o en Windows:

```bash
winget install BlenderFoundation.Blender
```

### 3. Inky, el editor de diálogos (recomendado)

Descárgalo de https://github.com/inkle/inky/releases. Sirve para escribir y probar los diálogos ramificados.

### 4. Conectar Blender conmigo (opcional, pero muy útil)

Esta sesión se ejecuta en la nube, así que no puedo abrir el Blender de tu PC por mi cuenta. Hay dos formas de trabajar juntos con Blender:

**Opción A (sencilla): tú modelas y yo reviso.** Me mandas los `.blend` o los `.glb` (subiéndolos al repositorio o al chat) y yo los optimizo, los integro en el juego y te digo qué cambiar.

**Opción B: que yo controle Blender en tu PC.** Hace falta una sesión de Claude Code que se ejecute en tu ordenador y el complemento Blender MCP:

1. Instala `uv`, el gestor de Python que usa el servidor MCP:
   - Windows: `winget install astral-sh.uv`
   - macOS: `brew install uv`
2. Descarga el complemento `addon.py` del repositorio https://github.com/ahujasid/blender-mcp.
3. En Blender: **Edit → Preferences → Add-ons → Install from Disk…**, elige `addon.py` y actívalo.
4. En la vista 3D de Blender, pulsa **N**, abre la pestaña **BlenderMCP** y pulsa **Connect**.
5. Instala Claude Code en tu PC (o usa la app de escritorio de Claude) y registra el servidor en la carpeta del proyecto:

```bash
claude mcp add blender -- uvx blender-mcp
```

6. Abre una sesión de Claude Code en esa carpeta. Desde ahí puedo crear y modificar escenas en tu Blender. Si quieres seguir usándola desde el móvil o la web, en la app de escritorio de Claude activa **Settings → Claude Code → Remote Control** y comparte la carpeta del proyecto.

### 5. Godot (solo si prefieres un editor visual)

No es necesario con la pila recomendada. Si quieres probarlo: https://godotengine.org/download.

### Lo que **no** necesitas
Unity, Unreal, licencias de pago o una tarjeta gráfica potente: three.js funciona en cualquier ordenador de los últimos años.

## Qué necesito que me des o conectes

| Qué | Para qué | Cómo |
|---|---|---|
| **Texto o capturas de los 5 posts de X** | Ver las librerías y los juegos de ejemplo | Pégalos en el chat. x.com está bloqueado en este entorno y, aunque se permita, X no sirve el contenido sin JavaScript |
| **Un repositorio propio para el juego** (recomendado) | Separarlo del portfolio | Pídemelo y creo un repositorio privado `vispera` en tu cuenta de GitHub. Mientras tanto, todo está en la carpeta `vispera/` de este repositorio, sin tocar el portfolio |
| Tu decisión sobre el estilo visual | Hacer el arte conceptual con fal | Elige entre las propuestas de la *art bible* cuando las tenga |
| (Opcional) Blender conectado | Que yo modele directamente | Paso 4 de arriba |

## Plan de producción propuesto

1. **Art bible y arte conceptual** (fal): fijar paleta, luz, materiales y personajes. 1 semana.
2. **Rebanada vertical del Prólogo**: el Distrito del Té, el salón de Svapna, el callejón y el reloj con la mecánica de la lámpara y el envés. Es lo que demuestra si el juego funciona. 3–4 semanas.
3. **Sistema de diálogos con Ink** y la libreta de casos.
4. **Actos I y II**.
5. **Actos III a V y los cuatro finales**.
6. **Pulido, audio, accesibilidad y versión móvil**.
