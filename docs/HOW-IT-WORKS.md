# How it works

*(Español: [HOW-IT-WORKS.es.md](HOW-IT-WORKS.es.md))*

## The way, script by script

| Script | What it does |
|---|---|
| `preparar.ps1` | Brings the game's code and that of its libraries, each at its commit, and puts the patches on them: first the 24 the game itself brings for them and then those in `patches/`. It also downloads what already comes built for the console, and Zig |
| `roms.ps1` | Tells your ROM by what is in it and leaves it with the name the game looks for |
| `compilar.ps1` | Turns the ROM's code into C and compiles it (`construir.py`): first the game and its libraries, and then the program for the console, with the entry point in `src/main.cpp` |
| `empaquetar.ps1` | Puts together the program, the libraries and the menus, with your certificate's name and the version in the manifest; draws the images that are missing (`imagenes.ps1`), and packages and signs. The ROM does not go in |

What they share is in `comun.ps1`: where each thing goes, how Visual Studio and Python are found, and how each step leaves its log.

## The pieces

A **recompilation** turns the machine code of a ROM into C, function by function, and compiles it like any other program. The tracks, the drawings and
the sounds are still read from the ROM as you play.

That is why it is needed twice: on the PC, to build, and on the console, to play.

| Piece | What it does |
|---|---|
| **N64Recomp** | Turns the ROM's code into C |
| **N64ModernRuntime** | Does what the N64's system did: threads, timing and sound |
| **The sound mixing**, which comes from mupen64plus-rsp-hle | Does what the N64's second processor did with the music and the effects |
| **RT64**, with **plume** | Draws what the ROM says to draw, with Direct3D 12 |
| **RecompFrontend**, with **RmlUi** | The menus, the settings and the controllers |
| **SDL2** and **libuwp** | The console's window, controller and sound |

The rest is what a Windows program takes for granted and the console does not do:

| The game expects | On the console | What is done |
|---|---|---|
| The `main()` to be its own | It belongs to the system | Its own changes name, and it is called from `src/main.cpp` |
| To read and write next to the program | That folder is read-only, and the other one it would use cannot be seen from outside | The ROM, the settings and the saves go to `LocalState`, which the portal shows |
| To pick the ROM with the Windows file window | There is none | The console's own picker, and the ROM chosen is copied to `LocalState` |
| To turn SDL2 on all at once | The console's is built without haptics, and when asked for them it turns nothing on: the game closed with `SDL not built with haptic (force feedback) support` | Its parts, one by one, and not that one |
| 4 GB of addresses for the N64's memory | That is nearly all a game has | 512 MB, which is more than enough |
| Nobody to mind if it waits | The system takes for hung a program that does not see to its events | It sees to them while it waits |
| What it writes to be seen | There is nowhere | It goes to files: [What it leaves on the console](#what-it-leaves-on-the-console) |

The game goes in as libraries compiled for an ordinary Windows, with a macro, `_UWP`, that turns on the changes for the console. Only `src/main.cpp`
and the last step, the linking, are done with what the console allows, and there it shows if something is missing.

## The saves go first

This game saves to the *Controller Pak*, the cartridge that went in the controller, and N64ModernRuntime's ten functions for it always answer that
there is none. The game's authors wrote them for real, with the same names. On a PC theirs win because they are in the program. Here everything is a
library, and of two functions with the same name the linker takes the first one it finds: the others could get in with nothing to say so, and the game
would open and never save.

So the game's go first, and at the end `construir.py` looks in the linker's map to see that those ten are the game's. If one is not, it stops.

## The letters and the title, made bigger

As it comes, the game makes the letters of its menus and the picture of the title bigger. It takes them from your ROM the first time it sees them,
leaves them as images in two folders in `LocalState`, and RT64 picks them up from there, like a texture pack.

On the console that closed the game after 4 seconds. To know what each file is called inside its folder, RT64 asked the system for the real path of
both, and the system does not give it to an app: it answers with an error, and that was the end of it. Now it gets it from the text of the paths,
which already says it.

## The scenery

As it comes on the PC, the game draws the whole track wherever you are: that is **Scenery Culling** at **Off**. Here it comes at **Original**, which
leaves out what the Nintendo 64 left out. It is the one that has been played for hours on both consoles.

With a package from before this recipe, **Off** gave a flat gray band, some 30 pixels tall, over the stands of the Stunt arena when jumping very high:
something drawn without its texture. With the one it makes now, that same jump was looked at again photo by photo, with the cheats mod and without it,
and the band did not show. But it was only that jump.

**Reduced** is in between: it also draws what can be seen from the stretches of track around you, so less of the scenery pops in as you drive. It was
tried as well: two and a half minutes of the demo, at 59.2 frames per second on average, and that same jump, with no band.

With the package it makes now, nobody has played with **Off** or with **Reduced** yet. To see farther, it is changed in **Settings** → **Graphics**.

## The shaders

RT64 draws every new thing with a shader that is good for everything, while it compiles a tailor-made one on another thread. On the console three
things had to change:

- **The one that is good for everything did not get past the console's compiler.** Daniel Worley rewrote it for his version of RT64, and his is the
  one used here.
- **Black surfaces.** That shader discards the faces of the triangles that are not seen, and on the console the value that says so, `SV_IsFrontFace`,
  comes the other way round: it discarded the very ones that are seen. Now it discards none. It was seen in another game with this same renderer.
- **A scene could stop the game for 200 seconds.** A texture with several sizes (a *mipmap*) that repeat in different ways asks for a shader with
  every case in it, and that one takes minutes to compile. It was also seen in another game. On the console the way of the first size is taken for all
  of them, and the ordinary one is enough, which takes 0.3 s. Only how the smallest sizes repeat changes.

## The antialiasing

To smooth the edges, RT64 looks at two points of each pixel, and it chooses where: both down and to the right of the center, at 2/16 and at 6/16 of a
pixel, so that the N64's flat drawings fall in their place. The console lets them be chosen, but, from what was measured, when it shares the triangles
out over the screen it only looks as far as its usual pattern reaches, which is 4/16. If in some part of the screen a triangle covered only the second
point, that point was left unpainted: specks and little dashes at the seams.

The two points now go at 0/16 and at 4/16, with the same distance between them. It was measured in another game with this same renderer, on an Xbox
Series X: with the antialiasing on, the loose dots in each photo went down from 384 to 47, as many as with none. In this game it has not been measured
that way.

What was checked here is that **the antialiasing and the TV's resolution can be on together**. With a package from before this recipe, the pair closed
the game after 21 seconds, reading from an address that does not exist. With the changes to RT64 that go in here it has run for five minutes in a row,
and a whole race. Which of those changes does it was not looked into.

## How it runs

Measured on 2026-12-30 at 1920×1080, with everything it comes with:

| | Series X, the demo | Series S, the demo | Series S, a race |
|---|---|---|---|
| Frames per second, every ten seconds | 37.0 in the first ten and 58.4 in the next ten, while it gets its shaders and its letters ready; after that, 59.2 to 60.1 | 26.7 in the first ten and 55.2 in the next ten; after that, 57.7 to 60.0 | 59.6 to 60.0 |
| The frame that took the longest | 296 ms when starting; after 20 seconds, 114 ms | 519 ms when starting; after 20 seconds, 230 ms | 163 ms while it loaded; racing, 53 ms |
| Memory, at most, of the 5 GB the console gives | 1.3 GB | 1.4 GB | 1.4 GB |

The demo is the one that comes up by itself if nobody touches anything, five minutes in a row. The race, a *Single Race* against the machine, nearly
three minutes of racing.

## What it leaves on the console

In `LocalState`, which the portal's **File explorer** shows:

| | |
|---|---|
| `rush2049.n64.us.z64` | Your ROM |
| `saves\controllerpak_1.mpk` | Your saves: the profiles, the records and the ghosts. One for each player, from 1 to 4 |
| `general.json`, `graphics.json`, `sound.json` and `controls.json` | The settings, as they are changed |
| `hires_font\` and `hires_title\` | The letters and the title, made bigger. If they are deleted, the game makes them again |
| `mods\`, `mod_config\` and `mods.json` | The mods, if you put any |
| `arranque.txt` | The start, step by step, and the crashes, with the place in the code |
| `ritmo.txt` | Every 10 seconds, how many frames per second it was running at, how long the longest one took and how much memory it was using |
| `rush2049.log` | What the game writes for whoever programs it |

Of the last three there is also the one from the time before: `arranque-anterior.txt`, `ritmo-anterior.txt` and `rush2049.old.log`. The places that
come up in `arranque.txt` (`Rush2049.exe+0x…`) are looked up in `compilado\Rush2049.map`.

## Switches for testing

Three text files in `LocalState`. Without them, everything is as it should be:

- `argumentos.txt`, with one of the game's options on each line. `--boot` goes straight into the ROM, without the **Start Game** page. The rest are on
  [its project's page](https://github.com/n64hub/rush-2049-recomp/blob/v0.1.46/docs/building.md#developer-flags); with `--input` it can be given a
  whole race, button by button.
- `entorno.txt`, with variables, one on each line, as `NAME=value`.
- `fps.txt`, empty: the counter of frames per second is there from the start. With a keyboard, **F3** also puts it on and takes it off.

## How it was checked

**The recipe.** The guide was followed from an empty folder, with the PowerShell that comes with Windows: it took 13 minutes and 26 seconds, of which
a little over eleven went on the downloads and the patches. The only step not taken was the certificate's: it was signed with one we already had. The
program that came out is the same one that was tested: in the linker's maps, its 58,146 symbols are in the same place, and only the 18 texts that
carry the path of the folder are different.

**The package**, on an Xbox Series S. It went in under another name, next to the one that is already played there, so as not to touch its saves:

| Test | Detail |
|---|---|
| Installing it | On a console without the game: until it is opened once there is no folder for the ROM, and uploading it fails; opened once, it says **Load ROM**; with the ROM in its place and opened again, **Start Game** |
| With the seed first | It went in, and the package on top of it |
| On top of another version | The ROM, the settings and the saves stayed |
| Without closing | Five minutes of the demo, and nearly three of a race, with everything it comes with. Four more with **Scenery Culling** in **Off**, and two and a half in **Reduced** |
| The jump of the Stunt arena | Photo by photo, with **Original**, **Off** and **Reduced**, and with the cheats mod: no grey band |
| Rewinding | In a race, the clock went back from 13.76 to 8.28 seconds |
| Saving | A player made in **CREATE PLAYER** was still there after the console closed the game |
| Leaving with the Xbox button | Back after ten minutes, in the middle of a race, it went on where it was. When another game was opened, the console closed it |
| The first page and the settings | **Exit** closes the game, **Controls** has the buttons in the table of the guide, and the counter comes and goes with **F3** |
| The cheats mod | **CHEATS** comes up in the main menu, and the cheats change |
| Removing it | Only this game went from the console's list |

**The same package, on an Xbox Series X**, that same day and under another name too: installed from nothing, with the seed first; five minutes of the demo; the jump of the Stunt arena, without the grey band; and leaving with the Xbox button in the middle of a race: back
after some 50 seconds, it went on where it was, and when another game was opened, the console closed it.

The game was driven with keys sent from a PC, through the portal, and with its own `--input`.

**With a controller** this port has been played with packages before this one: on a Series X, on 2026-11-05, the six tracks of Circuit from beginning
to end; and on a Series S, in December 2026. What changes since then is the antialiasing, the bigger letters and title, the counter and how the
package is made. The game is the same v0.1.46.

**Not tested on the console with this package:** a real controller, the sound heard by a person, Ghost Race, Battle, the split screen and choosing the
ROM by hand. And on the Series X, neither rewinding, nor saving, nor the cheats mod, nor ten minutes away.
