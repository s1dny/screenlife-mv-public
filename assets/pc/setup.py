"""World agent. Runs once per job before choco and the scene: turns the rented server into sui's Windows 10 PC. Every step may fail on its own without stopping the rest."""
import subprocess,os,sys,winreg as R,ctypes as C,time,glob,threading,shutil
T0=time.monotonic();TMP=os.environ.get('RUNNER_TEMP') or os.environ['TEMP'];H=R.HKEY_LOCAL_MACHINE;U=R.HKEY_CURRENT_USER
def sh(c,t=45):
    """run hidden, output through a file so that nothing left behind can block us"""
    n=os.path.join(TMP,f'o{time.monotonic_ns()}.txt')
    with open(n,'wb') as f:
        p=subprocess.Popen(c,shell=isinstance(c,str),stdin=-3,stdout=f,stderr=f)
        try:p.wait(t)
        except subprocess.TimeoutExpired:subprocess.Popen(['taskkill','/f','/t','/pid',str(p.pid)],stdin=-3,stdout=-3,stderr=-3).wait(9);return f'TIMEOUT {str(c)[:80]}'
    return open(n,errors='replace').read().strip()
def ps(c,t=45):return sh(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-Command',c],t)
def reg(root,p,n,v,t=None):
    with R.CreateKeyEx(root,p,0,R.KEY_SET_VALUE|R.KEY_WOW64_64KEY) as k:R.SetValueEx(k,n,0,t or(R.REG_DWORD if isinstance(v,int) else R.REG_SZ),v)
def step(f):
    a=time.monotonic()
    try:o=f()
    except Exception as e:o='FAILED '+repr(e)
    print(f'[{a-T0:5.1f}s +{time.monotonic()-a:4.1f}] {f.__name__}: {str(o or "ok")[:600]}',flush=True)
def user():
    # the account itself keeps its name: once renamed, Windows starts no COM servers for it (no Explorer windows, no thumbnails)
    old,new=r'C:\Users\runneradmin',r'C:\Users\sui'
    o=sh(f'mklink /J {new} {old}') if not os.path.exists(new) else 'exists'
    sid=ps("(Get-LocalUser runneradmin).SID.Value;Set-LocalUser runneradmin -FullName 'sui' -Description ''").split()[0]
    reg(H,rf'SOFTWARE\Microsoft\Windows NT\CurrentVersion\ProfileList\{sid}','ProfileImagePath',new,R.REG_EXPAND_SZ)
    e=dict(USERPROFILE=new,HOMEPATH=r'\Users\sui',APPDATA=new+r'\AppData\Roaming',LOCALAPPDATA=new+r'\AppData\Local',USERNAME='sui',COMPUTERNAME='SUI-PC',USERDOMAIN='SUI-PC',TEMP=new+r'\AppData\Local\Temp',TMP=new+r'\AppData\Local\Temp')
    os.environ.update(e)
    for k,v in e.items():reg(U,'Volatile Environment',k,v)
    with open(os.environ['GITHUB_ENV'],'a') as f:f.write(''.join(f'{k}={v}\n' for k,v in e.items()))
    keep='desktop documents downloads music pictures videos favorites contacts links searches saved games 3d objects appdata sui'
    for x in os.listdir(old):
        if x.lower() not in keep:sh(['attrib','+h',old+'\\'+x])
    for x in('runneradmin','installer','Default','All Users'):sh(['attrib','+h','C:\\Users\\'+x])
    return o+' '+sid
def disk():
    keep={'program files','program files (x86)','users','windows','perflogs'}
    for d in('C:\\','D:\\'):
        for x in os.listdir(d) if os.path.exists(d) else():
            if x.lower() not in keep:C.windll.kernel32.SetFileAttributesW(d+x,C.windll.kernel32.GetFileAttributesW(d+x)&0x7|2)
    C.windll.kernel32.SetVolumeLabelW('C:\\','');os.path.exists('D:\\') and C.windll.kernel32.SetVolumeLabelW('D:\\','games')
def names():
    v=r'SOFTWARE\Microsoft\Windows NT\CurrentVersion'
    for p in(v,v.replace('SOFTWARE','SOFTWARE\\WOW6432Node')):
        for n,x in dict(ProductName='Windows 10 Pro',EditionID='Professional',CompositionEditionID='Enterprise',InstallationType='Client',DisplayVersion='22H2',CurrentBuild='19045',CurrentBuildNumber='19045',BuildLab='19041.vb_release.191206-1406',BuildLabEx='19041.1.amd64fre.vb_release.191206-1406',RegisteredOwner='sui',RegisteredOrganization='',UBR=5737).items():reg(H,p,n,x)
    for p in(r'SYSTEM\CurrentControlSet\Control\ComputerName\ComputerName',r'SYSTEM\CurrentControlSet\Control\ComputerName\ActiveComputerName'):reg(H,p,'ComputerName','SUI-PC')
    reg(H,r'SYSTEM\CurrentControlSet\Services\Tcpip\Parameters','Hostname','SUI-PC');reg(H,r'SYSTEM\CurrentControlSet\Services\Tcpip\Parameters','NV Hostname','SUI-PC')
    b=r'HARDWARE\DESCRIPTION\System'
    reg(H,b+r'\BIOS','SystemManufacturer','ASUS');reg(H,b+r'\BIOS','SystemProductName','PRIME B450M-A');reg(H,b+r'\BIOS','BaseBoardProduct','PRIME B450M-A')
    k=R.OpenKey(H,b+r'\CentralProcessor');n=R.QueryInfoKey(k)[0]
    for i in range(n):reg(H,b+rf'\CentralProcessor\{i}','ProcessorNameString','AMD Ryzen 5 2600 Six-Core Processor')
    return sh('hostname & whoami')
def start_menu():
    hid=r'C:\ProgramData\.old';os.makedirs(hid,exist_ok=True)
    keep='accessibility accessories maintenance startup system tools windows powershell 7-zip desktop.ini firefox.lnk google chrome.lnk immersive control panel.lnk microsoft edge.lnk epic games launcher.lnk python 3.14 git'.split()
    ok='accessibility|accessories|maintenance|startup|system tools|windows powershell|7-zip|desktop.ini|firefox.lnk|google chrome.lnk|immersive control panel.lnk|microsoft edge.lnk|epic games launcher.lnk|python 3.14'.split('|')
    for i,r in enumerate((r'C:\ProgramData\Microsoft\Windows\Start Menu\Programs',os.path.expandvars(r'%APPDATA%\Microsoft\Windows\Start Menu\Programs'))):
        for x in os.listdir(r):
            if x.lower() not in ok:
                try:shutil.move(r+'\\'+x,f'{hid}\\{i}{x}')
                except OSError as e:print(x,e)
    for x in glob.glob(r'C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Accessories\System Tools\Windows Server*'):os.remove(x)
    for x in glob.glob(r'C:\Users\Public\Desktop\*.lnk'):
        if not os.path.basename(x).startswith(('Google Chrome','Firefox')):os.remove(x)
def server():
    for k in('SOFTWARE\\Microsoft\\ServerManager','SOFTWARE\\Microsoft\\ServerManager\\Oobe'):reg(H,k,'DoNotOpenServerManagerAtLogon',1);reg(H,k,'DoNotOpenInitialConfigurationTasksAtLogon',1)
    for n in('AzureArcSetup','SecurityHealth'):
        try:R.DeleteValue(R.OpenKey(H,r'SOFTWARE\Microsoft\Windows\CurrentVersion\Run',0,R.KEY_SET_VALUE),n)
        except OSError:pass
    reg(H,r'SOFTWARE\Policies\Microsoft\Windows\Server\ServerManager','DoNotOpenAtLogon',1)
def sound():
    d=r'C:\pc\vb'
    if not os.path.exists(r'C:\pc\vbcable.zip'):return 'no driver'
    sh(f'7z x -y -o{d} C:\\pc\\vbcable.zip')
    ps(f"$c=(Get-AuthenticodeSignature (gci {d} -r *64_win10.sys,*64_win7.sys,*.sys|select -First 1).FullName).SignerCertificate;[IO.File]::WriteAllBytes('{d}\\c.cer',$c.Export('Cert'));certutil -addstore -f TrustedPublisher {d}\\c.cer")
    sh(f'sc config Audiosrv start= auto & sc config AudioEndpointBuilder start= auto & net start Audiosrv')
    print('  driver certificate',round(time.monotonic()-T0,1));p=subprocess.Popen([d+r'\VBCABLE_Setup_x64.exe','-i','-h'],stdin=-3,stdout=-3,stderr=-3)
    for _ in range(40):
        time.sleep(.5);o=sh(r'reg query HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\MMDevices\Audio\Render')
        if '{' in o:break
    time.sleep(1);subprocess.Popen(f'taskkill /f /t /pid {p.pid}',stdin=-3,stdout=-3,stderr=-3)
    f=r'C:\pc\snd.ps1';open(f,'w').write(r'''foreach($t in 'Render','Capture'){gci "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\MMDevices\Audio\$t"|%{$k="HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\MMDevices\Audio\$t\$($_.PSChildName)\Properties"
$n=if($t -eq 'Render'){'Speakers'}else{'Microphone'}
reg add $k /v "{a45c254e-df1c-4efd-8020-67d146a850e0},2" /t REG_SZ /d $n /f
reg add $k /v "{b3f8fa53-0004-438e-9003-51a46e139bfc},6" /t REG_SZ /d "Realtek(R) Audio" /f}} ''')
    print('  render endpoint' if '{' in o else '  NO endpoint',round(time.monotonic()-T0,1))
    sh('sc create suisnd type= own binPath= "cmd /c powershell -NoProfile -ExecutionPolicy Bypass -File C:\\pc\\snd.ps1"',9);subprocess.Popen('sc start suisnd',stdin=-3,stdout=-3,stderr=-3)       # as SYSTEM: only that may rename the devices
    time.sleep(3);return sh('net start Audiosrv & sc query Audiosrv | findstr STATE',12)
def files():
    """C:\\pc from the release 'pc' of this repo: small real programs for the tray, Chrome profile"""
    os.makedirs(r'C:\pc',exist_ok=True)
    o=sh(r'gh release download pc -D C:\pc --clobber -R '+os.environ['GITHUB_REPOSITORY'],90)
    if os.path.exists(r'C:\pc\pc.zip'):o+=sh(r'7z x -y -oC:\pc C:\pc\pc.zip')[-100:]
    sh('attrib +h C:\\pc');return o+str(os.listdir(r'C:\pc'))
def net():ps("Set-NetConnectionProfile -NetworkCategory Private;Set-TimeZone 'Pacific Standard Time'")
if __name__=='__main__':
    os.makedirs('out',exist_ok=True);LOG=open('out/pc.txt','a',buffering=1);sys.stdout=sys.stderr=LOG
    on=(os.environ.get('PC') or 'files,sound,user,disk,names,start_menu,server,net').split(',')              # ./go.sh x.py pc=user,names  to try single steps
    G=lambda *f:[step(x) for x in f if x.__name__ in on]
    t=[threading.Thread(target=G,args=x,daemon=True) for x in((files,sound),(user,disk,names,start_menu,server,net))]
    for x in t:x.start()
    for x in t:x.join(max(1,100-(time.monotonic()-T0)))
    print(f'{time.monotonic()-T0:.1f}s',[x.is_alive() for x in t]);LOG.flush();os._exit(0)
