# Dependencias

*(English: [DEPENDENCIES.md](DEPENDENCIES.md))*

## Lo que traen los guiones, y en qué versión

`preparar.ps1` trae el juego y sus bibliotecas en esos commits exactos, y comprueba Zig por su SHA-256.

| | Versión |
|---|---|
| [San Francisco Rush 2049: Recompiled](https://github.com/n64hub/rush-2049-recomp), el juego | v0.1.46, commit `fddeef87`. GPL-3.0 |
| Sus bibliotecas, en los commits que dice el propio juego | [RT64](https://github.com/rt64/rt64) `5473732a`, que trae [plume](https://github.com/renderbag/plume) `d890ac89` · [N64ModernRuntime](https://github.com/N64Recomp/N64ModernRuntime) `cdf5abbd`, que trae [N64Recomp](https://github.com/N64Recomp/N64Recomp) `81213c18` · [RecompFrontend](https://github.com/N64Recomp/RecompFrontend) `b2c5c18d` |
| Los cambios que el juego necesita en esas bibliotecas, y que les pone él mismo | 24 parches: 6 de [N64Recomp-browser](https://github.com/n64hub/N64Recomp-browser) `14241d90`, hechos para su versión para el navegador, y 18 que trae el juego en `runtime-patches`. La versión de PC los lleva también |
| SDL2 2.28.5, dxcompiler, FreeType y libuwp, ya compilados para la consola | De [worleydl/uwp-dep](https://github.com/worleydl/uwp-dep), rama `rt64`, commit `ac41fe92`. Cada uno con su licencia, en su carpeta `lic`; `dxil.dll` es de Microsoft, con las condiciones de Microsoft |
| [Zig](https://ziglang.org), por el clang que lleva dentro. No va en el paquete | 0.14.1, con clang 19.1.7. SHA-256 `554f5378228923ffd558eac35e21af020c73789d87afeabf4bfd16f2e6feed2c` |

**Con otra versión del juego**, lo que puede no encajar es `patches/`. Aquí nadie lo ha probado. Sus autores publican versiones nuevas a menudo,
y esta receta se queda en la v0.1.46.

## Lo que pones tú

| | |
|---|---|
| Tu ROM | *San Francisco Rush 2049*, la de Estados Unidos, de 12 MB. SHA-1 `3f99351d7bb61656614bdb2aa1a90cfe55d1922c` |
| Visual Studio 2022 | Con **Desktop development with C++**, **C++ Clang Compiler for Windows** y **Universal Windows Platform tools**. De ahí salen el compilador, CMake y Ninja, las bibliotecas de la consola, y `makeappx` y `signtool` |
| Git | Cualquier versión reciente |
| Python | 3.10 o más nuevo. No se le instala nada |
| PowerShell | La **5.1** que trae Windows. Las órdenes llevan `-ExecutionPolicy Bypass` porque un Windows recién puesto no ejecuta guiones |
| Una Xbox | Series X o Series S, en **modo desarrollador**, con un perfil iniciado |
