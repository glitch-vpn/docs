# Run on the machine's desktop: a picture of the app's window.
. C:\guide\window.ps1
Add-Type -AssemblyName System.Drawing
$picture = New-Object Drawing.Bitmap $place.Width, $place.Height
$canvas = [Drawing.Graphics]::FromImage($picture)
$canvas.CopyFromScreen($place.X, $place.Y, 0, 0, $picture.Size)
$picture.Save('C:\guide\shot.part')
Move-Item C:\guide\shot.part C:\guide\shot.png -Force
