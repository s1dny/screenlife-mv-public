# choco=qemu   makes assets/s1/vm_*: the real Windows 10 lock screen, sign-in and "Shutting down", filmed from a virtual PC. Not part of the final render
import sys;sys.path[:0]=['.','scenes']
import os,subprocess,time,json,socket,hashlib,threading,shutil,glob
from PIL import Image
AU='''<?xml version="1.0" encoding="utf-8"?>
<unattend xmlns="urn:schemas-microsoft-com:unattend" xmlns:wcm="http://schemas.microsoft.com/WMIConfig/2002/State">
<settings pass="windowsPE"><component name="Microsoft-Windows-International-Core-WinPE" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS"><SetupUILanguage><UILanguage>en-US</UILanguage></SetupUILanguage><InputLocale>en-US</InputLocale><SystemLocale>en-US</SystemLocale><UILanguage>en-US</UILanguage><UserLocale>en-US</UserLocale></component>
<component name="Microsoft-Windows-Setup" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS"><DiskConfiguration><Disk wcm:action="add"><DiskID>0</DiskID><WillWipeDisk>true</WillWipeDisk><CreatePartitions><CreatePartition wcm:action="add"><Order>1</Order><Type>EFI</Type><Size>128</Size></CreatePartition><CreatePartition wcm:action="add"><Order>2</Order><Type>MSR</Type><Size>16</Size></CreatePartition><CreatePartition wcm:action="add"><Order>3</Order><Type>Primary</Type><Extend>true</Extend></CreatePartition></CreatePartitions><ModifyPartitions><ModifyPartition wcm:action="add"><Order>1</Order><PartitionID>1</PartitionID><Format>FAT32</Format></ModifyPartition><ModifyPartition wcm:action="add"><Order>2</Order><PartitionID>3</PartitionID><Format>NTFS</Format><Letter>C</Letter></ModifyPartition></ModifyPartitions></Disk></DiskConfiguration>
<ImageInstall><OSImage><InstallFrom><MetaData wcm:action="add"><Key>/IMAGE/INDEX</Key><Value>1</Value></MetaData></InstallFrom><InstallTo><DiskID>0</DiskID><PartitionID>3</PartitionID></InstallTo></OSImage></ImageInstall><UserData><AcceptEula>true</AcceptEula><FullName>sui</FullName></UserData></component></settings>
<settings pass="specialize"><component name="Microsoft-Windows-Shell-Setup" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS"><ComputerName>SUI-PC</ComputerName></component></settings>
<settings pass="oobeSystem"><component name="Microsoft-Windows-International-Core" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS"><InputLocale>en-US</InputLocale><SystemLocale>en-US</SystemLocale><UILanguage>en-US</UILanguage><UserLocale>en-US</UserLocale></component>
<component name="Microsoft-Windows-Shell-Setup" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS"><OOBE><HideEULAPage>true</HideEULAPage><HideLocalAccountScreen>true</HideLocalAccountScreen><HideOnlineAccountScreens>true</HideOnlineAccountScreens><HideWirelessSetupInOOBE>true</HideWirelessSetupInOOBE><ProtectYourPC>3</ProtectYourPC></OOBE><UserAccounts><LocalAccounts><LocalAccount wcm:action="add"><Name>sui</Name><Group>Administrators</Group><Password><Value>sui</Value><PlainText>true</PlainText></Password></LocalAccount></LocalAccounts></UserAccounts><AutoLogon><Enabled>true</Enabled><Username>sui</Username><Password><Value>sui</Value><PlainText>true</PlainText></Password><LogonCount>99</LogonCount></AutoLogon>
<FirstLogonCommands><SynchronousCommand wcm:action="add"><Order>1</Order><CommandLine>cmd /c for %d in (D E F G) do if exist %d:\\stage.cmd (mkdir C:\\s &amp; copy %d:\\stage.cmd C:\\s\\ &amp; start "" cmd /c C:\\s\\stage.cmd)</CommandLine></SynchronousCommand></FirstLogonCommands></component></settings></unattend>'''
B=time.time();V='D:\\v';os.makedirs(V+'\\x',exist_ok=True);os.makedirs(V+'\\f',exist_ok=True);os.makedirs('out',exist_ok=True)
ST=r"""@echo off
if exist C:\s\1 goto end
echo 1>C:\s\1
for %%d in (D E F G) do if exist %%d:\lock.jpg copy /y %%d:\*.* C:\s\
powercfg /h off
powercfg /change monitor-timeout-ac 0
reg add HKLM\SOFTWARE\Policies\Microsoft\Windows\Personalization /v LockScreenImage /t REG_SZ /d C:\s\lock.jpg /f
reg add HKLM\SOFTWARE\Policies\Microsoft\Windows\Personalization /v LockScreenOverlaysDisabled /t REG_DWORD /d 1 /f
reg add HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Explorer /v UseDefaultTile /t REG_DWORD /d 1 /f
reg add HKLM\SYSTEM\CurrentControlSet\Services\W32Time\Parameters /v Type /t REG_SZ /d NoSync /f
copy /y C:\s\user.png "C:\ProgramData\Microsoft\User Account Pictures\user.png"
for %%n in (32 40 48 192) do copy /y C:\s\user-%%n.png "C:\ProgramData\Microsoft\User Account Pictures\user-%%n.png"
reg add "HKCU\Control Panel\Desktop" /v Wallpaper /t REG_SZ /d C:\s\wall.bmp /f
rundll32 user32.dll,UpdatePerUserSystemParameters 1, True
echo ready >COM1
timeout /t 25
net stop w32time
date 12-24-2026
time 23:40:02
echo LOCK >COM1
rundll32 user32.dll,LockWorkStation
timeout /t 45
date 12-25-2026
time 06:09:30
echo DOWN >COM1
shutdown /s /t 0
:end
"""
open(V+'\\x\\autounattend.xml','w').write(AU);open(V+'\\x\\stage.cmd','w',newline='').write(ST.replace('\n','\r\n'))
Image.open('assets/s1/lock.jpg').convert('RGB').save(V+'\\x\\lock.jpg',quality=96);im=Image.open('assets/s1/chat/a_sui.jpg').convert('RGB')
for f,z in(('user.png',448),('user-32.png',32),('user-40.png',40),('user-48.png',48),('user-192.png',192)):im.resize((z,z),3).save(V+'\\x\\'+f)
from s1_lib import fit
fit('assets/wall.jpg').save(V+'\\x\\wall.bmp')
subprocess.run([sys.executable,'-m','pip','install','-q','pycdlib']);import pycdlib
c=pycdlib.PyCdlib();c.new(joliet=3)
for i,f in enumerate(os.listdir(V+'\\x')):c.add_file(V+'\\x\\'+f,f'/F{i}.;1',joliet_path='/'+f)
c.write(V+'\\au.iso');c.close()
for k in range(6):
    if subprocess.run(['curl.exe','-sfL','-C','-','-o',V+'\\win.iso','https://go.microsoft.com/fwlink/p/?LinkID=2195404&clcid=0x409&culture=en-us&country=US']).returncode==0:break
print('iso',os.path.getsize(V+'\\win.iso'),round(time.time()-B),flush=True)
Q='C:\\Program Files\\qemu\\';sh=Q+'share\\';print(os.listdir(sh)[:80]);import bz2
for a,b in(('edk2-i386-vars.fd','vars.fd'),('edk2-x86_64-code.fd','code.fd')):
    f=glob.glob(Q+'**\\'+a,recursive=True)
    if f:shutil.copy(f[0],V+'\\'+b)
    else:subprocess.run(['curl.exe','-sfL','--retry','5','-o','t.bz2','https://github.com/qemu/qemu/raw/v9.2.0/pc-bios/'+a+'.bz2'],check=True);open(V+'\\'+b,'wb').write(bz2.decompress(open('t.bz2','rb').read()))
subprocess.run([Q+'qemu-img.exe','create','-q','-f','qcow2',V+'\\d.qcow2','24G'])
q=subprocess.Popen([Q+'qemu-system-x86_64.exe']+[x.replace('@',V+'\\code.fd') for x in f'-accel whpx,kernel-irqchip=off -machine q35 -smp {os.cpu_count()} -m 6G -drive if=pflash,format=raw,readonly=on,file=@ -drive if=pflash,format=raw,file={V}\\vars.fd -drive file={V}\\d.qcow2,if=none,id=d,cache=unsafe,discard=unmap -device ide-hd,drive=d,bus=ide.0,bootindex=1 -drive file={V}\\win.iso,media=cdrom,if=none,id=c -device ide-cd,drive=c,bus=ide.1,bootindex=2 -drive file={V}\\au.iso,media=cdrom,if=none,id=a -device ide-cd,drive=a,bus=ide.2 -vga none -device VGA,edid=on,xres=1920,yres=1080,vgamem_mb=64 -display none -nic none -rtc base=2026-12-24T23:00:00,clock=vm -serial file:{V}\\ser -qmp tcp:127.0.0.1:4555,server,nowait'.split(' ')],stderr=open('out/qemu.txt','w'))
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
for i in range(20):k('ret');time.sleep(.5)
ser=lambda:open(V+'\\ser',errors='ignore').read() if os.path.exists(V+'\\ser') else ''
old='';hot=None;n=0;last=None;sl=0;K=[];log=open('out/frames.txt','w')
while time.time()-B<27.5*60 and q.poll() is None:
    s=ser();now=time.time()
    if s!=old:
        print(round(now-B),repr(s[len(old):]),flush=True)
        if 'LOCK' in s[len(old):]:hot=now;K=[(6,'spc')]+[(8.5+i*.13,x) for i,x in enumerate('sui')]+[(9.4,'ret')]
        if 'DOWN' in s[len(old):]:hot=now;K=[]
        old=s
    if hot:
        while K and now-hot>=K[0][0]:k(K.pop(0)[1])
        if 'DOWN' not in s and now-hot>20:hot=None
    elif now-sl<20:time.sleep(.2);continue
    sl=now;p=f'{V}\\f\\{n:05}.ppm'
    try:cmd('screendump',filename=p)
    except Exception as e:print('qmp',e);break
    if not hot:
        try:Image.open(p).convert('RGB').resize((960,540)).save(f'out/i{int(now-B):05}.jpg')
        except Exception as e:print(e)
        continue
    b=open(p,'rb').read();h=hashlib.md5(b).hexdigest()
    if h!=last:last=h;log.write(f"{n:05} {'D' if 'DOWN' in s else 'L'} {time.time()-hot:.3f}\n");log.flush();n+=1
q.kill();print('frames',n,round(time.time()-B),flush=True);time.sleep(1)
for p in sorted(glob.glob(V+'\\f\\*.ppm'))[:n]:
    if time.time()-B>30.5*60:break
    Image.open(p).save('out/f'+os.path.basename(p)[:-3]+'png',compress_level=1)
