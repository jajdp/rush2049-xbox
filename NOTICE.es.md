# Aviso

*(English: [NOTICE.md](NOTICE.md))*

## Sin afiliación

Proyecto de aficionados, no oficial y sin ánimo de lucro. **No está afiliado, respaldado ni relacionado con** Atari Games, Midway, Nintendo, Microsoft
ni los autores de los proyectos en los que se apoya. *San Francisco Rush*, *Nintendo 64*, *Xbox* y los demás nombres y marcas son de sus
respectivos dueños. Aquí no se vende nada.

## Lo que este repositorio no distribuye

Ni ROM, ni nada sacado de una: ni su código pasado a C, ni sus dibujos, ni sus sonidos. Ni programa ni paquete compilados. Ni ninguna de las
bibliotecas que van en el paquete. Ni partidas guardadas. Ni imágenes para el paquete: las que se usan en las consolas llevan arte que no es
nuestro. Ni certificado de firma, ni la huella de ninguno. El `.gitignore` lo bloquea todo por extensión.

Los guiones descargan los demás proyectos de donde los publican sus autores, en tu PC, cuando los ejecutas. La ROM la pones tú, y nada de aquí la
busca en internet.

## Lo que sí contiene del trabajo de otras personas

Los parches necesitan las líneas de alrededor para encontrar su sitio, y algunas de las que añaden son esas mismas con un cambio:

| | Quitadas y alrededor | Añadidas | De quién es | Licencia |
|---|---|---|---|---|
| `patches/juego.patch` | 5 y 45, en 3 archivos | 26 | [San Francisco Rush 2049: Recompiled](https://github.com/n64hub/rush-2049-recomp), de n64hub. Lo añadido es nuestro | GPL-3.0 |
| `patches/N64ModernRuntime.patch` | 0 y 18, en 2 archivos | 12 | [N64ModernRuntime](https://github.com/N64Recomp/N64ModernRuntime). Lo añadido sigue la versión de Daniel Worley | GPL-3.0 |
| `patches/RecompFrontend.patch` | 0 y 64, en 3 archivos | 138 | [RecompFrontend](https://github.com/N64Recomp/RecompFrontend). Lo añadido sigue la versión de Daniel Worley, menos las imágenes por segundo, que son nuestras | GPL-3.0 |
| `patches/rt64.patch` | 43 y 232, en 11 archivos | 186 | [RT64](https://github.com/rt64/rt64). Casi todo lo añadido es de Daniel Worley; el parche dice qué cuatro cosas son nuestras | MIT |
| `patches/plume.patch` | 2 y 45, en 1 archivo | 27 | [plume](https://github.com/renderbag/plume). Lo añadido es de Daniel Worley | MIT |
| `tools/construir.py` | — | 2 | Las opciones con las que se compila lo que el juego ofrece a los mods, de su `Makefile` | GPL-3.0 |
| `LICENSE` | — | todas | El texto de la GPL-3.0, tal como lo publica la Free Software Foundation | — |

Lo demás es nuestro: `src/`, los guiones, el manifiesto y la documentación. Va bajo la misma licencia que el juego, la GPL-3.0.

La página de San Francisco Rush 2049: Recompiled dice que casi todo su código, su documentación y sus pruebas los escribieron agentes de IA (Claude),
dirigidos y probados por una persona. Lo dicen sus autores, y se repite aquí porque quien siga esta receta va a compilar ese código.

## El paquete que compilas es tuyo, y solo tuyo

Lleva dentro código del juego, sacado de tu ROM, y piezas de muchas otras personas, cada una con su licencia. No se lo pases a nadie: quien lo quiera
puede hacer el suyo con esta misma receta y su propia ROM.

## Retirada

Escribe a **jajdpmail@gmail.com** y se retira. Sin discusión y sin demora.
