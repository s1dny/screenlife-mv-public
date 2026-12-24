import sys;sys.path.insert(0,'.')
from lib import *
ic=desktop();os.makedirs('out',exist_ok=True);ps=lambda c:print(subprocess.run(['powershell','-NoProfile','-c',c],capture_output=True,text=True).stdout.strip())
def t(n):
    old={z[0] for z in wins()};subprocess.run(['explorer.exe',r'C:\Users\sui\Pictures']);time.sleep(5);print(n,[z for z in wins() if z[0] not in old],flush=True);grab(f'out/s{n}.png')
def ex():subprocess.run('taskkill /f /im explorer.exe',shell=True,capture_output=True);time.sleep(1);subprocess.Popen('explorer.exe');time.sleep(5)
t(1);sid=subprocess.run(['powershell','-NoProfile','-c','(Get-LocalUser sui).SID.Value'],capture_output=True,text=True).stdout.strip();print(sid)
ps(r"Get-WinEvent -FilterHashtable @{LogName='System';Level=1,2,3} -MaxEvents 12|% {$_.ProviderName+' '+$_.Id+' '+$_.Message.Substring(0,[Math]::Min(300,$_.Message.Length))}")
reg(rf'SOFTWARE\Microsoft\Windows NT\CurrentVersion\ProfileList\{sid}','ProfileImagePath',r'C:\Users\runneradmin',2,winreg.HKEY_LOCAL_MACHINE);t(2);ex();t(3)
ps('Rename-LocalUser sui runneradmin');t(4);ex();t(5)
reg(r'SYSTEM\CurrentControlSet\Control\ComputerName\ActiveComputerName','ComputerName',subprocess.run('hostname.exe',capture_output=True,text=True).stdout.strip(),1,winreg.HKEY_LOCAL_MACHINE)
os.environ.update({k:v.replace(r'C:\Users\sui',r'C:\Users\runneradmin') for k,v in os.environ.items()});ex();t(6)
