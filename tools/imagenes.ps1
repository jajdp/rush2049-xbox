# Dibuja las imágenes que falten en el paquete: los mosaicos y la pantalla de carga. Las que ya estén se quedan como están. No se
# ejecuta solo: lo llama empaquetar.ps1.
param([Parameter(Mandatory)][string]$Paquete)
. (Join-Path $PSScriptRoot 'comun.ps1')
Add-Type -AssemblyName System.Drawing
$fondo   = [Drawing.Color]::FromArgb(58, 24, 74)
$sol     = New-Object Drawing.SolidBrush ([Drawing.Color]::FromArgb(255, 164, 60))
$asfalto = New-Object Drawing.SolidBrush ([Drawing.Color]::FromArgb(34, 32, 44))
$blanco  = New-Object Drawing.SolidBrush ([Drawing.Color]::FromArgb(250, 248, 240))

# Al doble de lo que dice su nombre: en un televisor de 4K, la consola las enseña a ese tamaño.
$tamanos = [ordered]@{
    'StoreLogo.png' = 100, 100; 'Square44x44Logo.png' = 88, 88; 'Square71x71Logo.png' = 142, 142
    'Square150x150Logo.png' = 300, 300; 'Square310x310Logo.png' = 620, 620; 'Wide310x150Logo.png' = 620, 300
    'SplashScreen.png' = 1240, 600
}
foreach ($cual in $tamanos.Keys) {
    $ruta = "$Paquete\Mosaicos\$cual"
    if (Test-Path -LiteralPath $ruta) { "ya estaba: $ruta"; continue }
    $ancho, $alto = $tamanos[$cual]
    $imagen = New-Object Drawing.Bitmap $ancho, $alto
    $lapiz = [Drawing.Graphics]::FromImage($imagen)
    $lapiz.SmoothingMode = 'AntiAlias'
    $lapiz.Clear($fondo)
    # Un sol a medio poner, y una carretera que va hacia él
    $lado = [single]([Math]::Min($ancho, $alto) * 0.62)
    $x = [single](($ancho - $lado) / 2); $y = [single](($alto - $lado) / 2); $horizonte = [single]($y + $lado * 0.5)
    $lapiz.SetClip((New-Object Drawing.RectangleF 0, 0, $ancho, $horizonte))
    $lapiz.FillEllipse($sol, [single]($x + $lado * 0.14), $y, [single]($lado * 0.72), [single]($lado * 0.72))
    $lapiz.ResetClip()
    function Get-Punto([double]$a, [double]$b) { New-Object Drawing.PointF ([single]($x + $lado * $a)), ([single]($y + $lado * $b)) }
    $lapiz.FillPolygon($asfalto, [Drawing.PointF[]]@((Get-Punto 0.44 0.5), (Get-Punto 0.56 0.5), (Get-Punto 1 1), (Get-Punto 0 1)))
    foreach ($trazo in @(0.56, 0.63), @(0.70, 0.80), @(0.88, 1.0)) {
        $lapiz.FillPolygon($blanco, [Drawing.PointF[]]@($trazo | ForEach-Object {
            $medio = ($_ - 0.5) * 0.09
            if ($_ -eq $trazo[0]) { (Get-Punto (0.5 - $medio) $_), (Get-Punto (0.5 + $medio) $_) } else { (Get-Punto (0.5 + $medio) $_), (Get-Punto (0.5 - $medio) $_) }
        }))
    }
    $lapiz.Dispose()
    $imagen.Save($ruta, [Drawing.Imaging.ImageFormat]::Png)
    $imagen.Dispose()
    "dibujada: $ruta"
}

# El color que más se repite en el borde de arriba de la pantalla de carga: empaquetar.ps1 lo pone alrededor.
$carga = [Drawing.Bitmap]::FromFile("$Paquete\Mosaicos\SplashScreen.png")
$borde = foreach ($i in 0..($carga.Width - 1)) { $punto = $carga.GetPixel($i, 0); '#{0:X2}{1:X2}{2:X2}' -f $punto.R, $punto.G, $punto.B }
$carga.Dispose()
$color = ($borde | Group-Object | Sort-Object Count -Descending | Select-Object -First 1).Name
Set-Content -LiteralPath "$registros\color-de-la-carga.txt" -Value $color -Encoding ascii -NoNewline
"alrededor de la pantalla de carga: $color"
