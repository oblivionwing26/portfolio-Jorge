# 07 · Mecánicas

Género: **aventura de investigación y exploración en 3D, en tercera persona con cámara sobre el hombro, sin combate (por ahora)**, para PC, hecha en Unreal Engine 5. Referencias: Bloodborne y Dark Souls en el mundo interconectado y la atmósfera; *Return of the Obra Dinn* y *Outer Wilds* en la investigación (deducir leyes).

## Exploración

- **Movimiento:** andar, correr, esprintar, agacharse, saltar huecos cortos, encaramarse a bordes bajos, subir y bajar escaleras de mano, deslizarse por tejados en pendiente. Animaciones del Game Animation Sample de Epic (*motion matching*), adaptadas a Fórnix.
- **Mundo interconectado:** los distritos están unidos por calles, tejados, alcantarillas y pasadizos. Se abren **atajos** (una verja que solo se abre desde dentro, una escalera que se baja, un puente que vuelve a aparecer cuando alguien lo recuerda) que acortan el camino a los refugios.
- **Hornillos de té:** en algunas plazas hay pequeños hornillos de té callejeros. Encenderlos crea un punto de descanso: guardar la partida, bajar la Lucidez y viajar al salón de Svapna. Son el equivalente a las hogueras de los souls, pero con té.
- **Peligro sin combate:** caídas, zonas de penumbra donde el velo es fino (la Lucidez sube sola), las Polvaredas fuera de la ciudad (vuelven gris lo que tocan; hay que esquivarlas) y los sacerdotes de la Orden de la Cera, que patrullan zonas restringidas (hay que evitar que te vean). Si te atrapan o te caes, despiertas en el último hornillo, sin perder lo descubierto.
- **Verticalidad:** la Torre del Reloj, la catedral y la Ópera se escalan por dentro y por fuera. Desde las alturas se ven los distritos y los lugares por descubrir, sin mapa en pantalla.

## Bucle principal

```
pasear por la ciudad ──► notar una anomalía ──► inspeccionarla (lámpara, ángulo, sombra)
        ▲                                                 │
        │                                                 ▼
volver al salón de té ◄── decidir (té o Lucidez) ◄── anotarla en la libreta / Baku se come el fragmento
(descansar, decorar, hablar)
```

Cada acto es un «caso» con un objetivo claro, pistas repartidas por el distrito y una conclusión que el jugador escribe en la libreta, eligiendo entre piezas de información (como en Obra Dinn, pero con menos piezas). Si se equivoca, no pasa nada: Ínsula o Svapna le dan una pista.

## La lámpara de ángulo

La herramienta principal. Una linterna de gas de mano.
- **Inspección de objetos:** el objeto se aísla en un pequeño escenario y se gira con el ratón o el stick. La lámpara se mueve alrededor como una fuente de luz independiente.
- **Envés:** las caras de un objeto que nadie miró tienen un segundo material (el real) que solo aparece cuando la luz de la lámpara las alcanza **desde un ángulo concreto**. Técnicamente, es un material de Unreal que mezcla la capa del sueño con la real según el ángulo entre la luz, la superficie y la cámara.
- **Sombras verdaderas:** al acercar la lámpara a una persona o a un objeto, su sombra proyectada usa **otro modelo**: el real. Técnicamente, la sombra se calcula con un modelo invisible distinto del que se ve.
- **Penumbra:** en los callejones sin farolas, la lámpara es la única luz y el velo es más fino. Ahí se encuentran más anomalías.

## Lucidez

El equivalente de la Perspicacia de Bloodborne, pero suave y reversible.
- **Sube** al descubrir verdades (pistas clave, envés, sombras, fragmentos que se come Baku).
- **Baja** al beber té, dormir en el salón o asistir a la comunión.
- **Efectos visuales y sonoros por nivel** (0–5):
  - 0–1: la ciudad es perfecta. Música limpia.
  - 2: aparecen déjà vus y sombras extrañas.
  - 3: decadencia acústica en los callejones. Algunas caras parpadean.
  - 4: la arquitectura parasitaria se ve a simple vista. Hay kanashibaris en la calle.
  - 5: se ve la capa real debajo, a trozos. Baku se esconde.
- **No hay castigo** por tener la Lucidez alta o baja. Con la Lucidez alta se ve más y se avanza más rápido, pero el mundo es menos acogedor. Con la Lucidez baja, todo es más bonito y hay que observar con más cuidado. El jugador elige su comodidad.
- **Consecuencia narrativa única:** si la Lucidez está a 5 durante el Acto III, el Tálamo lo nota y su primera oferta cambia.

## La ceremonia del té

- Un minijuego tranquilo y siempre disponible: elegir hojas, temperatura del agua y tiempo de infusión. Cada té tiene un efecto: bajar la Lucidez, recordar el diálogo de un personaje o revelar una pista (el té de Mrs. Bramble que sabe a sal).
- Servir té a un personaje abre diálogos especiales. Es la principal forma de «resolver» los enfrentamientos (Amandine, Morrow).

## Baku y los fragmentos de pesadilla

- Las anomalías resueltas dejan **fragmentos de pesadilla**: pequeños brillos negros y dorados. Baku se los come y el jugador lee un recuerdo breve (texto, voz o una viñeta).
- Algunos fragmentos contienen **Nombres** de muertos (63 en total, para el final Turiya).
- Los fragmentos de Ínsula son necesarios para rescatarla en el Acto III.

## El refugio: La Taza de Svapna

- Decoración libre con objetos encontrados: tazas, plantas, cuadros, discos para el gramófono con las canciones del Coro y velas del Acto III.
- **Cambia con la historia:** grietas, la taza siempre rota, el reloj de pared que se para y, en el Acto IV, la ausencia de Svapna durante un rato.
- Es donde se guarda la partida.

## El día que se repite

- La ciudad vive siempre la misma tarde, de las cinco y un minuto a las cinco en punto. **No hay temporizador real**: el reloj solo avanza al completar hitos o al dormir en el salón. Así el bucle es parte de la historia sin agobiar.
- Los vecinos tienen rutinas fijas, y el jugador las puede aprender para encontrarse con ellos en el momento adecuado (al estilo de Outer Wilds, pero sin perder nada).
- Al «reiniciar» el día, Fórnix conserva todo lo aprendido (Ley del Presente Fósil).

## Interfaz

- Mínima: sin barras de vida. La Lucidez se ve como el nivel de té en una tacita, en una esquina.
- La libreta de casos es un cuaderno dibujado a mano (interfaz de Unreal, con UMG).
- Texto de diálogos en tipografía con serifa, en bocadillos de papel.

## Controles

- **Mando (prioritario):** stick izquierdo para moverse, derecho para la cámara, A/X para saltar, B/Círculo para agacharse, X/Cuadrado para interactuar, gatillo izquierdo para alzar la lámpara, gatillo derecho para inspeccionar, Select para la libreta.
- **Teclado y ratón:** WASD, ratón para la cámara, Espacio para saltar, Mayúsculas para esprintar, E para interactuar, clic derecho para alzar la lámpara, Tab para la libreta.

## Accesibilidad

- Subtítulos siempre activos para la decadencia acústica (indican «[los violines chirrían]»).
- Opción de reducir el movimiento de cámara y los parpadeos de las anomalías.
- Modo daltónico para el envés (además del color, cambia la textura).
