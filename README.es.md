# San Francisco Rush 2049 en Xbox — un port UWP

Cómo coger [San Francisco Rush 2049: Recompiled](https://github.com/n64hub/rush-2049-recomp) v0.1.46, que convierte el juego de la Nintendo 64 en un
programa para PC, y ejecutarlo **en una Xbox Series X o Series S en modo desarrollador**.

*(English: [README.md](README.md))*

No es un emulador. Es el programa de sus autores, compilado para la consola, y va a 60 FPS.

**Hace falta tu ROM del juego**, la de Estados Unidos. Aquí no hay ninguna, ni se dice de dónde sacarla. Es *San Francisco Rush 2049*, del 2000, y no
*Rush 2: Extreme Racing USA*, de 1998, que es otro juego.

**Para compilarlo e instalarlo: [docs/INSTALL.es.md](docs/INSTALL.es.md)**, de una carpeta vacía al juego en la consola.

## En qué consola se probó

**En una Xbox Series X y en una Xbox Series S**, las dos en modo desarrollador, y en las dos se ha jugado con un mando: en la Series X, las seis
pistas de Circuit de principio a fin y el estadio de Stunt. Eso fue con un paquete anterior a esta receta. El que sale ahora también ha corrido en las
dos, manejado desde un PC, y va bien: lo que está probado con él, y lo que no, en [cómo se verificó](docs/HOW-IT-WORKS.es.md#cómo-se-verificó).

Si lo juegas, [di aquí cómo te ha ido](https://github.com/jajdp/rush2049-xbox/issues).

## Qué hay aquí

| | |
|---|---|
| `tools/` | Cuatro guiones que van de una carpeta vacía a un paquete firmado: descargan, buscan tu ROM, compilan y empaquetan, con todo en la versión exacta con la que esto se probó. Y los que usan ellos |
| `patches/` | Lo que cambia en el juego y en sus bibliotecas, un parche para cada una. Cada parche empieza diciendo qué hace y de quién es |
| `src/` | La entrada para la consola |
| `package/` | El manifiesto. No hay nada que editar |
| `docs/` | [El paso a paso](docs/INSTALL.es.md), [cómo funciona](docs/HOW-IT-WORKS.es.md), [las versiones exactas](docs/DEPENDENCIES.es.md) y [las imágenes del paquete](docs/ASSETS.es.md), en inglés y en español |

## Qué **no** hay aquí

Ni ROM, ni nada sacado de una, ni programa compilado, ni paquete, ni arte, ni certificado de firma, ni ninguna de las bibliotecas que van en el
paquete: los guiones las traen de donde las publican sus autores. Mira [`NOTICE.es.md`](NOTICE.es.md).

## Lo que hace falta antes

| | |
|---|---|
| Un PC | Con Windows 10 u 11, Git, Python 3 y Visual Studio 2022. [INSTALL.es.md](docs/INSTALL.es.md) dice qué partes de él |
| Tu ROM | *San Francisco Rush 2049*, la de Estados Unidos. Los guiones la reconocen por su contenido |
| Una Xbox | Series X o Series S, en modo desarrollador |

## Lo que hubo que resolver

Esto es lo que costó tiempo. La receta ya se ocupa de todo:

| | Síntoma | Arreglo |
|---|---|---|
| 1 | La consola solo abre aplicaciones UWP, y el juego es un programa de Windows | Se compila como bibliotecas, y una entrada propia lo abre, con SDL2 y Direct3D 12 |
| 2 | Se cierra antes de tener ventana: `SDL not built with haptic (force feedback) support` | El SDL2 de la consola viene sin la parte de vibración (*haptic*), y al pedírsela falla todo lo que se le pide a la vez, también los mandos. No se le pide |
| 3 | El juego busca la ROM en una carpeta a la que nadie puede llegar | Todo lo tuyo va a `LocalState`, que enseña el portal de la consola |
| 4 | **Load ROM** y nada más, con la ROM en su sitio | El juego busca un solo nombre, `rush2049.n64.us.z64`, y si es otro no dice nada. La receta deja tu ROM con ese |
| 5 | Se cierra a los 4 segundos si se agrandan las letras o el título, y las dos cosas vienen puestas | RT64 le pedía al sistema la ruta real de la carpeta donde están, y la consola no la da. [La saca del texto de la ruta](docs/HOW-IT-WORKS.es.md#las-letras-y-el-título-agrandados) |
| 6 | Se cierra a los 21 segundos con el suavizado y la resolución de la tele a la vez; y deja motas y rayitas en las juntas | Con los cambios de RT64 que van aquí no se cierra, y [los puntos de cada píxel](docs/HOW-IT-WORKS.es.md#el-suavizado-de-bordes) están donde la consola sí mira |
| 7 | Una banda gris lisa sobre la grada del estadio de Stunt, al saltar muy alto | Salía con la pista entera dibujada de una vez. El juego viene con [el decorado que dibujaba la Nintendo 64](docs/HOW-IT-WORKS.es.md#el-decorado) |
| 8 | No hay forma de ver por qué falla, ni de probarlo sin alguien al mando | Deja escrito lo que hace en archivos de texto, y lee otros: [interruptores para hacer pruebas](docs/HOW-IT-WORKS.es.md#interruptores-para-hacer-pruebas) |
| 9 | El paquete no cabe, aunque hay sitio | La primera instalación pasa por una zona pequeña de la consola. Entra primero un paquete mínimo, y el de verdad después, como actualización |

[HOW-IT-WORKS.es.md](docs/HOW-IT-WORKS.es.md) tiene el detalle.

## La versión del juego

Es la **v0.1.46**, del 2026-11-01, la que se ha jugado en las consolas. Sus autores publican versiones nuevas a menudo —el 2026-12-30 iban por la
v0.1.83—, y esta receta no las sigue: los cambios de `patches/` están escritos sobre la v0.1.46. [Lo que han hecho desde
entonces](https://github.com/n64hub/rush-2049-recomp/releases) no está aquí.

## Créditos y licencia

**Casi nada de lo que hace que esto funcione es nuestro.** Este repositorio es una receta que junta el trabajo de otras personas; sin cualquiera de
estas piezas no habría port.

| Qué hace | Quién lo hizo | Licencia |
|---|---|---|
| **[San Francisco Rush 2049: Recompiled](https://github.com/n64hub/rush-2049-recomp)** y **[N64Recomp-browser](https://github.com/n64hub/N64Recomp-browser)** — el juego, y los cambios que necesita en las bibliotecas de abajo | **n64hub**: AmazingAlek, Fridolin86, IZIDIOZZ y quienes han colaborado, con Claude | GPL-3.0 |
| **Lo que hace falta para la consola**: [uwp-dep](https://github.com/worleydl/uwp-dep), con SDL2 y lo demás ya compilado, y sus versiones de [RT64](https://github.com/worleydl/rt64-dev), [plume](https://github.com/worleydl/plume-uwp), [N64ModernRuntime](https://github.com/worleydl/N64ModernRuntime-dev) y [RecompFrontend](https://github.com/worleydl/RecompFrontend-dev), de donde sale casi todo lo que cambian nuestros parches en ellas | **Daniel Worley** | la de cada proyecto; la de libuwp, zlib |
| **[N64Recomp](https://github.com/N64Recomp/N64Recomp)** — pasa a C el código de una ROM | **Wiseguy** y quienes han colaborado | MIT |
| **[N64ModernRuntime](https://github.com/N64Recomp/N64ModernRuntime)** y **[RecompFrontend](https://github.com/N64Recomp/RecompFrontend)** — hacen de sistema de la N64, y ponen los menús y los mandos | **Wiseguy** y quienes han colaborado | GPL-3.0 |
| **[RT64](https://github.com/rt64/rt64)** y **[plume](https://github.com/renderbag/plume)** — dibujan | **Dario** y quienes han colaborado | MIT |
| **[mupen64plus-rsp-hle](https://github.com/mupen64plus/mupen64plus-rsp-hle)** — de donde sale la parte que mezcla el sonido del juego | **Bobby Smiles** y el proyecto **Mupen64Plus** | GPL-2.0 o posterior |
| **[RmlUi](https://github.com/mikke89/RmlUi)**, **[LunaSVG](https://github.com/sammycage/lunasvg)** y **[FreeType](https://freetype.org)** — las páginas, los dibujos y las letras de los menús | el **equipo de RmlUi**; **Samuel Ugochukwu**; el **proyecto FreeType** | MIT; MIT; FTL |
| **[SDL](https://github.com/libsdl-org/SDL)** — mandos, sonido y ventana | **Sam Lantinga** y los colaboradores de SDL | zlib |
| **[Inter](https://rsms.me/inter/)** y **[PromptFont](https://shinmera.com/promptfont/)** — la letra de los menús, y los dibujos de los botones | **Rasmus Andersson** y el proyecto Inter; **Yukari «Shinmera» Hafner** | OFL |
| **[Zig](https://ziglang.org)** — trae el clang que compila para la N64. No va en el paquete | la **Zig Software Foundation**, y los colaboradores de LLVM | MIT, y la de LLVM |

**La entrada para la consola, los guiones y esta documentación** son de **Recompilaciones**, bajo la misma licencia que el juego, la
[GPL-3.0](LICENSE).

Ninguna de estas personas hizo esta versión para la Xbox. Si algo falla en la consola, [dilo aquí](https://github.com/jajdp/rush2049-xbox/issues), y
no a ellas.

*San Francisco Rush 2049* es © Atari Games / Midway. Este proyecto no está afiliado con ellos, ni con Microsoft, ni con los autores de los proyectos
de arriba, y no distribuye nada que les pertenezca: mira [`NOTICE.es.md`](NOTICE.es.md). Los titulares de derechos pueden escribir a
**jajdpmail@gmail.com**.
