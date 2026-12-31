# Changelog

All notable changes to this repository. Dates are `YYYY-MM-DD`.

This file is not translated: it is a historical record that grows with each version, and
translating it would mean two histories that drift apart.

## [1.1.1] — 2026-12-30

The package this recipe makes has now been tried on an Xbox Series X as well, and it goes as it should. The recipe, the patches and the package are
the same as in 1.1.0.

### Changed

- `README.md` and `docs/HOW-IT-WORKS.md` say what was tried on a Series X, how it runs there and what is still to be tried. They said that this package
  had not been on one.

## [1.1.0] — 2026-12-30

A guide that can be followed from an empty folder to a signed package. The one before could not: it asked for a `uwp/` project that this repository
described but did not carry. The game is the same, v0.1.46.

### Added

- **Four scripts do the whole way**, with no path to edit: `preparar.ps1` downloads everything at one fixed commit and puts the patches on it, `roms.ps1`
  finds your ROM by what is in it, `compilar.ps1` builds, and `empaquetar.ps1` packages and signs. They were followed whole, from an empty folder,
  before publishing this.
- **`src/`**, the entry point for the console, and **`package/`**, its manifest. They are what the guide used to ask you to write.
- **`patches/`**: every change to the game and to its libraries, one patch for each, and each one says what it does and whose it is.
- **A counter of frames per second**, on the page of the settings, by pressing the right stick in. It used to be described and not shipped.
- **Three files left on the console** that say how it went: `arranque.txt`, `ritmo.txt` and `rush2049.log`. And three that change how it starts, for
  testing: `argumentos.txt`, `entorno.txt` and `fps.txt`.
- **`docs/DEPENDENCIES.md`**, with every version, and **`docs/ASSETS.md`**, on putting your own images. The package draws plain ones if there are none.
- **A minimal package that goes in first** when the console says there is no room, `empaquetar.ps1 -Semilla`.

### Changed

- **Only Visual Studio 2022, Git and Python are needed.** MSYS2 is not, nor any LLVM of your own.
- **Three of the four video options that had to be left alone can be on, and come on**: `hires_font`, `hires_title`, and the antialiasing together with
  the TV's resolution. **If you come from 1.0.3, delete `graphics.json`** from `LocalState`, which is the file that turned them off: the game makes it
  again with what it now comes with.
- **`Scenery Culling` comes at `Original`** with no file to upload, because it is the one that has been played for hours. `Off` and `Reduced` were tried
  there too: neither closes the game, and in neither does the Stunt arena show the grey band.
- **`autoarranque.txt` is no longer read.** The same is done with a line, `--boot`, in `argumentos.txt`.

### Fixed

- **The bigger letters and the bigger title closed the game after 4 seconds.** To know what each file is called inside its folder, RT64 asked the system
  for the real path, and the console does not give it to an app. It now gets it from the text of the paths.
- **The antialiasing left specks and dashes at the seams**, as was measured in another game with this same renderer: RT64 was asking for a point of each
  pixel that the hardware does not look at.

### Removed

- `tools/graphics-xbox.json`, `tools/parche_uwp_build.py`, `tools/resolver_conflictos.py`, `tools/parche_data_path.py` and `tools/README.md`: what they
  did is in `patches/`, or is no longer needed.

### Still to be tried on the console

- **A Series X, and a real controller, with this package.** It was tested on a Series S, with keys sent from a PC. On a Series X, and with a
  controller, it is the packages before this one that have been played.
- **Ghost Race, Battle and the split-screen modes** have not been measured there, with this package or with the ones before.
- A lesson from the version before that still holds: **40 seconds are not enough to approve a video option.** The bigger letters closed the game after 4
  seconds, but the antialiasing took 21. Three minutes at least, and then all of them together.

## [1.0.3] — 2026-12-26

### Changed

- **It has now been played on an Xbox Series S, and it runs well.** The README used to say that console
  had never been tried, because it had not. It is the same package as on the Series X, with nothing
  changed for it. The video settings are the same ones too, and the FPS counter reads 60 on the attract
  demo there. The recipe and the tools are the same as in 1.0.2.

## [1.0.2] — 2026-11-05

Documentation only, and it narrows a claim instead of widening one: the console has now been
played further than this repository said it had.

### Changed

- **Circuit has been run end to end on the console.** The status table said the Stunt arena and
  nothing else, which was true on 2026-11-02 and is not any more: the six Circuit tracks have
  been played through on an Xbox Series X. The paragraph listing what is *not* claimed now names
  what is still unmeasured there — **Ghost Race, Battle and the split-screen modes** — rather
  than lumping every track and mode in with them. Issue #1 closes on that basis; #2 (scenery
  culling on `Reduced`) and #3 (suspension in Developer Mode) stay open, and both are still
  untried on the console.

## [1.0.1] — 2026-11-03

Documentation only. Nothing in the recipe or the tools changed behaviour, and that was checked
rather than assumed: the tools still reproduce the tree that is built and running, byte for byte,
and `compilar.ps1` still parses under the Windows PowerShell 5.1 a clean Windows ships with.

### Changed

- **This repository no longer leans on another game's port to explain itself.** The recipe used
  to be introduced as "the same one published for another project", and a dozen passages
  explained this game by comparing it against that one — which asked a reader who came here for
  Rush 2049 to go and read about a different game first. Everything those comparisons carried is
  now stated here on its own terms: the library commits this project pins and what each one
  costs against worleydl's patches; where the anchors are and why `parche_uwp_build.py` takes
  nothing but the tree; and why the other two tools are not specific to this game at all. The
  only repositories cited now are the ones this recipe is actually built on.
- **The FPS counter is documented instead of pointed at.** It is still not in here — it is a
  diagnostic tool rather than a part of the port — but `docs/HOW-IT-WORKS.md` now gives every
  decision in it: where it hooks and why that is the only point that works, why counting the
  game's own frames tells you nothing, what it draws with, why R3 is free, and ⚠ why the file
  switch has to be looked for in the data folder and not the working directory. Enough to write
  one in an afternoon.

### Fixed

- `compilar.ps1` has **seven** steps, not six. The README and this file both left out `pc`, the
  desktop build — which is the step that gives you something to compare a graphics fault
  against, and is how the Stunt arena fault was diagnosed.

## [1.0.0] — 2026-11-02

First release. The recipe for taking **San Francisco Rush 2049: Recompiled** to an Xbox Series X
in Developer Mode, as it was actually done on 2026-11-02.

### Added

- `tools/compilar.ps1` — the whole recipe in seven steps (`rom`, `runtime`, `parches`,
  `recompilar`, `pc`, `libs`, `appx`), each repeatable on its own, with the reason for each
  decision beside it.
- `tools/parche_uwp_build.py` — the three changes the game itself needs, by exact anchors,
  idempotent. **The anchors are this game's**: `main()` is in `src/main.cpp`, and the desktop
  executable's block reaches further than expected — the `.rc` icon and `/SUBSYSTEM:WINDOWS` as
  well as the DLLs and desktop SDL2.
- `tools/resolver_conflictos.py` and `tools/parche_data_path.py` — they match text in the
  libraries rather than in the game, and they resolved this tree without a single change, which
  is the measurement that mattered.
- `tools/graphics-xbox.json` — the video settings this console will take, ready to upload. Four
  options have to be left alone; everything else, high resolution included, can stay on.
- `docs/HOW-IT-WORKS.md` — the two builds, the four things that each cost an attempt, and the
  traps, each with the error it actually produces.
- `docs/INSTALL.md` — requirements, the commands, getting it onto the console, and a symptom
  table.
- `NOTICE.md` — what is not distributed, and the 50 lines of other people's code this repository
  quotes, measured and attributed one by one against **this** tree.
- Spanish versions of the README, the notice and the docs.

### Measured on the console

Xbox Series X in Developer Mode, package 0.1.0.3, on 2026-11-02: boots, draws, validates the ROM
from `LocalState` on its own, loads mods, and runs at **56–60 FPS**. Played with a controller in
hand in the Stunt arena — not only the attract demo. Not every track and mode has been run end to
end.

### Known not to be covered

- The `uwp/` wrapper project is not here: it derives from worleydl's forks.
- worleydl's `.patch` files are not here either; the recipe applies them from his repositories.
- The game project's own 24 runtime patches are not here: the recipe runs that project's
  `tools/apply_runtime_patches.sh`.
- The FPS counter patch is not here: it is a diagnostic tool rather than a part of the port.
  `docs/HOW-IT-WORKS.md` gives every decision in it — where it hooks, what it draws with, and why
  R3 — in enough detail to write one.
- A Series S has never been tried.
