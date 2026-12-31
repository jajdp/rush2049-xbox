# Cómo funciona

*(English: [HOW-IT-WORKS.md](HOW-IT-WORKS.md))*

## El camino, guion por guion

| Guion | Qué hace |
|---|---|
| `preparar.ps1` | Trae el código del juego y el de sus bibliotecas, cada uno en su commit, y les pone los parches: primero los 24 que trae para ellas el propio juego y después los de `patches/`. Baja también lo que ya viene compilado para la consola, y Zig |
| `roms.ps1` | Reconoce tu ROM por su contenido y la deja con el nombre que busca el juego |
| `compilar.ps1` | Pasa a C el código de la ROM y compila (`construir.py`): primero el juego y sus bibliotecas, y después el programa de la consola, con la entrada de `src/main.cpp` |
| `empaquetar.ps1` | Junta el programa, las bibliotecas y los menús, con el nombre de tu certificado y la versión en el manifiesto; dibuja las imágenes que falten (`imagenes.ps1`), y empaqueta y firma. La ROM no va dentro |

Lo que comparten está en `comun.ps1`: dónde va cada cosa, cómo se encuentran Visual Studio y Python, y cómo deja cada paso su registro.

## Las piezas

Una **recompilación** pasa a C el código máquina de una ROM, función por función, y lo compila como cualquier otro programa. Las pistas, los dibujos y
los sonidos se siguen leyendo de la ROM mientras se juega.

Por eso hace falta dos veces: en el PC, para compilar, y en la consola, para jugar.

| Pieza | Qué hace |
|---|---|
| **N64Recomp** | Pasa a C el código de la ROM |
| **N64ModernRuntime** | Hace lo que hacía el sistema de la N64: hilos, tiempos y sonido |
| **La mezcla del sonido**, que viene de mupen64plus-rsp-hle | Hace lo que en la N64 hacía su segundo procesador con la música y los efectos |
| **RT64**, con **plume** | Dibuja lo que la ROM manda dibujar, con Direct3D 12 |
| **RecompFrontend**, con **RmlUi** | Los menús, los ajustes y los mandos |
| **SDL2** y **libuwp** | La ventana, el mando y el sonido de la consola |

Lo demás es lo que un programa de Windows da por hecho y la consola no hace:

| El juego espera | En la consola | Qué se hace |
|---|---|---|
| Que el `main()` sea suyo | Es del sistema | El suyo cambia de nombre, y se le llama desde `src/main.cpp` |
| Leer y escribir al lado del programa | Esa carpeta es de solo lectura, y la otra que usaría no se ve desde fuera | La ROM, los ajustes y las partidas van a `LocalState`, que enseña el portal |
| Elegir la ROM con la ventana de archivos de Windows | No la hay | El selector de la consola, y la ROM elegida se copia a `LocalState` |
| Encender SDL2 de una vez | La de la consola viene sin la parte de vibración (*haptic*), y al pedírsela no enciende nada: el juego se cerraba con `SDL not built with haptic (force feedback) support` | Sus partes, una a una, y esa no |
| 4 GB de direcciones para la memoria de la N64 | Es casi toda la que tiene un juego | 512 MB, que sobran |
| Que a nadie le importe si espera | El sistema da por colgado al programa que no atiende sus avisos | Los atiende mientras espera |
| Que se vea lo que escribe | No hay dónde | Va a archivos: [Lo que deja en la consola](#lo-que-deja-en-la-consola) |

El juego entra como bibliotecas compiladas para un Windows corriente, con una macro, `_UWP`, que activa los cambios para la consola. Solo
`src/main.cpp` y el último paso, el enlazado, se hacen con lo que la consola admite, y ahí se nota si falta algo.

## Las partidas, delante

Este juego guarda en el *Controller Pak*, el cartucho que se ponía en el mando, y las diez funciones de N64ModernRuntime que lo manejan contestan
siempre que no hay ninguno. Los autores del juego las escribieron de verdad, con los mismos nombres. En el PC ganan las suyas porque van en el
programa. Aquí todo son bibliotecas, y de dos funciones que se llaman igual el enlazador toma la primera que encuentra: podrían entrar las otras sin
que nada lo dijera, y el juego abriría y no guardaría nunca.

Por eso las del juego van las primeras, y al acabar `construir.py` mira en el mapa del enlazador que esas diez sean las suyas. Si falta una, se para.

## Las letras y el título, agrandados

De fábrica, el juego agranda las letras de sus menús y el dibujo del título. Los saca de tu ROM la primera vez que los ve, los deja como imágenes en
dos carpetas de `LocalState` y RT64 los toma de ahí, como un paquete de texturas.

En la consola eso cerraba el juego a los 4 segundos. Para saber cómo se llama cada archivo dentro de su carpeta, RT64 le pedía al sistema la ruta real
de los dos, y el sistema no se la da a una aplicación: contesta con un error, y ahí se acababa todo. Ahora la saca del texto de las rutas, que ya la
dice.

## El decorado

En el PC, el juego dibuja de fábrica la pista entera, estés donde estés: es **Scenery Culling** en **Off**. Aquí viene en **Original**, que deja fuera
lo que dejaba la Nintendo 64. Es el que se ha jugado durante horas en las dos consolas.

Con un paquete anterior a esta receta, **Off** daba una banda gris lisa, de unos 30 puntos de alto, sobre la grada del estadio de Stunt al saltar muy
alto: algo dibujado sin su textura. Con el que sale ahora se volvió a mirar ese mismo salto foto a foto, con el mod de los trucos y sin él, y la banda
no salió. Pero fue solo ese salto.

**Reduced** está entre los dos: dibuja también lo que se ve desde los tramos de pista de alrededor, y así aparece menos decorado de golpe al avanzar.
También se probó: dos minutos y medio de demostración, a 59,2 imágenes por segundo de media, y ese mismo salto, sin banda.

Con el paquete que sale ahora, nadie ha jugado todavía con **Off** ni con **Reduced**. Si quieres ver más lejos, se cambia en **Settings** →
**Graphics**.

## Los sombreadores

RT64 dibuja cada cosa nueva con un sombreador que sirve para todo, mientras compila uno a medida en otro hilo. En la consola hubo que cambiar tres
cosas:

- **El que sirve para todo no pasaba por el compilador de la consola.** Daniel Worley lo reescribió para su versión de RT64, y aquí se usa la suya.
- **Superficies en negro.** Ese sombreador descarta las caras de los triángulos que no se ven, y en la consola el dato que lo dice, `SV_IsFrontFace`,
  llega al revés: descartaba justo las que se ven. Ahora no descarta ninguna. Se vio en otro juego con este mismo dibujante.
- **Una escena podía parar el juego 200 segundos.** Una textura con varios tamaños (*mipmap*) que se repiten de distinta manera pide un sombreador con
  todos los casos, y ese tarda minutos en compilar. También se vio en otro juego. En la consola se toma la manera del primer tamaño para todos, y
  basta con el normal, que tarda 0,3 s. Solo cambia cómo se repiten los tamaños más pequeños.

## El suavizado de bordes

Para suavizar los bordes, RT64 mira dos puntos de cada píxel, y elige él dónde: los dos hacia abajo y a la derecha del centro, a 2/16 y a 6/16 de
píxel, para que los dibujos planos de la N64 caigan en su sitio. La consola acepta que se elijan, pero, por lo que se midió, al repartir los
triángulos por la pantalla solo mira hasta donde llega su patrón de siempre, que son 4/16. Si de un trozo de la pantalla un triángulo solo tapaba el
segundo punto, ese punto se quedaba sin pintar: motas y rayitas en las juntas.

Los dos puntos van ahora a 0/16 y a 4/16, con la misma distancia entre ellos. Se midió en otro juego con este mismo dibujante, en una Xbox Series X:
con el suavizado puesto, los puntitos sueltos de cada foto bajaron de 384 a 47, los mismos que sin suavizado. En este juego no se ha medido así.

Lo que se comprobó aquí es que **el suavizado y la resolución de la tele pueden ir juntos**. Con un paquete anterior a esta receta, la pareja cerraba
el juego a los 21 segundos, leyendo de una dirección que no existe. Con los cambios de RT64 que van aquí ha corrido cinco minutos seguidos, y una
carrera entera. Cuál de esos cambios lo arregla, no se ha mirado.

## Cómo corre

Medido el 2026-12-30 a 1920×1080, con todo lo que trae puesto de fábrica:

| | Series X, demostración | Series S, demostración | Series S, una carrera |
|---|---|---|---|
| Imágenes por segundo, cada diez segundos | 37,0 en los diez primeros y 58,4 en los diez siguientes, mientras prepara los sombreadores y las letras; después, de 59,2 a 60,1 | 26,7 en los diez primeros y 55,2 en los diez siguientes; después, de 57,7 a 60,0 | de 59,6 a 60,0 |
| La imagen que más tardó | 296 ms al arrancar; pasados 20 segundos, 114 ms | 519 ms al arrancar; pasados 20 segundos, 230 ms | 163 ms al cargarla; corriendo, 53 ms |
| Memoria, como mucho, de los 5 GB que da la consola | 1,3 GB | 1,4 GB | 1,4 GB |

La demostración es la que sale sola si nadie toca nada, cinco minutos seguidos. La carrera, *Single Race* contra la máquina, casi tres minutos
corriendo.

## Lo que deja en la consola

En `LocalState`, que enseña el **File explorer** del portal:

| | |
|---|---|
| `rush2049.n64.us.z64` | Tu ROM |
| `saves\controllerpak_1.mpk` | Tus partidas: los perfiles, los récords y los fantasmas. Una por jugador, del 1 al 4 |
| `general.json`, `graphics.json`, `sound.json` y `controls.json` | Los ajustes, a medida que se cambian |
| `hires_font\` y `hires_title\` | Las letras y el título, agrandados. Si se borran, el juego los hace otra vez |
| `mods\`, `mod_config\` y `mods.json` | Los mods, si pones alguno |
| `arranque.txt` | El arranque, paso a paso, y los cierres, con el sitio del código |
| `ritmo.txt` | Cada 10 segundos, a cuántas imágenes por segundo iba, cuánto tardó la más larga y cuánta memoria usaba |
| `rush2049.log` | Lo que escribe el juego para quien lo programa |

De los tres últimos está también el de la vez anterior: `arranque-anterior.txt`, `ritmo-anterior.txt` y `rush2049.old.log`. Los sitios que salgan en
`arranque.txt` (`Rush2049.exe+0x…`) se buscan en `compilado\Rush2049.map`.

## Interruptores para hacer pruebas

Tres archivos de texto en `LocalState`. Sin ellos, todo está como debe:

- `argumentos.txt`, con una opción del juego en cada renglón. `--boot` entra directo en la ROM, sin la página de **Start Game**. Las demás están en la
  [página de su proyecto](https://github.com/n64hub/rush-2049-recomp/blob/v0.1.46/docs/building.md#developer-flags); con `--input` se le puede dar una
  carrera entera, botón por botón.
- `entorno.txt`, con variables, una por renglón, como `NOMBRE=valor`.
- `fps.txt`, vacío: el contador de imágenes por segundo sale desde el principio. Con un teclado, también lo pone y lo quita **F3**.

## Cómo se verificó

**La receta.** Se siguió la guía desde una carpeta vacía, con la PowerShell que trae Windows: tardó 13 minutos y 26 segundos, de los que algo más de
once se fueron en las descargas y los parches. El único paso que no se dio es el del certificado: se firmó con uno que ya había. El programa que salió
es el mismo que se había probado: en los mapas del enlazador, sus 58 146 símbolos están en el mismo sitio, y solo cambian los 18 textos que llevan
dentro la ruta de la carpeta.

**El paquete**, en una Xbox Series S. Entró con otro nombre, al lado del que ya se juega ahí, para no tocar sus partidas:

| Prueba | Detalle |
|---|---|
| Instalarlo | En una consola sin el juego: hasta que no se abre una vez no hay carpeta para la ROM, y subirla falla; abierto una vez, dice **Load ROM**; con la ROM en su sitio y abierto de nuevo, **Start Game** |
| Con la semilla antes | Entró, y el paquete encima de ella |
| Encima de otra versión | La ROM, los ajustes y las partidas se quedaron |
| Sin cerrarse | Cinco minutos de demostración, y casi tres de carrera, con todo lo que trae puesto. Cuatro más con **Scenery Culling** en **Off**, y dos y medio en **Reduced** |
| El salto del estadio de Stunt | Foto a foto, con **Original**, **Off** y **Reduced**, y con el mod de los trucos: ninguna banda gris |
| Rebobinar | En una carrera, el reloj volvió de 13,76 a 8,28 segundos |
| Guardar | Un jugador hecho en **CREATE PLAYER** seguía ahí después de que la consola cerrara el juego |
| Salir con el botón Xbox | Al volver a los diez minutos, en mitad de una carrera, siguió donde estaba. Al abrir otro juego, la consola lo cerró |
| La primera página y los ajustes | **Exit** cierra el juego, en **Controls** están los botones de la tabla de la guía, y el contador sale y se va con **F3** |
| El mod de los trucos | **CHEATS** sale en el menú principal, y los trucos cambian |
| Quitarlo | De la lista de la consola solo se fue este juego |

**El mismo paquete, en una Xbox Series X**, ese mismo día y también con otro nombre: instalado de cero, con la semilla antes; cinco minutos de
demostración; el salto del estadio de Stunt, sin la banda gris; y salir con el botón Xbox en mitad de una carrera: al volver a los 50 segundos siguió
donde estaba, y al abrir otro juego, la consola lo cerró.

El juego se manejó con teclas mandadas desde un PC, por el portal, y con su propio `--input`.

**Con un mando** se ha jugado a este port con paquetes anteriores a este: en una Series X, el 2026-11-05, las seis pistas de Circuit de principio a
fin; y en una Series S, en diciembre de 2026. Lo que cambia desde entonces es el suavizado, las letras y el título agrandados, el contador y cómo se
hace el paquete. El juego es la misma v0.1.46.

**Sin probar en la consola con este paquete:** un mando de verdad, el sonido oído por una persona, Ghost Race, Battle, la pantalla partida y elegir la
ROM a mano. Y en la Series X, ni rebobinar, ni guardar, ni el mod de los trucos, ni diez minutos fuera.
