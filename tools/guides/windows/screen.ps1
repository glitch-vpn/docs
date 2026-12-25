# Run on the machine's desktop: a screen of 1600x1200, of those Hyper-V offers the one that holds the app's window at
# 150 % over the taskbar.
Add-Type @'
using System;
using System.Runtime.InteropServices;
public static class Screen {
  [StructLayout(LayoutKind.Sequential, CharSet = CharSet.Unicode)] public struct Mode {
    [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 32)] public string Device;
    public ushort SpecVersion, DriverVersion, Size, DriverExtra; public uint Fields;
    public int X, Y; public uint Orientation, FixedOutput;
    public short Color, Duplex, YResolution, TTOption, Collate;
    [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 32)] public string Form;
    public ushort LogPixels; public uint BitsPerPel, Width, Height, Flags, Frequency;
    public uint A, B, C, D, E, F, G, H;
  }
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern bool EnumDisplaySettings(string device, int number, ref Mode mode);
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern int ChangeDisplaySettings(ref Mode mode, uint flags);
}
'@
$mode = New-Object Screen+Mode
$mode.Size = [Runtime.InteropServices.Marshal]::SizeOf($mode)
[void][Screen]::EnumDisplaySettings([NullString]::Value, -1, [ref]$mode)
$mode.Width = 1600; $mode.Height = 1200; $mode.Fields = 0x180000
$answer = [Screen]::ChangeDisplaySettings([ref]$mode, 1)
$now = New-Object Screen+Mode
$now.Size = $mode.Size
[void][Screen]::EnumDisplaySettings([NullString]::Value, -1, [ref]$now)
Set-Content C:\guide\screen.txt "answer $answer, screen $($now.Width)x$($now.Height)"
