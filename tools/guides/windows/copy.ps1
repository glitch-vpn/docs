# Run on the machine's desktop: puts the text of copy.txt on the clipboard and gives the front back to the app.
Set-Clipboard (Get-Content C:\guide\copy.txt -Raw -Encoding utf8)
. C:\guide\window.ps1
