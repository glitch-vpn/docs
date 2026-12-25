@echo off
rem Films the app's window until stop.txt appears.
cd /d C:\guide
del /q stop.txt raw.mp4 record.log 2>nul
powershell -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File C:\guide\film.ps1
