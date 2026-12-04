# 10 · Recursos, herramientas e instalación

## Decisión de motor: three.js, no Unity, Unreal ni Godot

El juego es **para navegador**, tiene que cargar rápido y debe funcionar en el móvil. Con esas condiciones:

| Opción | Veredicto | Por qué |
|---|---|---|
| **three.js + Vite + TypeScript** | ✅ **Recomendado** | Es la web nativa: carga en segundos, pesa poco y funciona en el móvil. Ya lo conoces del portfolio. El santuario del gato de musgo de uno de los vídeos de referencia está hecho con three.js. Además, Claude puede compilarlo, ejecutarlo y hacerle capturas en la nube, sin tu PC |
| Godot 4 (exportación web) | Alternativa válida | Tiene un editor visual cómodo y su exportación web funciona, pero solo con GDScript (C# no se exporta a web, al menos hasta donde llega mi información). Carga más lenta que three.js y requiere cabeceras especiales en el servidor para los hilos |
| Unity 6 | ⚠️ Solo si renuncias al navegador | Los artículos de Kensei usan Unity 6 con su plugin oficial para agentes, y funciona muy bien. Pero el editor tiene que correr en tu PC (no en la nube), y la versión web de Unity sigue pesando decenas de MB y cargando lenta en el móvil. Para un juego de PC/Steam sería una buena opción; para navegador, no |
| Unreal | ❌ No | Dejó de exportar a HTML5 hace años |
| **Blender** | ✅ **Imprescindible** | No es un motor: es para modelar, texturizar y animar. Exporta en GLB, que three.js lee directamente |

**Lo que sí copiamos de los artículos:** el flujo de recursos (fichas de referencia → generador 3D → Blender sin ventana con scripts de Python → GLB). No depende del motor: la última salida es un GLB, que three.js carga directamente.

El portfolio carga three.js desde un CDN en un solo `index.html`. Para el juego conviene un proyecto con **npm + Vite + TypeScript**, para poder dividir el código en módulos, tener recarga instantánea y optimizar los recursos al compilar.

### Decisión final del motor (diciembre de 2026)

**three.js r186 con `WebGPURenderer`**, que pasa a WebGL2 solo si el navegador no tiene WebGPU. Motivos:
- **Calidad:** para un estilo *toon* pintado, la calidad la dan el arte, la luz y los *shaders*, no el motor. Con WebGPU y los materiales de nodos (TSL) hay *shaders* propios, posprocesado y miles de objetos instanciados sin límite práctico. Babylon.js 9 está al mismo nivel técnico, pero three.js tiene más ejemplos y es lo que ya conoces.
- **Peso:** unos 300 kB comprimido, frente a 8–11 MB de una compilación web vacía de Unity.
- **Productividad con Claude:** se compila, se ejecuta y se captura todo en la nube, sin tu PC. Cada iteración es más rápida, y eso se nota en la calidad final.
- **Ningún motor de pago mejora esto para navegador.** Unity 6.6 ya soporta WebGPU en web, pero sigue pesando más y su editor tiene que estar en tu PC. Unreal no exporta a web.
- Si algún día quieres el juego en Steam, se empaqueta con Tauri o Electron sin rehacer nada.

## Presupuesto: 30 € al mes

Después de comparar precios y reseñas de diciembre de 2026, la recomendación es **no pagar suscripciones este mes y meter el dinero en créditos de pago por uso de fal**:

| Opción | Precio | Por qué sí o por qué no |
|---|---|---|
| **Créditos de fal** (pago por uso) | **20–25 $** | ✅ Ya está conectado y lo puedo usar yo directamente desde la nube. Desde un solo saldo se accede a Tripo, Hunyuan3D v3, Rodin, Trellis y Meshy, además de imagen (Nano Banana, de Google, y GPT Image, de OpenAI), sonido y música. Permite probar la misma ficha en 3–4 generadores y quedarse con el mejor. Orientativo: imagen ≈ 0,04–0,15 $, Tripo ≈ 0,20–0,60 $, Rodin ≈ 0,40 $, Hunyuan3D v3 ≈ 0,38 $, Trellis ≈ 0,02 $ |
| Tripo Studio Pro | 20 $/mes (3.000 créditos) | ⚠️ Muy buen precio por modelo y tiene segmentación en partes y rig en la web, pero sus créditos **no sirven para la API**: tendrías que usarlo tú a mano. Interesante el mes que toque producir todos los personajes |
| Meshy Pro | 20 $/mes (1.000 créditos) | ⚠️ El flujo más completo (rig y 500 animaciones), pero también es manual en la web, y el rig y las animaciones ya los hacemos gratis en Blender |
| Hyper3D Rodin Creator | ≈ 30 $/mes | ❌ El más detallado, pero da modelos de ~500.000 triángulos y a veces se aparta de la referencia. Por fal se puede probar suelto (≈ 0,40 $) sin suscribirse |
| Higgsfield | 9–19 $/mes | ❌ Este mes no: es para vídeo e imagen (tráileres y cinemáticas). Útil al final, para el tráiler |
| Motor de pago | — | ❌ No hay ninguno que mejore el resultado en navegador |

**Reparto propuesto para este mes:** 25 $ de créditos de fal (≈ 60 imágenes de concepto y fichas + ≈ 25 modelos 3D, con pruebas comparativas incluidas), y el resto de reserva. Si tienes suscripción a Gemini o ChatGPT, las imágenes de ambiente se pueden hacer ahí sin gastar del presupuesto.

**Fuentes:** comparativas de precios de [Tripo](https://affmaven.com/tripo-pricing/), [Meshy](https://www.meshy.ai/pricing), [Rodin](https://costbench.com/software/ai-3d-generation/rodin-hyper3d/), [Higgsfield](https://www.krea.ai/blog/higgsfield-pricing-explained-2026-unlimited-credits-and-real-monthly-costs) y [fal](https://apitariff.com/models/fal-ai-hunyuan3d-v3-image-to-3d/); reseñas comparativas de [generadores 3D para juegos](https://zeroatoms.com/blog/ai-3d-model-generators-for-games) y de [motores web](https://app.cinevva.com/blog/2026-06-09-web-game-engines-2026-comparison).

## Librerías (pila propuesta)

| Para qué | Librería | Notas |
|---|---|---|
| Motor 3D | `three` (r186) | Con `WebGPURenderer` (y WebGL2 como respaldo automático) |
| Posprocesado (el *look* acogedor) | El posprocesado propio de three.js para WebGPU (nodos TSL) | Bloom suave para las farolas, viñeta, grano, gradación de color, contorno de tinta y profundidad de campo. (La librería `postprocessing` de pmndrs solo funciona con WebGL, así que no la usamos) |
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

Los posts de X no mencionan librerías de código: hablan del flujo de recursos 3D (ver más abajo).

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
- **Referencias de los vídeos:** la isla flotante con el globo de diente de león (texturas pintadas a mano, nubes como pinceladas, contorno de tinta suave y cámara cenital en diagonal) y el santuario del gato de musgo hecho con three.js (sombreado *toon* con pocas bandas, verdes saturados, luz que se filtra, personajes pequeños y monumentos grandes). Las dos son exactamente el *comfy* que buscamos.
- **Estilo:** sombreado *toon* pintado, con un contorno de tinta fino, como un diorama de porcelana. Luz de gas muy cálida y mucha niebla. Formas redondeadas y suaves.
- **Cámara:** en tercera persona, alta y en diagonal, como en los dos vídeos. Así se ve mucho escenario, el jugador se siente pequeño y es más cómodo en el móvil.
- **Personajes:** proporciones ligeramente estilizadas (cabezas un poco grandes, manos expresivas). Sin realismo, para que el horror sea sugerido y nunca desagradable.
- **Dos materiales por cosa:** cada objeto importante necesita su versión «sueño» y su versión «real». Es la clave técnica de toda la producción.

## Flujo de modelos 3D (adaptado de los artículos de Kensei)

La regla de oro de los artículos: **código para lo que se mide con regla, generador para lo que hay que esculpir.** Blender se ejecuta sin ventana, con scripts de Python que escribe Claude, y no necesita ningún plugin.

### Qué va por cada vía en Víspera

| Vía | Coste | Recursos del juego |
|---|---|---|
| **Python en Blender** (gratis) | 0 € | Edificios victorianos (un generador `buildings.py` con fachadas, ventanas, tejados y chimeneas por parámetros), farolas, adoquines, la Torre del Reloj, el Puente de Varolio, el Palacio de Porcelana, las cunas de porcelana, tazas y teteras sencillas, muebles, el **reloj de arena** (es una forma de torno: se modela perfecta por código, y el cristal se resuelve en el *shader*), la lámpara de ángulo, los frascos del Archivo y las cabañas de la Costa |
| **Generador 3D a partir de fichas** (≈ 0,20–0,60 $ por modelo) | ≈ 10–15 $ en total | Fórnix, Svapna (la del sueño y la real), Ínsula, Morrow, Vey, el Tálamo, Ignatius, Mrs. Bramble, Pip, Baku, la muñeca de porcelana de Ashby, Ashby dentro del reloj, las Polvaredas y los detalles orgánicos de la Ópera (costillas, nervios, tubos-tráquea) |
| **Poly Haven y otros CC0** (gratis) | 0 € | Texturas, plantas, sillas, juegos de té, lámparas y relleno de escenario |

### Los pasos

1. **Fichas de referencia** (con fal, que ya está conectado, o con cualquier generador de imágenes): cada personaje en 4 vistas (frente, derecha, espalda e izquierda) en pose A, fondo blanco, luz uniforme y **las manos vacías**. La lámpara de Fórnix y la tetera de Svapna van en una ficha de objetos aparte; si no, el generador las suelda a la mano.
2. **Generar el 3D desde 3 o 4 vistas, nunca desde una** (con una sola, el generador se inventa la espalda). Hay dos opciones:
   - **Tripo API** (lo que usan los artículos): ≈ 0,60 $ por personaje con textura detallada. Necesita una clave de API de su web para desarrolladores.
   - **fal**, ya conectado: ofrece modelos de imagen a 3D (entre ellos Tripo y Hunyuan3D) sin configurar nada más. Hay que comprobar el precio exacto de cada modelo antes de lanzar la tanda.
3. **Aligerar** (Blender sin ventana, gratis): de ~2 millones de triángulos a ≈ 15.000–40.000 por personaje (en navegador conviene menos que en Unity), con el detalle cocido en un mapa de normales. El color se cuece como *emit*, no como *diffuse*.
4. **Separar en partes y riggear** (gratis): etiquetar cabeza, torso, brazos, manos, piernas y ropa larga (abrigos y faldas victorianas, con huesos propios); esqueleto con nombres de Mixamo; pesos por reglas (el torso no se mueve con los huesos del brazo, la mano 100 % en su hueso). Prueba de poses midiendo el estiramiento.
5. **Animar en código** (gratis): reposo, andar, servir té, levantar la lámpara, kanashibari (quedarse rígido), sentarse. Medir el deslizamiento de los pies y que el último fotograma coincida con el primero en los bucles.
6. **Exportar a GLB** y comprimir con `gltf-transform` (meshopt + texturas KTX2) para que el navegador cargue rápido.
7. **Mirar y medir:** cada paso termina con una captura y con números (alturas, distancias, triángulos). La mayoría de los errores se ven en los números, no en la imagen.

### Lo especial de Víspera: dos versiones de cada cosa
Los objetos y personajes importantes tienen **versión de sueño** y **versión real** (Svapna joven y anciana, la calle dorada y la calle en ruinas). Se generan como dos modelos con **el mismo esqueleto y las mismas proporciones**, para poder cambiar de uno a otro con un fundido del *shader* sin que el personaje «salte».

### Dónde se ejecuta Blender
- **En la nube, en esta sesión:** el contenedor no puede descargar Blender de blender.org, pero sí instalar **Blender como módulo de Python** (`pip install bpy`, versión 5.x). Con eso puedo ejecutar aquí mismo los scripts de limpieza, rig, animación y exportación, sin tu PC.
- **En tu PC:** lo mismo, pero con la interfaz de Blender para que tú veas y retoques los modelos. Pasos 2 y 4 de la sección siguiente.

### Herramientas de la lista de Kensei y si nos sirven

| Herramienta | ¿La usamos? |
|---|---|
| Tripo Studio MCP / Tripo MCP / ComfyUI-Tripo | Solo si eliges Tripo y trabajas en tu PC. Desde la nube basta con la API |
| TripoSR (código abierto, local) | No: da caras blandas y manos fundidas, y necesita GPU |
| Blender MCP (el oficial de Blender Lab) | Opcional, para trabajar en tu PC con la ventana de Blender abierta |
| QuadriFlow / Instant Meshes (retopología a quads) | Solo para personajes que se deformen mucho. Para el resto basta con *decimate* |
| Robust Weight Transfer | Sí, si los pesos automáticos fallan con la ropa victoriana |
| Dem Bones, Bone Widget, Principled Baker, Magic UV | No hacen falta: lo hacemos por script |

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
| ~~Texto de los posts de X~~ | ✅ Recibido | — |
| **Generador 3D: Tripo o fal** | Hacer los personajes | Con **fal** no hace falta nada (ya está conectado). Con **Tripo**, crea una clave en su web para desarrolladores y te pediré que la guardes en un formulario seguro: nunca la pegues en el chat |
| **Un repositorio propio para el juego** (recomendado) | Separarlo del portfolio | Pídemelo y creo un repositorio privado `vispera` en tu cuenta de GitHub. Mientras tanto, todo está en la carpeta `vispera/` de este repositorio, sin tocar el portfolio |
| Tu decisión sobre el estilo visual | Hacer el arte conceptual con fal | Elige entre las propuestas de la *art bible* cuando las tenga |
| (Opcional) Blender conectado | Que yo modele directamente | Paso 4 de arriba |

## Plan de producción propuesto

0. **La página del juego** ([`GAME.md`](../GAME.md)): el juego en una página. Cada encargo a Claude empieza apuntando a ella, como recomiendan los artículos, para que nunca tenga que adivinar de qué va el juego. ✅ Hecha.
1. **Art bible y arte conceptual** (fal): 3–4 imágenes de ambiente hasta fijar el estilo, y después las fichas de 4 vistas de Fórnix, Svapna y Baku. 1 semana.
2. **Primeros modelos:** el Distrito del Té por código (edificios, farolas y el reloj de arena) y Fórnix, Svapna y Baku desde sus fichas.
3. **Rebanada vertical del Prólogo**: el Distrito del Té, el salón de Svapna, el callejón y el reloj con la mecánica de la lámpara y el envés. Es lo que demuestra si el juego funciona. 3–4 semanas.
4. **Sistema de diálogos con Ink** y la libreta de casos.
5. **Actos I y II**.
6. **Actos III a V y los cuatro finales**.
7. **Pulido, audio, accesibilidad y versión móvil**.
