# Pasos en tu PC para continuar (Unreal Engine 5.8.4)

**Por qué así.** El MCP de Unreal funciona dentro de tu PC (`127.0.0.1`), y una sesión de Claude en la nube no puede llegar a él. La forma de desbloquearlo es trabajar con **Claude Code en tu PC**: esa sesión ve el editor de Unreal (por el MCP) y este repositorio. Para esto **no hacen falta** Remote Control, la carpeta `D:\Descargas2\carpeta_visual` ni Visual Studio.

Al terminar tendrás dos carpetas:
- `C:\Proyectos\portfolio-jorge`: este repositorio, con todo Víspera (historia, mapa, terreno).
- `C:\Proyectos\Vispera`: el proyecto de Unreal.

---

## 1. Git y Git LFS (5 min)

Abre **PowerShell** y comprueba:

```powershell
git --version
git lfs version
```

Si alguno da error, instálalo:

```powershell
winget install --id Git.Git -e
winget install --id GitHub.GitLFS -e
```

Cierra PowerShell, ábrelo otra vez y ejecuta una sola vez:

```powershell
git lfs install
```

## 2. Descargar el repositorio (2 min)

```powershell
mkdir C:\Proyectos
cd C:\Proyectos
git clone -b claude/charming-gauss-jzt4nx https://github.com/oblivionwing26/portfolio-jorge.git
```

Si te pide iniciar sesión en GitHub, se abrirá una ventana del navegador: acepta.

## 3. Crear el proyecto de Unreal (5 min)

1. Abre el **Epic Games Launcher** → **Unreal Engine** → **Biblioteca** → **Iniciar** en la 5.8.4.
2. Elige **Games** → **Third Person**. Su personaje ya es la cápsula que recorrerá el mundo.
3. Opciones: **Blueprint**, **Desktop**, **Maximum**, sin **Starter Content**.
4. **Project Location:** `C:\Proyectos`. **Project Name:** `Vispera`. Pulsa **Create**.

## 4. Activar los plugins (3 min)

1. En el editor, entra en **Edit → Plugins**.
2. Busca **MCP** y marca **Unreal MCP**. Es experimental: acepta el aviso.
3. Busca **Python Editor Script Plugin** y comprueba que está marcado; si no, márcalo.
4. Pulsa **Restart Now**.

## 5. Arrancar el servidor MCP y generar la configuración (2 min)

1. Entra en **Edit → Editor Preferences** y escribe **MCP** en el buscador.
2. Si hay una opción para arrancar el servidor automáticamente, actívala.
3. En **MCP Client → Client Selection** deja **Claude Code** y pulsa **Generate Client Config**.
4. Comprueba que existe el fichero `C:\Proyectos\Vispera\.mcp.json`.
5. **Deja el editor abierto.** El servidor solo funciona mientras está abierto.

Si en la 5.8.4 algún nombre no coincide, haz una captura de lo que ves al buscar «MCP» y tráela.

## 6. Abrir Claude Code en tu PC (5 min)

**Opción A: la app de escritorio de Claude.** Pestaña **Code**, elige trabajar **en este ordenador** (local) y abre la carpeta `C:\Proyectos\Vispera`.

**Opción B: terminal.** En PowerShell:

```powershell
irm https://claude.ai/install.ps1 | iex
cd C:\Proyectos\Vispera
claude
```

Con cualquiera de las dos:
1. Si pregunta si confías en el servidor MCP del proyecto (`.mcp.json`), di que sí.
2. Escribe `/mcp`: debe aparecer el servidor de Unreal como conectado.
3. Escribe `/add-dir C:\Proyectos\portfolio-jorge` para que vea el repositorio.
4. Opcional: escribe `/plugin`, busca **Unreal Engine Skills** e instálalo.

## 7. Primer encargo (pégalo tal cual en esa sesión)

```text
Proyecto de Unreal 5.8.4 "Vispera" con el MCP de Unreal conectado. El diseño está en
C:\Proyectos\portfolio-jorge\vispera: lee MUNDO.md y mundo\terreno\README.md y terreno.json antes de nada.

1. Dime qué herramientas del MCP de Unreal tienes disponibles.
2. Crea un nivel L_Mundo con World Partition (plantilla Open World) y guárdalo.
3. Importa mundo\terreno\altura_4033.png como Landscape con los valores de terreno.json:
   Location X -400000, Y -400000, Z 78000; Scale X 198.4127, Y 198.4127, Z 500;
   Section Size 63x63, 2x2 secciones por componente.
4. Crea un material de Landscape M_Terreno con nueve capas (nieve, adormideras, polvo, oxido,
   sal, brea, roca, ciudad, paramo), cada una con un color provisional, e importa sus pesos
   desde mundo\terreno\capas\.
5. Coloca bloques grises provisionales usando lugares_km de terreno.json
   (x hacia el este, y hacia el sur, en km desde la esquina noroeste;
   en Unreal X = x*100000 - 400000 y Y = y*100000 - 400000, en cm):
   la ciudad sobre la meseta (650 m), la Torre del Reloj (350 m de alto), el Puente de Varolio
   (de la meseta a la Cresta de Varolio, 560 m), las catedrales del Mar de Polvo y el Árbol Seco.
6. Luz y atmósfera: SkyAtmosphere, Directional Light baja y cálida, Exponential Height Fog,
   Volumetric Cloud y SkyLight. Tono gris pardo y ominoso.
7. Pon el PlayerStart en la Cresta de Varolio y comprueba que el personaje de Third Person
   aparece ahí.
8. Haz una captura desde el sureste, mirando a la ciudad, y compárala con
   vispera\arte\mapa\02-vista-aerea-openai.jpg. Guarda todo y dime qué ha salido mal.
```

---

## Qué no hace falta ahora
- **Visual Studio / Build Tools:** solo si el proyecto pasa a usar C++ o plugins que se compilen.
- **Remote Control y `carpeta_visual`:** con la sesión local no se necesitan.
- **Git en el proyecto de Unreal:** lo configuraremos con LFS cuando tenga contenido.
