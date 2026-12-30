# Compilarlo e instalarlo

*(English: [INSTALL.md](INSTALL.md))*

De una carpeta vacía al juego en la consola. Se siguió así, con las órdenes de esta página, antes de publicarla. En un PC rápido fue
13 minutos y 26 segundos, casi todo de descargas: son unos 340 MB.

## 1. Lo que hace falta

| | |
|---|---|
| **Tu ROM** | *San Francisco Rush 2049*, del 2000, **la de Estados Unidos**. Ojo con el nombre: *Rush 2: Extreme Racing USA*, de 1998, es otro juego. Aquí no hay ninguna, ni se dice de dónde sacarla |
| **Windows** | 10 u 11, de 64 bits, y unos 2 GB libres en la unidad donde se compila |
| **[Git](https://git-scm.com/downloads/win)** | Cualquier versión reciente |
| **[Python](https://www.python.org/downloads/windows/)** | 3.10 o más nuevo |
| **[Visual Studio 2022](https://visualstudio.microsoft.com/vs/older-downloads/)** | Basta el Community, que es gratis. En su instalador: la carga de trabajo **Desarrollo para el escritorio con C++** (*Desktop development with C++*) y, en **Componentes individuales**, **C++ Clang Compiler for Windows** y **Universal Windows Platform tools** (`Microsoft.VisualStudio.ComponentGroup.UWP.Support`), que su buscador encuentra por el nombre |

Si falta algo, los guiones se paran enseguida y dicen qué.

**Todas las órdenes de esta página van en el mismo sitio:**

> **Dónde se escribe:** en **PowerShell** —pulsa la tecla **Windows**, escribe `powershell` y pulsa **Enter**—, en una
> ventana **normal**, no «como administrador». Desde la carpeta que se crea para esto, `C:\r49`.

## 2. Bajarlo todo

> **Dónde se escribe:** en **PowerShell** —pulsa la tecla **Windows**, escribe `powershell` y pulsa **Enter**—, en una
> ventana **normal**, no «como administrador». Estas líneas crean la carpeta, `C:\r49`, y entran en ella.

```powershell
mkdir C:\r49
cd C:\r49
git clone https://github.com/jajdp/rush2049-xbox
powershell -ExecutionPolicy Bypass -File rush2049-xbox\tools\preparar.ps1
```

La carpeta puede ser otra, siempre que su ruta sea **muy corta** y **no lleve espacios**: dentro hay carpetas muy hondas.

`preparar.ps1` trae el código del juego y el de sus bibliotecas, y les pone los cambios: primero los que trae para ellas el propio juego y después
los nuestros. Trae también SDL2 y lo demás ya compilado para la consola, y Zig, porque dentro lleva un clang que sabe hacer código de N64.

**Ha ido bien si** termina con una línea verde, `todo listo en C:\r49`. Si se corta a medias, vuelve a ejecutarlo: lo que ya está se
queda como está.

## 3. Tu ROM

> **Dónde se escribe:** en **PowerShell** —pulsa la tecla **Windows**, escribe `powershell` y pulsa **Enter**—, en una
> ventana **normal**, no «como administrador». Desde `C:\r49` (escribe antes `cd C:\r49`). Cambia `D:\ROMS` por la carpeta donde la tengas.

```powershell
powershell -ExecutionPolicy Bypass -File rush2049-xbox\tools\roms.ps1 -Carpeta 'D:\ROMS'
```

La busca también en las carpetas de dentro y en los `.zip`, y la reconoce por su contenido: da igual cómo se llame, y si es `.z64`, `.n64`
o `.v64`. La copia en `C:\r49\para-la-consola`; la tuya no se toca.

**Ha ido bien si** dice `Rush 2049 (USA)` y dónde la ha encontrado. Si dice `FALTA`, la tuya no es la de Estados Unidos, o está retocada.

## 4. Compilar el juego

> **Dónde se escribe:** en **PowerShell** —pulsa la tecla **Windows**, escribe `powershell` y pulsa **Enter**—, en una
> ventana **normal**, no «como administrador». Desde `C:\r49` (escribe antes `cd C:\r49`).

```powershell
powershell -ExecutionPolicy Bypass -File rush2049-xbox\tools\compilar.ps1
```

Pasa a C el código de la ROM, y lo compila con el del juego y sus bibliotecas: unos dos minutos en un PC de muchos núcleos, y bastante más en
uno modesto.

**Ha ido bien si** la última línea empieza por `listo: C:\r49\compilado\Rush2049.exe`.

## 5. El certificado

Una consola solo instala paquetes firmados, y la firma es tuya. **Una vez y nunca más**, crea un certificado:

> **Dónde se escribe:** en **PowerShell** —pulsa la tecla **Windows**, escribe `powershell` y pulsa **Enter**—, en una
> ventana **normal**, no «como administrador». Desde cualquier carpeta.

```powershell
New-SelfSignedCertificate -Type Custom -Subject 'CN=My Xbox packages' -FriendlyName 'My Xbox packages' `
    -KeyUsage DigitalSignature -CertStoreLocation 'Cert:\CurrentUser\My' -NotAfter (Get-Date).AddYears(5) `
    -TextExtension @('2.5.29.37={text}1.3.6.1.5.5.7.3.3', '2.5.29.19={text}')
```

Se queda en tu usuario de Windows, y la consola no necesita una copia. Si ya hiciste uno para otro juego, vale el mismo.

## 6. El paquete

> **Dónde se escribe:** en **PowerShell** —pulsa la tecla **Windows**, escribe `powershell` y pulsa **Enter**—, en una
> ventana **normal**, no «como administrador». Desde `C:\r49` (escribe antes `cd C:\r49`).

```powershell
powershell -ExecutionPolicy Bypass -File rush2049-xbox\tools\empaquetar.ps1 -Version 1.0.0.0
```

**Ha ido bien si** termina con `listo: C:\r49\paquetes\Rush2049Recompiled_1.0.0.0_x64.msix`. Al lado deja
`Microsoft.VCLibs.x64.14.00.appx`, las bibliotecas de C++ de Microsoft, que la consola pide. Si ya tenías otros certificados tuyos,
se para y los enumera: elige uno con `-Certificado 'CN=My Xbox packages'`.

⚠ El programa lleva dentro código del juego, sacado de tu ROM: el paquete es para tus consolas, no para compartirlo.

El paquete sale con unas imágenes sencillas, una carretera hacia un sol naranja, sobre un fondo morado. Para poner las tuyas, mira
[ASSETS.es.md](ASSETS.es.md).

## 7. Instalarlo

La consola tiene que estar en **modo desarrollador** ([cómo se activa](https://learn.microsoft.com/es-es/windows/uwp/xbox-apps/devkit-activation)),
**con un perfil iniciado** y con su portal encendido: en **Dev Home**, pestaña **Home**, **Remote Access Settings**, marca
**Enable Xbox Device Portal** y pon un usuario y una contraseña. La dirección la enseña ahí el propio Dev Home.

1. En el PC, abre esa dirección en un navegador: `https://`, los números de la consola y `:11443` al final. El navegador avisa de
   que el sitio no es de confianza, porque el certificado es de la propia consola: sigue adelante y escribe ese usuario y esa
   contraseña.
2. En **Home**, dentro de **My games & apps**, pulsa **Add**.
3. Elige `C:\r49\paquetes\Rush2049Recompiled_1.0.0.0_x64.msix` y pulsa **Next**.
4. Como dependencia, elige `C:\r49\paquetes\Microsoft.VCLibs.x64.14.00.appx`, y pulsa **Start**.

**Ha ido bien si** **Rush 2049** aparece en esa lista. Si la consola dice que no hay sitio, mira
[ese apartado](#si-la-consola-dice-que-no-hay-sitio).

**La ROM va aparte**, y se sube una sola vez:

1. Abre el juego en la consola. Todavía no tiene ROM, y la primera opción de su página es **Load ROM**. Baja hasta **Exit** y pulsa **A**. ⚠ Esa
   primera vez es la que crea su carpeta: hasta entonces el portal no la enseña, y subir algo falla.
2. En el portal, **File explorer** → **LocalAppData** → la carpeta que empieza por `Rush2049Recompiled` → `LocalState`. Sube ahí el archivo de
   `C:\r49\para-la-consola` tal cual, sin cambiarle el nombre ni meterlo en un `.zip`.
3. Abre el juego otra vez.

**Ha ido bien si** donde decía **Load ROM** ahora dice **Start Game**.

## 8. Jugar

La primera página tiene cinco opciones: **Start Game**, **Controls**, **Settings**, **Mods** y **Exit**. Con **Start Game** el juego empieza igual que
en la Nintendo 64, en inglés.

- **Para que se guarde lo que consigues, crea un perfil de jugador** cuando el juego pregunte quién juega. **Just Play** entra directo, y no guarda
  nada.
- **Rebobinar**, que el original no tiene: en una carrera de un jugador, mantén **pulsada** la palanca izquierda y la carrera va hacia atrás, hasta un
  minuto más o menos. Se quita en **Settings** → **General** → **Rewind**.
- **Salir con el botón Xbox** detiene el juego. Para seguir donde estaba, pulsa otra vez ese botón y elige ahí el juego: probado a los diez minutos.
  **Abrir otro juego lo cierra**, y entonces empieza otra vez por la primera página: la carrera a medias se pierde.
- **Hasta cuatro mandos.** Cada uno es un jugador, en el orden en que pulsan un botón por primera vez. Para cambiarlo, **Controls** → **Assign
  players**.
- **A cuántas imágenes por segundo** va: abre los ajustes con **Vista** y pulsa la palanca derecha. El contador se queda al cerrarlos, y se quita
  igual. Con los ajustes cerrados, esa palanca es el botón del juego para abandonar la carrera.
- **La imagen** se cambia en **Settings** → **Graphics**, y **Apply** pone el cambio. Viene todo puesto menos una cosa: **Scenery Culling** está en
  **Original**, que deja fuera lo que dejaba la Nintendo 64. En **Off** se dibuja la pista entera, como en el PC: [lo que se sabe de
  eso](HOW-IT-WORKS.es.md#el-decorado).
- **Todas las pistas y todos los coches** desde el principio: el juego tiene su propio menú de trucos, y hay un mod que lo abre sin combinaciones de
  botones: [su apartado](#los-trucos-y-los-mods).

Estos son los botones que trae de fábrica, y se cambian en **Controls**:

| En una carrera | En la N64 | Mando de Xbox | Teclado USB |
|---|---|---|---|
| Girar | Palanca | Palanca izquierda | `W` `A` `S` `D`, o las flechas |
| Acelerar | **A** | **RT** o **A** | `Espacio` |
| Frenar | **B** | **LT** o **X** | `Mayús` izquierda |
| Subir marcha | **R** | **RB** | `R` |
| Bajar marcha | **C** abajo | **LB**, o la palanca derecha hacia abajo | `G` |
| Marcha atrás | **C** izquierda | Palanca derecha hacia la izquierda | `F` |
| Cambiar la vista | **L** | **Y** | `E` |
| Abandonar la carrera | **C** arriba | Palanca derecha hacia arriba, o pulsada | `T` |
| Las alas; en Battle, disparar | **Z** | **B** | `Q` |
| Pausa | **Start** | **Menú** | `Enter` |
| Rebobinar | No lo tiene | Palanca izquierda pulsada | `Retroceso` |
| Los ajustes | No los tiene | **Vista** | `Esc` |

En los menús de los ajustes, **A** elige y **X** vuelve atrás.

## 9. Actualizarlo o quitarlo

**Un paquete nuevo**, con otras imágenes o porque esta receta ha cambiado: `git -C rush2049-xbox pull`, y después otra vez los
pasos 2 (solo su última línea), 4 y 6, subiendo la versión cada vez: la consola no admite un paquete distinto con el mismo número, ni uno
más bajo. Cierra el juego e instálalo encima, como en el paso 7: la ROM, las partidas y los ajustes se quedan.

**Quitarlo de la consola**: en Dev Home, sobre el juego, el botón **Ver** y **Uninstall**. ⚠ Se lleva **tus partidas** y la ROM: están en
`LocalState`, y el **File explorer** del portal deja bajarlas antes, archivo por archivo.

**Del PC**: borra `C:\r49`. Y el certificado, si no lo quieres para nada más: en `certmgr.msc`, dentro de **Personal**, y la copia que
Windows deja en **Entidades de certificación intermedias**.

## Los trucos y los mods

**El menú del propio juego.** En el menú principal, sobre **OPTIONS**, pulsa a la vez **L**, **R**, **Z**, **C** arriba y **C** derecha: con el mando,
**Y**, **RB**, **B** y la palanca derecha hacia arriba y a la derecha; con un teclado, `E` `R` `Q` `T` `H`. Aparece **CHEATS**, y **A** lo abre. Cada
truco pide su propia combinación: la [página del juego](https://github.com/n64hub/rush-2049-recomp#controls) tiene la de todas las pistas.

**Sin combinaciones:** el mod [Hotwire 2049](https://github.com/Deozaan/Rush2049RecompCheatsMod/releases), de Deozaan. Aquí no está: baja de ahí
`hotwire_2049.nrm` y, con el juego cerrado, súbelo en el portal a `LocalState\mods`. La próxima vez que abras el juego, **CHEATS** ya está en el menú
principal, y cada truco se cambia con izquierda y derecha.

## Si la consola dice que no hay sitio

La primera instalación de un programa pasa por una zona de la consola de solo 5 GB, que comparten todos los que instales. Si está casi
llena contesta `There is not enough space on the disk` (`0x80070070`), aunque quede sitio de sobra en el resto. Las actualizaciones
van a otro lado. Así que se instala primero un paquete mínimo, la **semilla**, y después el de verdad, que ya es una actualización:

> **Dónde se escribe:** en **PowerShell** —pulsa la tecla **Windows**, escribe `powershell` y pulsa **Enter**—, en una
> ventana **normal**, no «como administrador». Desde `C:\r49` (escribe antes `cd C:\r49`).

```powershell
powershell -ExecutionPolicy Bypass -File rush2049-xbox\tools\empaquetar.ps1 -Version 0.9.0.0 -Semilla
```

Instala `C:\r49\paquetes\Rush2049Recompiled_0.9.0.0_x64-semilla.msix` como en el paso 7, no lo abras, y repite el paso 7 con el paquete
de verdad.

## Cuando algo sale mal

| Lo que ves | Lo que es |
|---|---|
| `A Visual Studio 2022 le falta: …` | Ese componente no está instalado: añádelo con el instalador de Visual Studio |
| `Falta Python 3.10 o más nuevo` | No hay Python, o es viejo. Un Windows nuevo trae un `python` que solo abre la Tienda: ese no vale |
| `La carpeta … lleva espacios`, o `La ruta … es larga` | Usa otra carpeta, como `C:\r49` |
| Falla un paso que empieza por `preparar-` | No hay conexión, o se ha cortado. Vuelve a ejecutarlo |
| `… no es el archivo que se esperaba` | La descarga llegó mal: aparta ese archivo de `descargas\` y vuelve a ejecutar `preparar.ps1` |
| `FALTA Rush 2049 (USA)` | La ROM no está en la carpeta, o es de otra región, o está retocada |
| La consola rechaza el paquete, o lo instala y sigue siendo el de antes | La versión no ha subido: el paso 6 con un `-Version` más alto |
| El juego está instalado, y al abrirlo no hace nada | No hay ningún perfil iniciado en la consola: pasa después de cada reinicio |
| En el portal no está `LocalState`, o falla al subir la ROM | El juego aún no se ha abierto: su carpeta no existe hasta entonces. El final del paso 7 |
| Dice **Load ROM** en lugar de **Start Game** | La ROM no está en `LocalState`, o se cambió su nombre: el final del paso 7 |
