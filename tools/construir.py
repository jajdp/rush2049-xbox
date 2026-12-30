# -*- coding: utf-8 -*-
"""Compila el juego para la consola. Lo lanza compilar.ps1, que antes carga el entorno de Visual Studio que pide cada parte:

    construir.py bibliotecas …   el juego entero, en bibliotecas: con el entorno de escritorio
    construir.py programa …      el programa de la consola: con el suyo («store»), que solo tiene lo que ella admite

Se puede repetir: solo se vuelve a hacer lo que cambia. Nada de lo que deja se puede publicar, porque sale de tu ROM.
"""
import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
from contextlib import contextmanager
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
_op = argparse.ArgumentParser(description="Compila el juego para la consola. Lo lanza compilar.ps1.")
_op.add_argument("parte", choices=["bibliotecas", "programa"])
_op.add_argument("--juego", type=Path, required=True, help="el código del juego, con los parches puestos")
_op.add_argument("--zig", type=Path, required=True, help="Zig 0.14.1, por el clang que lleva dentro")
_op.add_argument("--consola", type=Path, required=True, help="SDL2 y lo demás, compilado para la consola")
_op.add_argument("--rom", type=Path, required=True, help="la ROM que deja roms.ps1")
_op.add_argument("--sale", type=Path, required=True, help="donde se deja todo")
A = _op.parse_args()

JUEGO, SALE, CONSOLA = A.juego.resolve(), A.sale.resolve(), A.consola.resolve()
AQUI = Path(__file__).resolve().parent
FUENTES = AQUI.parent / "src"
BIB = SALE / "bibliotecas"


def corre(orden, donde=None, **entorno):
    """Una orden, con lo que dice. Si falla, se acaba aquí."""
    orden = [str(o) for o in orden]
    orden[0] = shutil.which(orden[0]) or orden[0]      # si no, Windows no encuentra «ld.lld»: toma el «.lld» por su extensión
    r = subprocess.run(orden, cwd=donde, env={**os.environ, **{k: str(v) for k, v in entorno.items()}},
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        print(r.stdout[-20000:] + r.stderr[-20000:])
        sys.exit(f"error: {Path(orden[0]).name} ha fallado ({r.returncode}): {' '.join(orden[1:])[:300]}")
    return r.stdout + r.stderr


def huella(*rutas):
    h = hashlib.sha256()
    for r in rutas:
        h.update(r.read_bytes())
    return h.hexdigest()


@contextmanager
def conserva(*cuales):
    """Los generadores escriben siempre todos sus archivos. El que sale igual que estaba conserva su fecha, y así no se vuelve a compilar."""
    archivos = lambda: [f for c in cuales for f in (c.rglob("*") if c.is_dir() else [c]) if f.is_file()]
    antes = {f: (huella(f), f.stat().st_mtime_ns) for f in archivos()}
    yield
    for f in archivos():
        if f in antes and antes[f][0] == huella(f):
            os.utime(f, ns=(antes[f][1], antes[f][1]))


# ---- Las bibliotecas

def pon_rom():
    """El juego lleva su código comprimido, y su autor trae un guion que deja en juego\\roms dos copias de la ROM: una igual, y otra con ese
    código ya suelto al final, que es la que se pasa a C."""
    corre([sys.executable, "-I", JUEGO / "tools" / "extract.py", A.rom, JUEGO / "roms"])


def recompiladores():
    """N64Recomp pasa a C el código de una ROM, y RSPRecomp, el de su sonido. Son del proyecto N64Recomp, con los cambios del juego."""
    b = SALE / "recompiladores"
    if not (b / "build.ninja").exists():
        corre(["cmake", "-S", JUEGO / "lib" / "N64ModernRuntime" / "N64Recomp", "-B", b, "-G", "Ninja", "-DCMAKE_BUILD_TYPE=Release",
               "-DCMAKE_C_COMPILER=clang-cl", "-DCMAKE_CXX_COMPILER=clang-cl"])
    corre(["ninja", "-C", b, "N64RecompCLI", "RSPRecomp"])
    return b / "N64Recomp.exe", b / "RSPRecomp.exe"


def pasa_a_c(n64, rsp):
    """El código de la ROM, en C, en RecompiledFuncs, y el de su sonido, en rsp. Otra vez, solo si cambia algo de lo que se lee para hacerlo."""
    lee = sorted(JUEGO.glob("*.toml")) + sorted((JUEGO / "syms").glob("*")) + [JUEGO / "roms" / "rush2049.us.recomp.z64", n64, rsp]
    es, sale, sonido = huella(*lee), JUEGO / "RecompiledFuncs", JUEGO / "rsp"
    apunte = sale / "hecho.txt"
    if apunte.exists() and apunte.read_text() == es:
        return
    with conserva(sale, sonido):
        if sale.exists():
            shutil.rmtree(sale)
        sale.mkdir()
        sonido.mkdir(exist_ok=True)
        corre([n64, "us.toml"], JUEGO)
        corre([rsp, "musyx.toml"], JUEGO)
    apunte.write_text(es)
    print(f"   {len(list(sale.glob('*.c*')))} archivos de código")


# Las opciones con las que el autor compila lo que el juego ofrece a los mods (patches/Makefile)
MIPS = ("-target mips -mips2 -mabi=32 -O2 -G0 -mno-abicalls -mno-odd-spreg -mno-check-zero-division -fomit-frame-pointer -ffast-math "
        "-fno-unsafe-math-optimizations -fno-builtin-memset -funsigned-char -ffreestanding -w -D_LANGUAGE_C -DMIPS -I ../mod_template/include").split()


def para_n64(fuentes):
    """Compila para el procesador de la N64, cada archivo al lado de su código, y dice cuáles son."""
    donde = JUEGO / "patches"
    for f in fuentes:
        corre([A.zig / "zig.exe", "clang", *MIPS, "-isystem", A.zig / "lib" / "include", "-c", f, "-o", f.with_suffix(".o")], donde,
              ZIG_GLOBAL_CACHE_DIR=SALE / "zig", ZIG_LOCAL_CACHE_DIR=SALE / "zig")
    return [f.with_suffix(".o") for f in fuentes]


def en_c(archivo, nombre, a):
    """Un archivo cualquiera como tabla de C: lo que hace «file_to_c», un programa de RT64 que aquí todavía no está compilado."""
    datos = archivo.read_bytes()
    n = len(datos)
    fin = "#ifdef __cplusplus\n  }\n#endif\n"
    (a / f"{nombre[0]}.c").write_text(
        f"#include <stddef.h>\nextern const char {nombre[1]}[{n}];\nconst char {nombre[1]}[{n}] = {{"
        + ", ".join(str(b - 256 if b > 127 else b) for b in datos) + f"}};\nextern const size_t {nombre[1]}_size;\n"
        f"const size_t {nombre[1]}_size = sizeof({nombre[1]}) / sizeof({nombre[1]}[0]);\n", newline="\n")
    (a / f"{nombre[0]}.h").write_text(
        f"#ifdef __cplusplus\n  extern \"C\" {{\n#endif\n#include <stddef.h>\nextern const char {nombre[1]}[{n}];\n"
        f"extern const size_t {nombre[1]}_size;\n{fin}", newline="\n")


def bibliotecas():
    pon_rom()
    print("los recompiladores")
    n64, rsp = recompiladores()
    print("la ROM, en C")
    pasa_a_c(n64, rsp)

    print("lo que el juego ofrece a los mods")
    objetos = para_n64(sorted((JUEGO / "patches").glob("*.c")))
    elf = JUEGO / "patches" / "patches.elf"
    antes = huella(elf) if elf.exists() else ""
    corre(["ld.lld", *objetos, "-nostdlib", "-T", "patches.ld", "-T", "syms.ld", "-Map", "patches.map", "--unresolved-symbols=ignore-all",
           "--emit-relocs", "-e", "0", "-o", elf], JUEGO / "patches")
    hechas = JUEGO / "RecompiledPatches"
    if huella(elf) != antes or not (hechas / "patches_bin.h").exists():
        hechas.mkdir(exist_ok=True)
        with conserva(hechas):
            corre([n64, "patches.toml"], JUEGO)
            en_c(JUEGO / "patches" / "patches.bin", ("patches_bin", "rush2049_patches_bin"), hechas)

    print("las bibliotecas")
    # Las cabeceras de SDL2, las mismas de la SDL2 que va en la consola: si no, CMake bajaría las de otra versión.
    shutil.copytree(CONSOLA / "x64" / "include" / "SDL2", SALE / "sdl2" / "include", dirs_exist_ok=True)
    if not (BIB / "build.ninja").exists():
        corre(["cmake", "-S", JUEGO, "-B", BIB, "-G", "Ninja", "-DCMAKE_BUILD_TYPE=Release", "-DUWP_BUILD=ON",
               "-DCMAKE_C_COMPILER=clang-cl", "-DCMAKE_CXX_COMPILER=clang-cl", "-DCMAKE_NINJA_CMCLDEPS_RC=OFF",
               f"-DFETCHCONTENT_SOURCE_DIR_SDL2={(SALE / 'sdl2').as_posix()}"])
    r = subprocess.run(["ninja", "-C", str(BIB), "Rush2049Recompiled"])
    if r.returncode:
        sys.exit("error: el juego no compila")


# ---- El programa

CONSOLA_C = ["/nologo", "/c", "/O2", "/MD", "/EHsc", "/std:c++20", "/utf-8", "/DWINAPI_FAMILY=WINAPI_FAMILY_APP", "/DNOMINMAX", "-w"]
ENLACE = ["/nologo", "/machine:x64", "/subsystem:windows,10.0", "/appcontainer", "/dynamicbase", "/nxcompat"]
# Primero, los conjuntos de funciones que la consola admite; las bibliotecas de siempre, detrás, para lo que no esté en ellos.
SISTEMA = ["WindowsApp.lib", "OneCore.lib", "ntdll.lib", "d3d12.lib", "dxgi.lib", "ws2_32.lib", "winhttp.lib", "bcrypt.lib", "{delayimp}",
           "ole32.lib", "user32.lib", "shell32.lib", "imm32.lib", "msvcrt.lib", "msvcprt.lib", "vcruntime.lib", "ucrt.lib"]


def funciones(*libs):
    """Las que define cada biblioteca para el juego, que las llama por ese nombre: el de la N64 y «_recomp»"""
    return set(re.findall(r"^\S+ T (\w+_recomp)$", corre(["llvm-nm", "--defined-only", "--extern-only", *libs]), re.M))


def comprueba(mapa):
    """El juego trae escritas otra vez unas cuantas funciones de sus bibliotecas, como las de las partidas, que en ellas no hacen nada. Se llaman
    igual, y al enlazar gana la primera que se encuentra: se mira que en el programa estén las del juego."""
    suya = BIB / "Rush2049Recompiled.lib"
    dobles = funciones(suya) & funciones(*(l for l in BIB.rglob("*.lib") if l.name in ("librecomp.lib", "ultramodern.lib")))
    de = {}
    for l in mapa.read_text(encoding="utf-8", errors="replace").splitlines():
        p = l.split()
        if len(p) >= 4 and re.match(r"[0-9a-f]{4}:[0-9a-f]{8}$", p[0]):
            de[p[1]] = p[-1]
    viejas = sorted(n for n in dobles if n in de and not de[n].startswith("Rush2049Recompiled:"))
    print(f"funciones que el juego trae escritas otra vez: {len(dobles)}; en su versión vieja: {len(viejas)}")
    if viejas or not dobles:
        sys.exit(f"error: el programa llevaría las de sus bibliotecas: {', '.join(viejas[:8])}")


def programa():
    if os.environ.get("VSCMD_ARG_app_plat") != "UWP":
        sys.exit("error: falta el entorno «store» de Visual Studio: esto lo lanza compilar.ps1")
    obj = SALE / "obj"
    obj.mkdir(parents=True, exist_ok=True)
    suyas = CONSOLA / "x64" / "lib"
    corre(["clang-cl", *CONSOLA_C, f"/I{CONSOLA / 'x64' / 'include' / 'SDL2'}", FUENTES / "main.cpp", f"/Fo{obj / 'main.obj'}"])
    # Las del juego, delante: hay funciones suyas que están también en librecomp, y al enlazar gana la primera que se encuentra.
    delante = ["Rush2049Recompiled.lib", "RecompiledFuncs.lib"]
    libs = sorted((l for l in BIB.rglob("*.lib") if l.name != "SDL2main.lib"), key=lambda l: (l.name not in delante, str(l).lower()))
    libs += [suyas / "SDL2.lib", suyas / "libuwp.lib", suyas / "freetype.lib", JUEGO / "lib/rt64/src/contrib/dxc/lib/x64/dxcompiler.lib"]
    delayimp = Path(os.environ["VCToolsInstallDir"]) / "lib" / "x64" / "delayimp.lib"      # en el entorno «store» no está
    respuesta = obj / "enlace.rsp"
    respuesta.write_text("\n".join([f'"{obj / "main.obj"}"', *(f'"{l}"' for l in libs),
                                    *(f'"{delayimp}"' if s == "{delayimp}" else s for s in SISTEMA)]), encoding="utf-8")
    exe = SALE / "Rush2049.exe"
    # Con la versión en /subsystem: a una aplicación con menos de la 6.2 la consola no la abre (0x8027025B). Y con /delayload, lo que la
    # consola puede no tener: si falta, se nota al usarlo y no al abrir (src/main.cpp).
    # Y sin juntar en una las funciones que salen iguales (/opt:noicf), como pide el juego: un mod que cambia una cambiaría las demás.
    corre(["lld-link", *ENLACE, "/largeaddressaware", "/opt:ref", "/opt:noicf", "/nodefaultlib:libcmt", "/nodefaultlib:libcpmt",
           "/nodefaultlib:libvcruntime", "/nodefaultlib:libucrt", "/delayload:winhttp.dll", "/delayload:bcrypt.dll", "/delayload:dwmapi.dll", "/delayload:dbghelp.dll",
           f"/map:{SALE / 'Rush2049.map'}", f"/out:{exe}", f"@{respuesta}"])
    comprueba(SALE / "Rush2049.map")
    dll = sorted(set(re.findall(r"^\s+Name: (.*)$", corre(["llvm-readobj", "--coff-imports", exe]), re.M)))
    print("usa: " + " ".join(d for d in dll if not d.startswith("api-ms")))
    print(f"{exe}: {exe.stat().st_size:,} bytes")

    # El programa del paquete mínimo, que solo hace falta si la consola dice que no hay sitio (docs\INSTALL)
    corre(["clang-cl", "/nologo", "/c", "/O1", "/GS-", FUENTES / "semilla.c", f"/Fo{obj / 'semilla.obj'}"])
    corre(["lld-link", *ENLACE, "/nodefaultlib", "/entry:wWinMain", f"/out:{SALE / 'semilla.exe'}", obj / "semilla.obj"])


SALE.mkdir(parents=True, exist_ok=True)
{"bibliotecas": bibliotecas, "programa": programa}[A.parte]()
