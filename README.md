# San Francisco Rush 2049 on Xbox — a UWP port

How to take [San Francisco Rush 2049: Recompiled](https://github.com/n64hub/rush-2049-recomp) v0.1.46, which turns the Nintendo 64 game into a program
for the PC, and run it **on an Xbox Series X or Series S in Developer Mode**.

*(Español: [README.es.md](README.es.md))*

It is not an emulator. It is its authors' own program, built for the console, and it runs at 60 FPS.

**You need your own ROM of the game**, the US one. There is none here, and nothing about where to get it. It is *San Francisco Rush 2049*, from 2000,
and not *Rush 2: Extreme Racing USA*, from 1998, which is another game.

**To build it and install it: [docs/INSTALL.md](docs/INSTALL.md)**, from an empty folder to the game on the console.

## Which console it was tested on

**On an Xbox Series X and on an Xbox Series S**, both in Developer Mode, and it has been played on both with a controller: on the Series X, the six
tracks of Circuit from beginning to end and the Stunt arena. That was with a package from before this recipe. The one it makes now has run on both
too, driven from a PC, and it goes well: what is tested with it, and what is not, is in
[how it was checked](docs/HOW-IT-WORKS.md#how-it-was-checked).

If you play it, [say here how it went](https://github.com/jajdp/rush2049-xbox/issues).

## What is here

| | |
|---|---|
| `tools/` | Four scripts that go from an empty folder to a signed package: they download, find your ROM, build and package, with everything at the exact version this was tested with. And the ones they use |
| `patches/` | What changes in the game and in its libraries, one patch for each. Every patch starts by saying what it does and whose it is |
| `src/` | The entry point for the console |
| `package/` | The manifest. There is nothing to edit |
| `docs/` | [The step by step](docs/INSTALL.md), [how it works](docs/HOW-IT-WORKS.md), [the exact versions](docs/DEPENDENCIES.md) and [the package's images](docs/ASSETS.md), in English and in Spanish |

## What is **not** here

No ROM, nothing taken out of one, no built program, no package, no artwork, no signing certificate, and none of the libraries that go in the package:
the scripts bring them from where their authors publish them. See [`NOTICE.md`](NOTICE.md).

## What you need first

| | |
|---|---|
| A PC | With Windows 10 or 11, Git, Python 3 and Visual Studio 2022. [INSTALL.md](docs/INSTALL.md) says which parts of it |
| Your ROM | *San Francisco Rush 2049*, the US one. The scripts tell it by what is in it |
| An Xbox | Series X or Series S, in Developer Mode |

## What had to be solved

This is what took the time. The recipe already takes care of all of it:

| | Symptom | Fix |
|---|---|---|
| 1 | The console only opens UWP apps, and the game is a Windows program | It is built as libraries, and an entry point of our own opens it, with SDL2 and Direct3D 12 |
| 2 | It closes before it has a window: `SDL not built with haptic (force feedback) support` | The console's SDL2 is built without haptics, and asking for them fails everything asked for with them, controllers included. They are not asked for |
| 3 | The game looks for the ROM in a folder that nobody can reach | Everything of yours goes to `LocalState`, which the console's portal shows |
| 4 | **Load ROM** and nothing else, with the ROM in its place | The game looks for one name only, `rush2049.n64.us.z64`, and says nothing if it is another. The recipe leaves your ROM with that one |
| 5 | It closes after 4 seconds if the letters or the title are made bigger, and both come on | RT64 asked the system for the real path of the folder where they are, and the console does not give it. [It gets it from the text of the path](docs/HOW-IT-WORKS.md#the-letters-and-the-title-made-bigger) |
| 6 | It closes after 21 seconds with the antialiasing and the TV's resolution on at once; and it leaves specks and dashes at the seams | With the changes to RT64 that go in here it does not close, and [the points of each pixel](docs/HOW-IT-WORKS.md#the-antialiasing) are where the console does look |
| 7 | A flat gray band over the stands of the Stunt arena, when jumping very high | It came out with the whole track drawn at once. The game comes with [the scenery the Nintendo 64 drew](docs/HOW-IT-WORKS.md#the-scenery) |
| 8 | There is no way to see why it fails, nor to try it without somebody at the controller | It leaves what it does in text files, and it reads others: [switches for testing](docs/HOW-IT-WORKS.md#switches-for-testing) |
| 9 | The package does not fit, though there is room | The first installation goes through a small part of the console. A minimal package goes in first, and the real one after it, as an update |

[HOW-IT-WORKS.md](docs/HOW-IT-WORKS.md) has the detail.

## The version of the game

It is **v0.1.46**, from 2026-11-01, the one that has been played on the consoles. Its authors publish new ones often —they were at v0.1.83 on
2026-12-30—, and this recipe does not follow them: the changes in `patches/` are written over v0.1.46. [What they have done since
then](https://github.com/n64hub/rush-2049-recomp/releases) is not here.

## Credits and license

**Almost nothing of what makes this work is ours.** This repository is a recipe that puts together other people's work; without any one of these
pieces there would be no port.

| What it does | Who made it | License |
|---|---|---|
| **[San Francisco Rush 2049: Recompiled](https://github.com/n64hub/rush-2049-recomp)** and **[N64Recomp-browser](https://github.com/n64hub/N64Recomp-browser)** — the game, and the changes it needs in the libraries below | **n64hub**: AmazingAlek, Fridolin86, IZIDIOZZ and contributors, with Claude | GPL-3.0 |
| **What it takes for the console**: [uwp-dep](https://github.com/worleydl/uwp-dep), with SDL2 and the rest already built, and their own versions of [RT64](https://github.com/worleydl/rt64-dev), [plume](https://github.com/worleydl/plume-uwp), [N64ModernRuntime](https://github.com/worleydl/N64ModernRuntime-dev) and [RecompFrontend](https://github.com/worleydl/RecompFrontend-dev), where nearly all that our patches change in them comes from | **Daniel Worley** | that of each project; libuwp's is zlib |
| **[N64Recomp](https://github.com/N64Recomp/N64Recomp)** — turns a ROM's code into C | **Wiseguy** and contributors | MIT |
| **[N64ModernRuntime](https://github.com/N64Recomp/N64ModernRuntime)** and **[RecompFrontend](https://github.com/N64Recomp/RecompFrontend)** — they stand in for the N64's own system, and bring the menus and the controllers | **Wiseguy** and contributors | GPL-3.0 |
| **[RT64](https://github.com/rt64/rt64)** and **[plume](https://github.com/renderbag/plume)** — they draw | **Dario** and contributors | MIT |
| **[mupen64plus-rsp-hle](https://github.com/mupen64plus/mupen64plus-rsp-hle)** — where the part that mixes the game's sound comes from | **Bobby Smiles** and the **Mupen64Plus** project | GPL-2.0 or later |
| **[RmlUi](https://github.com/mikke89/RmlUi)**, **[LunaSVG](https://github.com/sammycage/lunasvg)** and **[FreeType](https://freetype.org)** — the pages, the drawings and the letters of the menus | the **RmlUi team**; **Samuel Ugochukwu**; the **FreeType project** | MIT; MIT; FTL |
| **[SDL](https://github.com/libsdl-org/SDL)** — controllers, sound and window | **Sam Lantinga** and the SDL contributors | zlib |
| **[Inter](https://rsms.me/inter/)** and **[PromptFont](https://shinmera.com/promptfont/)** — the letters of the menus, and the pictures of the buttons | **Rasmus Andersson** and the Inter project; **Yukari “Shinmera” Hafner** | OFL |
| **[Zig](https://ziglang.org)** — it brings the clang that compiles for the N64. It does not go in the package | the **Zig Software Foundation**, and the LLVM contributors | MIT, and LLVM's |

**The entry point for the console, the scripts and this documentation** are by **Recompilaciones**, under the same license as the game, the
[GPL-3.0](LICENSE).

None of these people made this version for the Xbox. If something fails on the console, [say it here](https://github.com/jajdp/rush2049-xbox/issues),
and not to them.

*San Francisco Rush 2049* is © Atari Games / Midway. This project is not affiliated with them, nor with Microsoft, nor with the authors of the
projects above, and it distributes nothing that belongs to them: see [`NOTICE.md`](NOTICE.md). Rights holders can write to **jajdpmail@gmail.com**.
