# Víspera · El Mundo

**Qué es ahora.** Ya no hacemos un juego completo: **diseñamos un mundo** en **Unreal Engine 5.8.4**, megarrealista, oscuro y ominoso, que se puede recorrer con una **cápsula** (un personaje mínimo que camina, o una cámara libre que vuela). La historia de `docs/` sigue siendo la base: explica qué es cada lugar y por qué está como está. `GAME.md` queda en pausa.

**La regla visual que lo ordena todo.** Toda la región está en ruina, salvo **la Ciudad de la Víspera**, que está dominada por el sueño. Fuera hay cielo gris pardo, polvo, óxido, nieve sucia y silencio. Dentro del velo hay un atardecer dorado eterno, farolas encendidas, ventanas con luz y edificios intactos. Desde cualquier punto del mundo, la ciudad se ve en lo alto como un espejismo dorado que no pertenece a lo que la rodea.

![Mapa plantilla](arte/mapa/03-mapa-plantilla.jpg)

- `arte/mapa/03-mapa-plantilla.jpg`: **plantilla guía** con las regiones numeradas.
- `arte/mapa/01-mapa-boceto-google.jpg`: el boceto sin etiquetas.
- `arte/mapa/01-mapa-boceto-openai.jpg`: variante más oscura, como referencia de tono.
- `arte/mapa/02-vista-aerea-openai.jpg`: vista aérea de ambiente (escala, verticalidad, contraste ciudad/ruina).

El boceto es oblicuo y no tiene escala exacta. Las medidas de abajo mandan. **La vista aérea es la referencia visual principal**: el encuadre, la luz y el contraste que buscamos.

El terreno ya está generado a partir de estas medidas: ver [mundo/terreno/](mundo/terreno/README.md).

---

## Escala y alturas

- **Tamaño:** terreno de **8 × 8 km** (mapa de alturas de 4033 × 4033, 2 m por píxel; se puede subir a 8129 × 8129, 1 m por píxel) con World Partition. Fuera de ese cuadrado, montañas de fondo como mallas lejanas.
- **Cota 0:** el mar de brea. Todas las alturas son sobre ese nivel.
- **Verticalidad:** el mundo va de −430 m (fondo del Pozo Nueve) a 1100 m en el Campo Sacroníveo y casi 2000 m en las cumbres del borde. La Torre del Reloj llega a 1000 m. Más de 2 km de desnivel visible.

| # | Región | Posición | Altura | Qué la hace espectacular |
|---|---|---|---|---|
| I | **La Ciudad de la Víspera** | Centro | Meseta a 650 m; Torre del Reloj hasta 1000 m | Una ciudad gótica victoriana entera sobre una columna de roca aislada, con acantilados verticales de 600 m. La única luz cálida del mundo. |
| II | **El Campo Sacroníveo** | Norte | Meseta de 900 a 1100 m | Altiplano blanco sobre paredes de 500 m, lago helado, ermitas en ruina, un acueducto que baja en escalones hasta la ciudad. Cascadas congeladas en el borde. |
| III | **El Valle de las Adormideras** | Oeste | Valle de 120 a 200 m | Un mar rojo de adormideras bajo el cielo gris. Un árbol muerto gigante de 200 m que se ve desde todo el mapa. La Fortaleza del Anillo sobre un pilar de roca de 300 m. |
| IV | **El Mar de Polvo** | Este | Dunas de 150 a 300 m | Catedrales góticas de hasta 180 m enterradas en dunas grises y ocres. Tormentas de polvo. Aquí viven las Polvaredas. |
| V | **La Ciénaga de Herrumbre** | Sureste | Barrizal de 40 a 80 m; Pozo Nueve hasta −400 m | Fango naranja y gris, chimeneas de mina caídas, siluetas de óxido. El Pozo Nueve, un agujero negro de 600 m de diámetro, sin fondo visible. |
| VI | **La Costa Blanca** | Sur | De 0 a 15 m | Salinas blancas que ciegan junto a un mar negro y espeso que no refleja nada. El poblado Velante (la aldea) y el ciprés blanco. El único cielo de verdad. |
| VII | **La Garganta** | Rodea la ciudad | Fondo a 20 m | El abismo que aísla la meseta. Niebla densa en el fondo; desde abajo la ciudad no se ve, solo un resplandor. |

### Los pasos entre regiones
- **Puente de Varolio:** 1,2 km de arcos de piedra que cruzan la Garganta, desde la **Puerta de Marfil** (borde este de la meseta, 650 m) hasta la Cresta de Varolio (560 m). Desde allí, un camino en zigzag baja a la Ciénaga y a la **Puerta de Cuerno**, envuelta en niebla.
- **Acueducto roto:** une el Campo Sacroníveo con la ciudad. Tramos caídos; el agua de Mnemósine ya no llega (la desviaron hacia las destilerías).
- **Camino de tablones de los Velantes:** cruza la Ciénaga hasta la Costa Blanca.
- **Sendas del valle:** el Valle de las Adormideras baja hacia las salinas por el oeste.

---

## Qué cuenta cada región (unido a la historia)

- **La Ciudad.** Es la Ciudad de la Víspera, pintada encima de las Ruinas de Æthermoor (ver `docs/05-lugares.md`). Desde dentro todo es perfecto. En el borde del velo se ve la costura: el oro se desprende y deja ver piedra quemada.
- **El Campo Sacroníveo.** Aquí nace el agua de Mnemósine. La nieve no se derrite porque el tiempo está detenido (la ley del Presente Fósil, `docs/02-cosmologia-y-leyes.md`): copos suspendidos en el aire, huellas que no se borran, peregrinos congelados de pie a mitad de paso. Las ermitas eran de la Orden de la Cera.
- **El Valle de las Adormideras.** La flor del sueño. *Propuesta:* era el campo de cultivo para la primera mezcla del té, antes de la fábrica. El Árbol Seco y la Fortaleza del Anillo todavía no tienen papel en la historia; se lo daremos si te convence la región.
- **El Mar de Polvo.** Es donde Kur avanzó más: el antiguo páramo, devorado. Las catedrales son la parte de Æthermoor que quedó fuera del velo.
- **La Ciénaga de Herrumbre y la Costa Blanca.** Tal como están en `docs/05-lugares.md`, ahora con su posición y su altura fijadas.

---

## Cómo se consigue el realismo en Unreal 5.8.4

| Necesidad | Herramienta |
|---|---|
| Terreno enorme con erosión creíble | Mapa de alturas de 16 bits generado por código desde esta plantilla (lo hago yo en la nube) e importado como Landscape con World Partition |
| Rocas, acantilados, ruinas, suelos | **Quixel Megascans** (gratis en Fab) con **Nanite** |
| Relieve fino del suelo (barro, dunas, nieve) | Desplazamiento de Nanite en el material del Landscape |
| Repartir adormideras, escombros, chimeneas, lápidas | **PCG** (generación procedural) por capas pintadas del Landscape |
| Luz y atmósfera | **Lumen**, Sky Atmosphere, Volumetric Clouds, Exponential Height Fog y **Local Fog Volumes** (niebla de la Garganta, polvo del este) |
| La ciudad como «otro mundo» | Una cúpula del velo con material traslúcido (fresnel dorado), un Post Process Volume solo sobre la ciudad con gradación cálida, niebla local ámbar y miles de luces con **MegaLights** |
| Polvo, nieve suspendida, brea | **Niagara** (partículas) y un material de agua oscura sin reflejos para el mar de brea |
| Sonido | MetaSounds: viento por región, silencio dentro de la Garganta, música lejana dentro del velo |

**La cápsula.** Dos modos con una tecla para cambiar:
1. **A pie:** el personaje de la plantilla en tercera persona, sin animaciones especiales, para sentir la escala a 1,78 m.
2. **Vuelo libre:** una cámara con colisión para recorrer el mundo y hacer capturas.

---

## Plan

1. ~~Aprobar el mapa.~~ Hecho.
2. ~~**Mapa de alturas**~~ Hecho: 4033 × 4033 a 16 bits con erosión y nueve capas de material, en `mundo/terreno/`. El generador (`tools/mundo/generar_terreno.py`) puede sacarlo a 8129 × 8129 cuando el PC lo aguante.
3. **Bloqueo en Unreal:** importar el terreno, colocar formas grises para la ciudad, el puente, las catedrales y el árbol, y la cápsula. Comprobar la escala recorriéndolo.
4. **Región por región:** materiales, Megascans y PCG. Primero la Ciudad y la Garganta, porque son el contraste que define el mundo.
5. **Luz y atmósfera final** y una cámara cinemática que recorra el mundo (Sequencer) para un vídeo.

Los pasos 3 a 5 necesitan Unreal en tu PC. Con una carpeta compartida por Remote Control y Unreal MCP activo, los hago yo desde aquí.
