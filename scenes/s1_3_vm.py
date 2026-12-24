# choco=qemu   makes assets/s1_3/down: a real Windows 10 in a virtual PC really shuts down, every distinct screen saved with its time. Not part of the final render
import sys;sys.path[:0]=['.','scenes']
import os,subprocess,time,json,socket,hashlib,shutil,glob
from PIL import Image
AU='''<?xml version="1.0" encoding="utf-8"?>
<unattend xmlns="urn:schemas-microsoft-com:unattend" xmlns:wcm="http://schemas.microsoft.com/WMIConfig/2002/State">
<settings pass="specialize"><component name="Microsoft-Windows-Shell-Setup" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS"><ComputerName>SUI-PC</ComputerName></component></settings>
<settings pass="oobeSystem"><component name="Microsoft-Windows-International-Core" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS"><InputLocale>en-US</InputLocale><SystemLocale>en-US</SystemLocale><UILanguage>en-US</UILanguage><UserLocale>en-US</UserLocale></component>
<component name="Microsoft-Windows-Shell-Setup" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS"><OOBE><HideEULAPage>true</HideEULAPage><HideLocalAccountScreen>true</HideLocalAccountScreen><HideOnlineAccountScreens>true</HideOnlineAccountScreens><HideWirelessSetupInOOBE>true</HideWirelessSetupInOOBE><ProtectYourPC>3</ProtectYourPC></OOBE><UserAccounts><LocalAccounts><LocalAccount wcm:action="add"><Name>sui</Name><Group>Administrators</Group><Password><Value>sui</Value><PlainText>true</PlainText></Password></LocalAccount></LocalAccounts></UserAccounts><AutoLogon><Enabled>true</Enabled><Username>sui</Username><Password><Value>sui</Value><PlainText>true</PlainText></Password><LogonCount>99</LogonCount></AutoLogon>
<FirstLogonCommands><SynchronousCommand wcm:action="add"><Order>1</Order><CommandLine>cmd /c start "" cmd /c C:\\s\\stage.cmd</CommandLine></SynchronousCommand></FirstLogonCommands></component></settings></unattend>'''
ST=r"""@echo off
powercfg /change monitor-timeout-ac 0
rundll32 user32.dll,UpdatePerUserSystemParameters 1, True
echo ready >COM1
timeout /t 40
taskkill /f /im OneDrive.exe
echo DOWN >COM1
shutdown /s /t 0
"""
B=time.time();V='D:\\v';os.makedirs(V+'\\f',exist_ok=True);os.makedirs('out',exist_ok=True)
def run(c,**k):r=subprocess.run(c,shell=True,capture_output=True,text=True,**k);print(round(time.time()-B),c[:90],r.returncode,(r.stdout+r.stderr)[-300:].strip(),flush=True);return r.stdout
for k in range(6):
    if subprocess.run(['curl.exe','-sfL','-C','-','-o',V+'\\win.iso','https://go.microsoft.com/fwlink/p/?LinkID=2195404&clcid=0x409&culture=en-us&country=US']).returncode==0:break
print('iso',os.path.getsize(V+'\\win.iso'),round(time.time()-B),flush=True)
L=run(f'powershell -NoProfile -c "(Mount-DiskImage {V}\\win.iso -PassThru|Get-Volume).DriveLetter"').strip()[0]
open('dp.txt','w').write(f'create vdisk file={V}\\d.vhdx maximum=32768 type=expandable\nselect vdisk file={V}\\d.vhdx\nattach vdisk\nconvert gpt\ncreate partition efi size=128\nformat quick fs=fat32\nassign letter=S\ncreate partition msr size=16\ncreate partition primary\nformat quick fs=ntfs\nassign letter=W\n');run('diskpart /s dp.txt')
w=[f for f in glob.glob(L+':\\sources\\install.*') if f[-3:] in('wim','esd','swm')][0];run(f'dism /Apply-Image /ImageFile:{w} /Index:1 /ApplyDir:W:\\')
os.makedirs('W:\\s',exist_ok=True);os.makedirs('W:\\Windows\\Panther',exist_ok=True);open('W:\\Windows\\Panther\\unattend.xml','w').write(AU);open('W:\\s\\stage.cmd','w',newline='').write(ST.replace('\n','\r\n'))
from lib import fit
fit('assets/wall_dawn.jpg').save('W:\\s\\wall.bmp')
run('reg load HKLM\\X W:\\Windows\\System32\\config\\SYSTEM')
for n in('WSearch','SysMain','wuauserv','DiagTrack','UsoSvc','DoSvc','WaaSMedicSvc'):run(f'reg add HKLM\\X\\ControlSet001\\Services\\{n} /v Start /t REG_DWORD /d 4 /f')
run('reg add HKLM\\X\\ControlSet001\\Control\\Power /v HibernateEnabled /t REG_DWORD /d 0 /f');run('reg unload HKLM\\X')
run('reg load HKLM\\X W:\\Windows\\System32\\config\\SOFTWARE');run('reg add "HKLM\\X\\Policies\\Microsoft\\Windows Defender" /v DisableAntiSpyware /t REG_DWORD /d 1 /f');run('reg add HKLM\\X\\Microsoft\\Windows\\CurrentVersion\\Policies\\System /v EnableFirstLogonAnimation /t REG_DWORD /d 0 /f');run('reg unload HKLM\\X')
run('reg load HKLM\\X W:\\Users\\Default\\NTUSER.DAT');run('reg add "HKLM\\X\\Control Panel\\Desktop" /v Wallpaper /t REG_SZ /d C:\\s\\wall.bmp /f');run('reg unload HKLM\\X')
run('bcdboot W:\\Windows /s S: /f UEFI')
open('dp.txt','w').write(f'select vdisk file={V}\\d.vhdx\ndetach vdisk\n');run('diskpart /s dp.txt')
Q='C:\\Program Files\\qemu\\';sh=Q+'share\\';print(os.listdir(sh)[:80]);import bz2
for a,b in(('edk2-i386-vars.fd','vars.fd'),('edk2-x86_64-code.fd','code.fd')):
    f=glob.glob(Q+'**\\'+a,recursive=True)
    if f:shutil.copy(f[0],V+'\\'+b)
    else:subprocess.run(['curl.exe','-sfL','--retry','5','-o','t.bz2','https://github.com/qemu/qemu/raw/v9.2.0/pc-bios/'+a+'.bz2'],check=True);open(V+'\\'+b,'wb').write(bz2.decompress(open('t.bz2','rb').read()))
q=subprocess.Popen([Q+'qemu-system-x86_64.exe']+[x.replace('@',V+'\\code.fd') for x in f'-accel whpx,kernel-irqchip=off -machine q35 -smp {os.cpu_count()} -m 6G -drive if=pflash,format=raw,readonly=on,file=@ -drive if=pflash,format=raw,file={V}\\vars.fd -drive file={V}\\d.vhdx,format=vhdx,if=none,id=d,cache=unsafe -device ide-hd,drive=d,bus=ide.0,bootindex=1 -vga none -device VGA,edid=on,xres=1920,yres=1080,vgamem_mb=64 -display none -nic none -rtc base=2026-12-25T05:55:00,clock=vm -serial file:{V}\\ser -qmp tcp:127.0.0.1:4555,server,nowait'.split(' ')],stderr=open('out/qemu.txt','w'))
for _ in range(60):
    try:S=socket.create_connection(('127.0.0.1',4555));break
    except OSError:time.sleep(.5)
F=S.makefile('rw')
def cmd(n,**a):
    F.write(json.dumps({'execute':n,'arguments':a})+'\n');F.flush()
    while 1:
        r=json.loads(F.readline())
        if 'return' in r or 'error' in r:return r
F.readline();cmd('qmp_capabilities')
def k(*c):cmd('send-key',keys=[{'type':'qcode','data':x} for x in c])
ser=lambda:open(V+'\\ser',errors='ignore').read() if os.path.exists(V+'\\ser') else ''
old='';hot=None;n=0;last=None;sl=0;log=open('out/frames.txt','w')
while time.time()-B<28*60 and q.poll() is None:
    s=ser();now=time.time()
    if s!=old:
        print(round(now-B),repr(s[len(old):])[-200:],flush=True)
        if 'DOWN' in s:hot=now
        old=s
    if not hot and now-sl<20:time.sleep(.1);continue
    if hot and now-hot>60:break
    sl=now;p=f'{V}\\f\\{n:05}.ppm'
    try:cmd('screendump',filename=p)
    except Exception as e:print('qmp',e);break
    if not hot:
        try:Image.open(p).convert('RGB').resize((960,540)).save(f'out/i{int(now-B):05}.jpg')
        except Exception as e:print(e)
        continue
    b=open(p,'rb').read();h=hashlib.md5(b).hexdigest()
    if h!=last:last=h;log.write(f"{n:05} {time.time()-hot:.3f}\n");log.flush();n+=1
q.kill();print('frames',n,round(time.time()-B),flush=True);time.sleep(1)
for p in sorted(glob.glob(V+'\\f\\*.ppm'))[:n]:
    if time.time()-B>30.5*60:break
    Image.open(p).save('out/f'+os.path.basename(p)[:-3]+'png',compress_level=1)
