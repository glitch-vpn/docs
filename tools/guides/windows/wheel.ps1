# Run on the machine's desktop: turns the wheel over the app's window so finely that the page glides.
#   wheel.ps1 <how many logical pixels down> <how many times slower than life>
param([int]$Down, [double]$Slowed)
. C:\guide\window.ps1
Add-Type @'
using System;
using System.Runtime.InteropServices;
public static class Wheel {
  [DllImport("user32.dll")] public static extern void mouse_event(uint flags, uint x, uint y, int data, UIntPtr extra);
}
'@
[void][Window]::SetCursorPos($place.X + [int]($place.Width * 0.62), $place.Y + [int]($place.Height * 0.62))
$turns = [int]($Down * 1.2 / 6)
$watch = [Diagnostics.Stopwatch]::StartNew()
for ($i = 1; $i -le $turns; $i++) {
  [Wheel]::mouse_event(0x800, 0, 0, -6, [UIntPtr]::Zero)
  while ($watch.Elapsed.TotalMilliseconds -lt $i * 5 * $Slowed) { Start-Sleep -Milliseconds 1 }
}
[void][Window]::SetCursorPos(5000, 5000)
Set-Content C:\guide\wheel.txt done
