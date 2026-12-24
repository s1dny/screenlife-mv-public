"""A real Windows 10 in QEMU: installs itself, then really bugchecks, really runs autochk at boot, really boots in SOS text mode and into WinRE. Every distinct screen is saved with its time."""
import os,subprocess,time,json,socket,hashlib,glob,shutil
from PIL import Image
os.makedirs('/tmp/v/x',exist_ok=True);os.makedirs('out',exist_ok=True)
AU='''<?xml version="1.0" encoding="utf-8"?>
<unattend xmlns="urn:schemas-microsoft-com:unattend" xmlns:wcm="http://schemas.microsoft.com/WMIConfig/2002/State">
<settings pass="windowsPE"><component name="Microsoft-Windows-International-Core-WinPE" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS"><SetupUILanguage><UILanguage>en-US</UILanguage></SetupUILanguage><InputLocale>en-US</InputLocale><SystemLocale>en-US</SystemLocale><UILanguage>en-US</UILanguage><UserLocale>en-US</UserLocale></component>
<component name="Microsoft-Windows-Setup" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS"><DiskConfiguration><Disk wcm:action="add"><DiskID>0</DiskID><WillWipeDisk>true</WillWipeDisk><CreatePartitions><CreatePartition wcm:action="add"><Order>1</Order><Type>EFI</Type><Size>128</Size></CreatePartition><CreatePartition wcm:action="add"><Order>2</Order><Type>MSR</Type><Size>16</Size></CreatePartition><CreatePartition wcm:action="add"><Order>3</Order><Type>Primary</Type><Extend>true</Extend></CreatePartition></CreatePartitions><ModifyPartitions><ModifyPartition wcm:action="add"><Order>1</Order><PartitionID>1</PartitionID><Format>FAT32</Format></ModifyPartition><ModifyPartition wcm:action="add"><Order>2</Order><PartitionID>3</PartitionID><Format>NTFS</Format><Letter>C</Letter></ModifyPartition></ModifyPartitions></Disk></DiskConfiguration>
<ImageInstall><OSImage><InstallFrom><MetaData wcm:action="add"><Key>/IMAGE/INDEX</Key><Value>1</Value></MetaData></InstallFrom><InstallTo><DiskID>0</DiskID><PartitionID>3</PartitionID></InstallTo></OSImage></ImageInstall><UserData><AcceptEula>true</AcceptEula><FullName>sui</FullName></UserData></component></settings>
<settings pass="specialize"><component name="Microsoft-Windows-Shell-Setup" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS"><ComputerName>SUI-PC</ComputerName></component></settings>
<settings pass="oobeSystem"><component name="Microsoft-Windows-International-Core" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS"><InputLocale>en-US</InputLocale><SystemLocale>en-US</SystemLocale><UILanguage>en-US</UILanguage><UserLocale>en-US</UserLocale></component>
<component name="Microsoft-Windows-Shell-Setup" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS"><OOBE><HideEULAPage>true</HideEULAPage><HideLocalAccountScreen>true</HideLocalAccountScreen><HideOnlineAccountScreens>true</HideOnlineAccountScreens><HideWirelessSetupInOOBE>true</HideWirelessSetupInOOBE><ProtectYourPC>3</ProtectYourPC></OOBE><UserAccounts><LocalAccounts><LocalAccount wcm:action="add"><Name>sui</Name><Group>Administrators</Group><Password><Value>sui</Value><PlainText>true</PlainText></Password></LocalAccount></LocalAccounts></UserAccounts><AutoLogon><Enabled>true</Enabled><Username>sui</Username><Password><Value>sui</Value><PlainText>true</PlainText></Password><LogonCount>99</LogonCount></AutoLogon>
<FirstLogonCommands><SynchronousCommand wcm:action="add"><Order>1</Order><CommandLine>cmd /c for %d in (D E F G) do if exist %d:\\stage.cmd (mkdir C:\\s &amp; copy %d:\\stage.cmd C:\\s\\ &amp; start "" cmd /c C:\\s\\stage.cmd)</CommandLine></SynchronousCommand></FirstLogonCommands></component></settings></unattend>'''
ST=r'''@echo off
title setup
if exist C:\s\1 goto end
if exist C:\s\0 goto s1
echo 0>C:\s\0
schtasks /create /f /tn stage /sc onlogon /rl highest /ru sui /it /tr "cmd /c C:\s\stage.cmd"
powercfg /h off
reg add "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager" /v AutoChkTimeOut /t REG_DWORD /d 0 /f
reg add HKLM\SYSTEM\CurrentControlSet\Control\CrashControl /v AutoReboot /t REG_DWORD /d 1 /f
reg add HKLM\SYSTEM\CurrentControlSet\Control\CrashControl /v CrashDumpEnabled /t REG_DWORD /d 2 /f
reg add HKLM\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate\AU /v NoAutoUpdate /t REG_DWORD /d 1 /f
bcdedit /set {current} sos on
bcdedit /set {globalsettings} custom:16000067 true
echo y|chkdsk C: /r
echo STAGE0 >COM1
timeout /t 20
fsutil dirty set C:
echo CRASH1 >COM1
timeout /t 3
taskkill /f /im svchost.exe
goto end
:s1
echo 1>C:\s\1
bcdedit /deletevalue {current} sos
timeout /t 8
echo READY2 >COM1
:end
'''
if os.environ.get('FAST'):ST='\n'.join(l for l in ST.split('\n') if 'chkdsk' not in l and 'dirty' not in l and 'sos on' not in l).replace('timeout /t 20','timeout /t 4')   # shortest way to the stop screen
open('/tmp/v/x/autounattend.xml','w').write(AU);open('/tmp/v/x/stage.cmd','w',newline='').write(ST.replace('\n','\r\n'))
sh=lambda c:subprocess.run(c,shell=True,check=True)
sh('genisoimage -quiet -J -r -o /tmp/v/au.iso /tmp/v/x;qemu-img create -q -f qcow2 /tmp/v/d.qcow2 24G;cp /usr/share/OVMF/OVMF_VARS_4M.fd /tmp/v/vars.fd')
q=subprocess.Popen('qemu-system-x86_64 -enable-kvm -machine q35 -cpu host,hv_relaxed,hv_vapic,hv_spinlocks=0x1fff,hv_time -smp 4 -m 6G -drive if=pflash,format=raw,readonly=on,file=/usr/share/OVMF/OVMF_CODE_4M.fd -drive if=pflash,format=raw,file=/tmp/v/vars.fd -drive file=/tmp/v/d.qcow2,if=none,id=d,cache=unsafe,aio=threads,discard=unmap -device ide-hd,drive=d,bus=ide.0,bootindex=1 -drive file=/tmp/win.iso,media=cdrom,if=none,id=c -device ide-cd,drive=c,bus=ide.1,bootindex=2 -drive file=/tmp/v/au.iso,media=cdrom,if=none,id=a -device ide-cd,drive=a,bus=ide.2 -vga none -device VGA,edid=on,xres=1920,yres=1080,vgamem_mb=64 -display none -nic none -rtc base=2026-12-25T04:12:00,clock=vm -serial file:/tmp/v/ser -qmp unix:/tmp/v/q,server,nowait',shell=True)
time.sleep(2);S=socket.socket(socket.AF_UNIX);S.connect('/tmp/v/q');F=S.makefile('rw')
def cmd(n,**a):
    F.write(json.dumps({'execute':n,'arguments':a})+'\n');F.flush()
    while 1:
        r=json.loads(F.readline())
        if 'return' in r or 'error' in r:return r
F.readline();cmd('qmp_capabilities')
for i in range(24):cmd('send-key',keys=[{'type':'qcode','data':'ret'}]);time.sleep(.5)
ser=lambda:open('/tmp/v/ser',errors='ignore').read() if os.path.exists('/tmp/v/ser') else ''
T=time.time();last=None;n=0;log=open('out/log.txt','w');old='';sl=0;crash=ready=blue=nmi=0;resets=0;boots=0;tb=0;last_r=0;keys=[]
note=lambda x:(print(x,flush=True),log.write(x+'\n'),log.flush())
while time.time()-T<50*60 and q.poll() is None:
    s=ser();now=time.time()-T
    if s!=old:
        d=s[len(old):];old=s;note(f'{now:.2f} SERIAL {d!r}')
        if 'CRASH1' in d:crash=now
        if 'READY2' in d:ready=now
        if ready and 'BdsDxe: starting' in d:boots+=1;tb=now
    if not crash and time.time()-sl<20:time.sleep(1);continue
    sl=time.time();cmd('screendump',filename='/tmp/v/s.ppm');b=open('/tmp/v/s.ppm','rb').read();h=hashlib.md5(b).hexdigest()
    if h!=last:
        last=h;im=Image.open('/tmp/v/s.ppm')
        if crash:
            im.save(f'out/f{n:05}.png',compress_level=1);log.write(f'{now:.2f} f{n:05} {im.size}\n');n+=1;p=im.getpixel((10,10));blue=blue or(p[2]>150 and p[0]<40 and im.getpixel((im.width//2,im.height-60))==p and p[1]>90)
        else:im.convert('RGB').resize((960,540)).save(f'out/i{int(now):05}.jpg')
    if crash and not blue and now-crash>40 and not nmi:nmi=1;note(f'{now:.2f} NMI');cmd('inject-nmi')
    if ready and not resets and now-ready>6:resets=1;note(f'{now:.2f} RESET');cmd('system_reset')
    if ready and resets and resets<4 and boots==resets and now-tb>5:resets+=1;note(f'{now:.2f} RESET');cmd('system_reset')
    if resets==4 and boots==4:
        for k,(w,ks) in enumerate([(90,'tab'),(92,'ret'),(100,'ret'),(106,'ret'),(112,'down'),(114,'ret')]):
            if now-tb>w and k not in keys:keys.append(k);note(f'{now:.2f} KEY {ks}');cmd('send-key',keys=[{'type':'qcode','data':ks}])
        if now-tb>170:break
    if n>5000:break
    time.sleep(.03 if crash else 1)
q.kill()
