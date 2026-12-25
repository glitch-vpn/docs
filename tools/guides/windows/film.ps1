# Runs on the machine's desktop: films the app's window with ffmpeg until C:\guide\stop.txt appears.
. C:\guide\window.ps1
$start = New-Object Diagnostics.ProcessStartInfo 'C:\guide\ffmpeg.exe'
$start.Arguments = "-y -f gdigrab -framerate 30 -draw_mouse 0 -offset_x $($place.X) -offset_y $($place.Y) " +
  "-video_size $($place.Width)x$($place.Height) -i desktop -c:v libx264 " +
  '-preset ultrafast -crf 12 -pix_fmt yuv420p C:\guide\raw.mp4'
$start.UseShellExecute = $false
$start.CreateNoWindow = $true
$start.RedirectStandardInput = $true
$start.RedirectStandardError = $true
$film = [Diagnostics.Process]::Start($start)
$said = $film.StandardError.ReadToEndAsync()
while (-not (Test-Path C:\guide\stop.txt)) { Start-Sleep -Milliseconds 100 }
$film.StandardInput.Write('q')
$film.WaitForExit()
Set-Content C:\guide\record.log $said.Result -Encoding utf8
