# Noche de cacería: escenas y assets

La animación dura unos 5 minutos y medio y va creciendo poco a poco: empieza con una sola gota en la oscuridad y termina en «Lucidez», que vuelve a esa misma gota. Cada escena está en borrador y se irá perfeccionando una a una.

## Qué tipo de imagen sirve

- **A · Objeto o personaje suelto.** Una sola figura entera, sin recortar, sobre fondo liso (blanco o gris), de frente o a tres cuartos. Con fal.ai la convierto en un modelo 3D y la paso a nube de puntos. Es lo que más mejora la calidad.
- **B · Composición.** Una captura o ilustración del plano que imaginas. Solo la uso como guía de cámara, colores y distancias. No se mete en la animación.
- **C · Plano o textura.** Algo casi plano (vidriera, esfera del reloj, nebulosa, rosetón) que puedo pintar directamente en puntos.

Las imágenes del juego valen como guía (B). Lo que acaba dentro de la página son recreaciones propias: modelos e imágenes generados, nunca arte original del juego.

## Escenas

| # | Escena | Qué aparece | Qué me sirve (prioridad) |
|---|---|---|---|
| I | Transfusión | Gota de sangre que cae en una jeringa de cristal; la jeringa se va llenando y gotea a un charco | A: jeringa antigua de cristal y metal · B: la intro del juego |
| II | Yharnam, la ciudad | Calle gótica bajo la lluvia, farolas, agujas, catedral al fondo | B: 2–3 vistas de calles · A: farola, carruaje, ataúd con cadenas |
| III | La Iglesia de la Sanación | Gran escalinata hacia la catedral, figuras de blanco con sombrero alto, candelabros, incienso | A: miembro de la Iglesia de blanco · C: rosetón o vidriera · B: la catedral |
| IV | El cazador | Cazador con tricornio y capa, sierra que se despliega, pistola | A: cazador de cuerpo entero · A: hacha-sierra abierta y cerrada · A: trabuco |
| V | La plaga de las bestias | Bestias, hoguera y turba con antorchas y horcas | A: bestia de Yharnam (cuerpo entero) · A: vecino con antorcha |
| VI | La espada de luz de luna | Espadón clavado en el suelo que brilla en verde azulado | A: la espada sola, de frente |
| VII | El Sueño del Cazador | Jardín de flores blancas, lápidas, taller, árbol y la Muñeca | A: la Muñeca · A: lápida · B: el taller y el jardín |
| VIII | El primer cazador | Anciano con sombrero y guadaña entre flores, luna enorme | A: el anciano con la guadaña · A: la guadaña sola |
| IX | La torre del reloj | Reloj gigante con agujas que giran, cazadora sentada, velas | A: la cazadora sentada · C: esfera del reloj · A: silla alta gótica |
| X | Yharnam, la Reina | La luna roja desciende sobre la Reina; el hijo que no llegó a nacer | A: la Reina de espaldas ante la luna · B: salón del laberinto |
| XI | Lo arcano | Criatura de muchos brazos sobre una torre, ojos en el cielo | A: la criatura · B: la catedral donde se agarra |
| XII | Lo cósmico | El cazador cruza con su farol la boca de roca de una cueva inundada de sangre, con paredes de riscos y tumbas; al fondo, bajo una columna de luz, la hija del cosmos de frente, un altar con el cáliz detrás y una bóveda que se vuelve cielo | A: cerebro con ojos · C: nebulosa o galaxia · B: ambiente de la Pesadilla |
| XIII | La Pesadilla | Mar gris, olas y un cadáver colosal en la orilla | A: el cadáver (costillas, cabeza) · B: la playa |
| XIV | Luna de sangre | Luna roja que sube tras la ciudad, cuervos, cazador en una azotea | C: luna roja · A: cuervo |
| XV | La Presencia de la Luna | Ser pálido con tentáculos ante la luna roja, campo de flores | A: la criatura de cuerpo entero |
| XVI | Amanecer | De noche al alba, sol que sube, el anciano dormido en su silla de ruedas, tornado de pétalos | A: silla de ruedas antigua |
| XVII | Lucidez (final) | Ver abajo | Hecha en código; no necesita assets |

## Final: «Lucidez» (XVII, 45 s) · montado

Idea: el cazador despierta del todo. Mezcla lo divino, la sangre, la lucidez, la decadencia gótica y lo lovecraftiano, y cierra el círculo con la gota de la escena I.

1. **Silencio (0–8 s).** Campo de flores blancas en la niebla. El cazador de rodillas en el centro, de espaldas, con el arma clavada a su lado. Cae ceniza.
2. **La catedral invertida (8–18 s).** Del cielo baja, boca abajo, una catedral gótica en ruinas, como una raíz de piedra. Sus agujas apuntan al cazador y se van desmoronando en polvo de puntos.
3. **La sangre sube (18–28 s).** De las flores brotan hilos de sangre que suben en espiral hacia la catedral, en lugar de caer. Las flores se tiñen de rojo de fuera hacia dentro.
4. **El rosetón-ojo (28–38 s).** En el centro de la catedral se abre un rosetón enorme. Cada vidriera es un ojo que se abre. En el centro, un iris rojo con una pupila que late. Aparecen tentáculos finos alrededor del rosetón, como un halo divino y monstruoso a la vez.
5. **Lucidez (38–45 s).** El cazador se disuelve en sangre y sube al ojo. Todo se apaga menos el iris, que se encoge hasta ser **una sola gota** que cae en la oscuridad: la misma gota del principio, y la animación vuelve a empezar.

El XVI Amanecer queda como respiro justo antes, ahora con el anciano dormido en su silla de ruedas.

## Cómo se hacen los modelos

1. Imagen de concepto propia con fal.ai (`fal-ai/nano-banana-2`): figura u objeto aislado, de frente, fondo gris liso. Se guardan en `generado/` (en el repositorio solo una copia `.jpg`; los `.png` y `.glb` grandes no se suben).
2. Imagen → modelo 3D con fal.ai (`fal-ai/trellis-2`).
3. Modelo → nube de puntos con `herramientas/glb2pts.py`: muestrea la superficie, pinta de frente con los colores de la imagen de concepto (así conserva ventanas encendidas, hebillas…), ajusta el brillo y saca las aristas marcadas del modelo simplificado, que se dibujan como líneas finas. El resultado va a `puntos/<nombre>.json` (los datos binarios en base64).
4. En la escena: `model('nombre',{pos,s,yaw,n,...})`. Cada escena declara `needs:[...]` y los modelos se cargan antes de que empiece.

`herramientas/falrun.py` envía un trabajo a fal, espera y descarga el resultado, y apunta cada encargo en `generado/fal_manifest.jsonl`.

Hechos (escena IV): cazador, cuatro casas góticas (260.000 puntos cada una), catedral (420.000), estatua encapuchada, farola, ataúd con cadenas y carruaje fúnebre.

Ciudad inmensa (escena IV, revisión): la calle es ahora un cañón de fachadas de 15–25 m con pasarelas de piedra que la cruzan muy arriba. Desemboca en una plaza con dos iglesias y una terraza con balaustrada y estatuas sobre un abismo. Desde ahí, un gran puente de arcos apuntados que se hunden en la niebla lleva hacia la ciudad: tres hileras de casas, torres y torres del reloj nacen del fondo del barranco a cada lado. Detrás, una colina de terrazas con cientos de edificios, agujas, calles iluminadas y humo de chimeneas sube hasta la catedral, con la luna a un lado. La cámara parte a ras de suelo mirando hacia arriba y termina sobre el hombro del cazador, diminuto en el puente. Modelos nuevos generados con fal a partir de texto: torre-casa gótica estrecha, torre del reloj e iglesia de muchas agujas (300.000–350.000 puntos).

Ciudad vertical (escena IV, segunda revisión): las fachadas de la calle suben ahora 25–36 m y mezclan casas victorianas altas, casas con torreón, torres-casa y torres del reloj, con una segunda fila de torres de 40–52 m detrás; la calle es un cañón oscuro en el que solo se ve una franja de cielo. Se entra bajo un gran arco de piedra, con pasarelas a distintas alturas. En la calle hay carromatos, una carreta y ataúdes junto a las paredes; las farolas dan charcos de luz cálida sobre el empedrado mojado. Al final de la calle, ya en la plaza, arde una hoguera pequeña con una bestia crucificada en llamas, chispas y humo: un punto de fuego lejano, no el centro del plano. Una escalinata sube a una terraza superior con más casas, de modo que la ciudad tiene varios niveles. El cazador, diminuto, termina frente al fuego con la catedral y la luna al fondo. Modelos nuevos generados con fal a partir de texto: casa victoriana alta, casa con torreón, arco de calle, escalinata monumental y carromato (150.000–300.000 puntos).

Lo arcano (escena XI): el cazador, diminuto en una terraza con balaustrada y una farola, mira la catedral por encima de los tejados en una noche corriente. Hacia el segundo 5 el cielo se vuelve violeta, se abren ojos entre las nubes y, empezando por su corona de ojos, aparece una criatura colosal de ocho brazos agazapada sobre la catedral, con las manos aferradas a las torres de alrededor y la luna detrás de la cabeza como un halo. La cabeza y el torso respiran despacio, las manos quedan quietas. Luego la cámara deja atrás al cazador y vuela sobre la ciudad hacia ella. Modelo nuevo generado con fal a partir de texto: la criatura (diseño propio, 300.000 puntos).

Lo cósmico (escena XII, cuarta versión): la escena arranca a contraluz, desde fuera, con la boca de roca de la cueva como marco negro y el cazador cruzándola con su farol. Dentro, el suelo es un lago de sangre con destellos fríos, y niebla baja. Las paredes son riscos escarpados con lápidas, sarcófagos, cruces y muros en ruinas en sus salientes: dos bloques que generé con fal (nano-banana-2 y trellis-2) y que se repiten girados y a distintas escalas. Al fondo, bajo la única columna de luz que cae del techo, está la hija del cosmos, de frente hacia quien entra: la versión que me pasó Jorge, generada por él en fal a partir de sus propios dibujos. Para esta versión convertí a 3D su imagen más frontal, con las alas abiertas (380.000 puntos), de modo que se ve de frente y ancha: la flor de tubos de hueso por cabeza, el tentáculo anillado arqueado por encima y las alas de ramas que se mecen. Detrás de ella, sobre un montículo de roca con un estrado escalonado, un cáliz más pequeño recibe su propia luz desde arriba. La cámara entra tras el cazador, la bóveda se enciende y resulta ser un cielo, y hacia el segundo 15 estalla una lluvia de estrellas. Las capturas del juego que pasó Jorge solo sirvieron como referencia visual para componer la cueva en código; no se enviaron a fal.
Hechos (escena V): pira con bestia crucificada, bestia de la plaga en tres poses (huye a cuatro patas, retrocede cubriéndose, agazapada), vecinos de la turba en seis posturas (antorcha al frente, horca, hacha en alto, antorcha en alto y los dos originales); la luz sale solo del fuego (opción light de model()); reutiliza las cuatro casas teñidas por el fuego.
Hechos (escena VI): la arena subterránea (referencias 42–46): columna colosal con velas en la basa, muro gótico del fondo, montón de huesos, espada de hoja ancha verde-azulada grabada y altar; escalinata, muros tachonados y bóveda de crucería hechos con código. Luz: la hoja, las velas y un resplandor tenue desde arriba (model() acepta varias luces).
Hechos (escena VII): isla calcada del plano (referencias 48–52, coordenadas del plano convertidas a mundo): contorno irregular con acantilados estratificados; terraza alta con el taller y el árbol gigante detrás; escalinata curva de 18 peldaños con pretil y balaustres que baja al este hasta la Muñeca; pradera de flores y lápidas al norte (la parte más alta, inclinada hacia el este) con su muro y verja; ladera en bancales al suroeste con sendero escalonado, tumbas y farolas; sendero bajo en lazo al sureste alrededor de una terraza redonda (con estatua, árboles, seto de flores y escalera corta); escalera recta al este que sube a la pradera; talud con cementerio a la derecha de la escalinata; jardín circular al oeste. Cámara: vista aérea-lateral desde el sursureste que desciende hasta detrás del cazador, con la luna junto al taller.
Hechos (escena VIII): el primer cazador (modelo propio generado con fal a partir de texto: chistera, máscara, capa en jirones, brazos vendados, guadaña de hoja oxidada; 420.000 puntos) a media ladera, recortado contra una luna enorme. La ladera es empinada y cóncava (se ve entera desde abajo) y está llena de flores blancas, con un sendero de losas, muros de piedra seca rotos en bancales, unas 36 lápidas talladas en grupos con velas, tres lápidas modelo, una estatua orante, una verja rota en el flanco, rocas, helechos, matorrales y pétalos caídos. En la cima, el árbol gigante con raíces enormes que bajan por la cuesta y, casi pegado a él, el taller ardiendo (llamas en tejados y ventanas, brasas, columna de humo de puntos oscuros). Entre ambos, la silla de ruedas vacía (modelo propio generado con fal) en un claro. Luz: luna a contraluz, relleno frío y el fuego. Cámara baja que sube por el sendero; el anciano aparece poco a poco.
Hechos (escena IX): la sala de la torre (referencias 21–23): reloj-rosetón gigante de 14 ojos grandes, 10 medianos y 14 pequeños con tracería de bandas entrelazadas, placa tallada, marcas horarias, cubo de engranajes y dos agujas en forma de hoja que giran; rayos de luz y polvo que caen hacia la sala. Tarima con escalinata de ocho peldaños y barandillas torneadas, salón de madera con puertas y ventanas en arco, bóveda de cerchas curvas, cadenas, tablas rotas, muebles con velas a lo largo de los muros y filas de candelabros de hierro. En lo alto de la escalinata, la cazadora en su trono tallado (modelo propio generado con fal a partir de texto: tricornio con pluma, máscara, chorrera de encaje, abrigo con esclavina, piernas cruzadas y espada en el regazo; 420.000 puntos). La cámara avanza desde el fondo del salón hasta encuadrarla con el reloj detrás. Retoque: mesita redonda con copa y carta lacrada junto al trono; minutero que avanza a golpes de tic y engranaje central girando; muros con sitiales tallados (doseles con celosía, pináculos y velas), columnas en haz, galería con balaustrada y ventanales ciegos con tracería; rejillas de hierro en el suelo, papeles, libros, sangre y lirios al pie del reloj.
Hechos (escena X): la Reina (modelo propio generado con fal a partir de texto: velo largo, diadema, gorguera, vestido de volantes manchado de sangre, rosas y cadenas; 450.000 puntos) sobre un estrado circular de dos gradas en una sala gótica en ruinas. Al fondo, tres arcos abiertos con tracería y balaustrada calada; detrás, la luna (queda tras su cabeza al final), nubes, bruma y agujas lejanas. Muros con arquería, triforio y ventanales con rosetas, columnas en haz, bóveda de crucería en parte hundida con haces de luz y hojas que caen, losas gastadas, hojas secas, escombros, un tambor de columna caído, grupos de velas, haces de luna por los arcos, charco de sangre que baja por las gradas, gotas y un vaho rojo que sube.

Versión con historia (escena X, 24 s): la Reina está de espaldas, mirando la luna por el arco central, y la cámara se acerca hasta un plano por encima de su hombro. (1) La luna, pálida al principio, se tiñe de naranja y rojo, desciende y crece en el arco; la sala y la niebla se vuelven rojizas. (2) Lo informe del Grande: rayos que convergen en su vientre, un remolino de bruma y un latido que brilla en ella. (3) El latido se frena y se apaga; la sangre brota del vestido, sube desde el bajo y forma un charco que baja por las gradas. (4) Mergo: motas pálidas suben de la sangre, un hilo rojo la une a un niño envuelto que flota un instante delante de la luna, y después todo se disuelve hacia ella. Detrás, una cuna mecedora vacía (modelo propio generado con fal a partir de texto: cuna gótica con capota y mantilla de encaje; 220.000 puntos) se mece sola.

## Pendiente para más adelante

- Sonido (el código base ya está, apagado).
- Frases en pantalla, por ejemplo «Teme a la vieja sangre». Se pueden ver ya en pruebas con `?texto`.
- Firma.
