# Signs the machine in again with its desktop at another scale, black and without icons: the window of Home's table is
# wider than the others, and grows over the desktop.  scale.ps1 -Percent 125
param([int]$Percent)
$ErrorActionPreference = 'Stop'
$password = ConvertTo-SecureString ((Get-Content $env:GUIDE_VM_PASSWORD_FILE -Raw).Trim()) -AsPlainText -Force
$credential = New-Object System.Management.Automation.PSCredential($env:GUIDE_VM_USER, $password)
$before = Invoke-Command -VMName $env:GUIDE_VM -Credential $credential -ArgumentList $Percent {
  param($Percent)
  $desktop = 'HKCU:\Control Panel\Desktop'
  Set-ItemProperty $desktop LogPixels ([int](96 * $Percent / 100)) -Type DWord
  Set-ItemProperty $desktop Win8DpiScaling 1 -Type DWord
  Set-ItemProperty $desktop WallPaper ''
  Set-ItemProperty 'HKCU:\Control Panel\Colors' Background '0 0 0'
  Set-ItemProperty HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced HideIcons 1 -Type DWord
  (Get-CimInstance Win32_OperatingSystem).LastBootUpTime
}
try { Invoke-Command -VMName $env:GUIDE_VM -Credential $credential { Restart-Computer -Force } } catch {}
for ($i = 0; $i -lt 90; $i++) {
  Start-Sleep 4
  try {
    $up = Invoke-Command -VMName $env:GUIDE_VM -Credential $credential -ErrorAction Stop {
      if (Get-Process explorer -ErrorAction SilentlyContinue) { (Get-CimInstance Win32_OperatingSystem).LastBootUpTime }
    }
    if ($up -and $up -gt $before) { break }
  } catch {}
}
Invoke-Command -VMName $env:GUIDE_VM -Credential $credential {
  Remove-Item C:\guide\screen.txt -ErrorAction SilentlyContinue
  Start-ScheduledTask -TaskName screen
  Start-Sleep 8
  Get-Content C:\guide\screen.txt
  "$((Get-Service GlitchVpnCore).Status)"
}
