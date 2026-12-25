# Finds the app's window, brings it to the front and says where it is, in $place. The pointer waits outside it.
Add-Type @'
using System;
using System.Runtime.InteropServices;
public static class Window {
  [StructLayout(LayoutKind.Sequential)] public struct Rect { public int Left, Top, Right, Bottom; }
  [StructLayout(LayoutKind.Sequential)] public struct Point { public int X, Y; }
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern bool GetClientRect(IntPtr window, out Rect rect);
  [DllImport("user32.dll")] public static extern bool ClientToScreen(IntPtr window, ref Point point);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr window);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern void keybd_event(byte key, byte scan, uint flags, UIntPtr extra);
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr window, IntPtr after, int x, int y, int width, int height, uint flags);
}
'@
[void][Window]::SetProcessDPIAware()
$window = (Get-Process glitch | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1).MainWindowHandle
if ([Window]::GetForegroundWindow() -ne $window) {
  # Windows gives the front only to a program that was just used, and a key let go counts as that. A window behind keeps
  # its notices up.
  [Window]::keybd_event(0x12, 0, 0, [UIntPtr]::Zero)
  [void][Window]::SetForegroundWindow($window)
  [Window]::keybd_event(0x12, 0, 2, [UIntPtr]::Zero)
}
# wide.txt says how wide the window will become in this film: it is put at the left, where it has the room.
$wide = if (Test-Path C:\guide\wide.txt) { [int](Get-Content C:\guide\wide.txt) } else { 0 }
if ($wide) { [void][Window]::SetWindowPos($window, [IntPtr]::Zero, 40, 60, 0, 0, 0x15) }
$rect = New-Object Window+Rect
$point = New-Object Window+Point
[void][Window]::GetClientRect($window, [ref]$rect)
[void][Window]::ClientToScreen($window, [ref]$point)
[void][Window]::SetCursorPos(5000, 5000)
# The desktop shows through the window's first row of pixels.
$edge = 2
$place = @{
  X = $point.X; Y = $point.Y + $edge; Width = $rect.Right - $rect.Right % 2
  Height = $rect.Bottom - $edge - $rect.Bottom % 2
}
if ($wide) { $place.Width = $wide }
