# Dependencies

*(Español: [DEPENDENCIES.es.md](DEPENDENCIES.es.md))*

## What the scripts bring, and in which version

`preparar.ps1` brings the game and its libraries at those exact commits, and checks Zig by its SHA-256.

| | Version |
|---|---|
| [San Francisco Rush 2049: Recompiled](https://github.com/n64hub/rush-2049-recomp), the game | v0.1.46, commit `fddeef87`. GPL-3.0 |
| Its libraries, at the commits the game itself names | [RT64](https://github.com/rt64/rt64) `5473732a`, which brings [plume](https://github.com/renderbag/plume) `d890ac89` · [N64ModernRuntime](https://github.com/N64Recomp/N64ModernRuntime) `cdf5abbd`, which brings [N64Recomp](https://github.com/N64Recomp/N64Recomp) `81213c18` · [RecompFrontend](https://github.com/N64Recomp/RecompFrontend) `b2c5c18d` |
| The changes those libraries need for the game, which it puts on them itself | 24 patches: 6 from [N64Recomp-browser](https://github.com/n64hub/N64Recomp-browser) `14241d90`, made for its version for the browser, and 18 that the game has in `runtime-patches`. The one for the PC has them too |
| SDL2 2.28.5, dxcompiler, FreeType and libuwp, already built for the console | From [worleydl/uwp-dep](https://github.com/worleydl/uwp-dep), branch `rt64`, commit `ac41fe92`. Each with its license, in its `lic` folder; `dxil.dll` is Microsoft's, on Microsoft's terms |
| [Zig](https://ziglang.org), for the clang inside it. It does not go in the package | 0.14.1, with clang 19.1.7. SHA-256 `554f5378228923ffd558eac35e21af020c73789d87afeabf4bfd16f2e6feed2c` |

**With another version of the game**, what may not fit is `patches/`. Nobody has tried it here. Its authors publish new ones often, and this
recipe stays on v0.1.46.

## What you bring

| | |
|---|---|
| Your ROM | *San Francisco Rush 2049*, the US one, 12 MB. SHA-1 `3f99351d7bb61656614bdb2aa1a90cfe55d1922c` |
| Visual Studio 2022 | With **Desktop development with C++**, **C++ Clang Compiler for Windows** and **Universal Windows Platform tools**. The compiler, CMake and Ninja, the console's libraries, and `makeappx` and `signtool` come from there |
| Git | Any recent version |
| Python | 3.10 or newer. Nothing is installed into it |
| PowerShell | The **5.1** that comes with Windows. The commands have `-ExecutionPolicy Bypass` because a fresh Windows does not run scripts |
| An Xbox | Series X or Series S, in **Developer Mode**, with a profile signed in |
