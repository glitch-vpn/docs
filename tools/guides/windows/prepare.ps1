# Makes the machine ready for the recording: the app and its service, the made-up provider with its addresses and its
# certificate, ffmpeg, the way to Marionette. Run on this computer with the machine on.
#   prepare.ps1 -App <...\runner\Profile> -Python <python folder> -Packages <site-packages> -Ffmpeg <ffmpeg.exe> -Work <work folder> `
#     -Launcher <GameLauncher.exe>
# GameLauncher.exe is launcher.go here: go build -ldflags="-H windowsgui" -o GameLauncher.exe launcher.go
param([string]$App, [string]$Python, [string]$Packages, [string]$Ffmpeg, [string]$Work, [string]$Launcher)
$ErrorActionPreference = 'Stop'
$password = ConvertTo-SecureString ((Get-Content $env:GUIDE_VM_PASSWORD_FILE -Raw).Trim()) -AsPlainText -Force
$credential = New-Object System.Management.Automation.PSCredential($env:GUIDE_VM_USER, $password)
$session = $null
for ($i = 0; $i -lt 60 -and -not $session; $i++) {
  try { $session = New-PSSession -VMName $env:GUIDE_VM -Credential $credential } catch { Start-Sleep 3 }
}
Invoke-Command $session {
  Set-ExecutionPolicy -Scope LocalMachine Bypass -Force
  New-Item -ItemType Directory -Force C:\guide, C:\guide\work | Out-Null
  icacls C:\guide /grant '*S-1-5-32-545:(OI)(CI)M' | Out-Null
  Add-MpPreference -ExclusionPath C:\guide
}
$zips = Join-Path $Work 'zips'
New-Item -ItemType Directory -Force $zips | Out-Null
Add-Type -AssemblyName System.IO.Compression.FileSystem
foreach ($part in @{ app = $App; python = $Python; packages = $Packages }.GetEnumerator()) {
  $zip = Join-Path $zips "$($part.Key).zip"
  if (Test-Path $zip) { Remove-Item $zip }
  [IO.Compression.ZipFile]::CreateFromDirectory($part.Value, $zip, 'Fastest', $false)
  Copy-Item $zip C:\guide -ToSession $session -Force
}
Copy-Item $Ffmpeg C:\guide\ffmpeg.exe -ToSession $session -Force
Invoke-Command $session { New-Item -ItemType Directory -Force C:\Games | Out-Null }
Copy-Item $Launcher C:\Games\GameLauncher.exe -ToSession $session -Force
foreach ($file in '..\provider.py', 'window.ps1', 'film.ps1', 'shot.ps1', 'record.cmd', 'screen.ps1', 'wheel.ps1', 'copy.ps1') {
  Copy-Item (Join-Path $PSScriptRoot $file) C:\guide -ToSession $session -Force
}
foreach ($file in 'ca.pem', 'ca.key') { Copy-Item (Join-Path $Work $file) C:\guide\work -ToSession $session -Force }
Invoke-Command $session {
  foreach ($part in 'app', 'python', 'packages') {
    Expand-Archive "C:\guide\$part.zip" "C:\guide\$part" -Force
    Remove-Item "C:\guide\$part.zip"
  }
  # The app takes its first language from Windows, and Windows gives only one whose pack it has. The longest step here:
  # up to three quarters of an hour, over the internet.
  if ((Get-InstalledLanguage).LanguageId -notcontains 'ru-RU') { Install-Language ru-RU -ExcludeFeatures | Out-Null }
  # The engine opens its own door for the driving; the port goes out through the machine's address.
  [Environment]::SetEnvironmentVariable('PYTHONPATH', 'C:\guide\packages', 'Machine')
  [Environment]::SetEnvironmentVariable('FLUTTER_ENGINE_SWITCHES', '2', 'Machine')
  [Environment]::SetEnvironmentVariable('FLUTTER_ENGINE_SWITCH_1', 'vm-service-port=18600', 'Machine')
  [Environment]::SetEnvironmentVariable('FLUTTER_ENGINE_SWITCH_2', 'disable-service-auth-codes', 'Machine')
  $card = Get-NetIPAddress -AddressFamily IPv4 | Where-Object { $_.IPAddress -notmatch '^(127|169\.254|192\.0\.2)\.' } |
    Select-Object -First 1
  Start-Service iphlpsvc
  netsh interface portproxy add v4tov4 listenaddress=$($card.IPAddress) listenport=18600 connectaddress=127.0.0.1 connectport=18600 | Out-Null
  if (-not (Get-NetFirewallRule -DisplayName guide -ErrorAction SilentlyContinue)) {
    New-NetFirewallRule -DisplayName guide -Direction Inbound -Protocol TCP -LocalPort 18600, 443 -Action Allow | Out-Null
  }
  # The provider's documentation addresses are the machine's own. A card with an address given by hand no longer asks for
  # one, so the one it was lent is kept by hand too.
  $way = (Get-NetRoute -DestinationPrefix 0.0.0.0/0 -InterfaceIndex $card.InterfaceIndex | Select-Object -First 1).NextHop
  netsh interface ipv4 set address name="$($card.InterfaceAlias)" source=static address=$($card.IPAddress)/$($card.PrefixLength) gateway=$way | Out-Null
  foreach ($last in 10, 41, 42, 43, 44, 45, 46) {
    New-NetIPAddress -InterfaceIndex $card.InterfaceIndex -IPAddress "192.0.2.$last" -PrefixLength 32 -SkipAsSource $true `
      -ErrorAction SilentlyContinue | Out-Null
  }
  Add-Content C:\Windows\System32\drivers\etc\hosts "`r`n192.0.2.10 sub.example.com`r`n192.0.2.10 sub.example.net`r`n192.0.2.10 github.com"
  Import-Certificate C:\guide\work\ca.pem -CertStoreLocation Cert:\LocalMachine\Root | Out-Null
  # The service, as the installer makes it.
  sc.exe create GlitchVpnCore binPath= 'C:\guide\app\glitch_vpn_core_service.exe' start= auto obj= LocalSystem | Out-Null
  sc.exe sidtype GlitchVpnCore unrestricted | Out-Null
  sc.exe config GlitchVpnCore depend= BFE | Out-Null
  sc.exe start GlitchVpnCore | Out-Null
  # The desktop at 150 %, from the next sign-in.
  Set-ItemProperty 'HKCU:\Control Panel\Desktop' LogPixels 144 -Type DWord
  Set-ItemProperty 'HKCU:\Control Panel\Desktop' Win8DpiScaling 1 -Type DWord
  # Nothing of Windows' own comes up over the app.
  Get-Process OneDrive -ErrorAction SilentlyContinue | Stop-Process -Force
  $policy = 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\OneDrive'
  if (-not (Test-Path $policy)) { New-Item $policy | Out-Null }
  Set-ItemProperty $policy DisableFileSyncNGSC 1 -Type DWord
  $toasts = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\PushNotifications'
  if (-not (Test-Path $toasts)) { New-Item $toasts | Out-Null }
  Set-ItemProperty $toasts ToastEnabled 0 -Type DWord
  Start-Sleep 3
  "service: $((Get-Service GlitchVpnCore).Status), address: $($card.IPAddress)"
}
Remove-PSSession $session
$before = Invoke-Command -VMName $env:GUIDE_VM -Credential $credential { (Get-CimInstance Win32_OperatingSystem).LastBootUpTime }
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
  $task = New-ScheduledTaskAction -Execute powershell.exe -Argument '-NoProfile -WindowStyle Hidden -File C:\guide\screen.ps1'
  $who = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited
  $null = Register-ScheduledTask -TaskName screen -Action $task -Principal $who -Force
  Start-ScheduledTask -TaskName screen
  Start-Sleep 6
  $said = Get-Content C:\guide\screen.txt; $said
  if ($said -notmatch '1600x1200') { throw 'The screen kept its size' }
}
