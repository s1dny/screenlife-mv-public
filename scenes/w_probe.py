import sys,subprocess,os,glob
def r(c):print('>>',c,flush=True);p=subprocess.run(['powershell','-NoProfile','-c',c],capture_output=True,text=True,timeout=120);print((p.stdout+p.stderr)[:6000],flush=True)
r('dir -force C:\\ | select Name,Mode;dir -force D:\\ | select Name,Mode;dir -force C:\\Users | select Name;dir -force C:\\Users\\runneradmin | select Name')
r(r'dir "C:\ProgramData\Microsoft\Windows\Start Menu\Programs" -recurse -name;dir "$env:APPDATA\Microsoft\Windows\Start Menu\Programs" -recurse -name;dir C:\Users\Public\Desktop -name')
r('whoami;hostname;Get-LocalUser|ft;Get-Volume|ft;Get-CimInstance Win32_SoundDevice;Get-Service Audiosrv;Get-NetConnectionProfile;Get-Culture;Get-WinUserLanguageList;Get-TimeZone')
r(r"Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion'|select ProductName,EditionID,InstallationType,DisplayVersion,ReleaseId,CurrentBuild,CurrentBuildNumber,UBR,RegisteredOwner,RegisteredOrganization")
r('Get-Process|select -unique Name|% Name;gci env:|ft -auto -wrap')
r(r"gci 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall','HKLM:\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall'|gp|% DisplayName")
