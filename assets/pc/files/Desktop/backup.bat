@echo off
xcopy "%USERPROFILE%\Documents" "E:\backup\Documents" /E /Y /D
xcopy "%USERPROFILE%\Pictures" "E:\backup\Pictures" /E /Y /D
pause
