"""Drives the real Windows desktop: input, windows, screen grabs."""
import ctypes as C,ctypes.wintypes as W,time,os,subprocess,sys,winreg
u=C.WinDLL('user32',use_last_error=True);C.WinDLL('shcore').SetProcessDpiAwareness(2)
class DEVMODE(C.Structure):_fields_=[('n',C.c_wchar*32),('sv',W.WORD),('dv',W.WORD),('size',W.WORD),('ex',W.WORD),('fields',W.DWORD),('pad',C.c_byte*16),('color',C.c_short),('dup',C.c_short),('yr',C.c_short),('tt',C.c_short),('col',C.c_short),('form',C.c_wchar*32),('lp',W.WORD),('bpp',W.DWORD),('w',W.DWORD),('h',W.DWORD),('fl',W.DWORD),('hz',W.DWORD),('rest',W.DWORD*8)]
def res(w=1920,h=1080):
    d=DEVMODE();d.size=C.sizeof(d);u.EnumDisplaySettingsW(None,-1,C.byref(d));d.w,d.h=w,h;d.fields=0x180000;r=u.ChangeDisplaySettingsW(C.byref(d),1);time.sleep(2);return r,u.GetSystemMetrics(0),u.GetSystemMetrics(1)
class KI(C.Structure):_fields_=[('vk',W.WORD),('sc',W.WORD),('fl',W.DWORD),('t',W.DWORD),('ex',C.c_void_p)]
class MI(C.Structure):_fields_=[('dx',W.LONG),('dy',W.LONG),('data',W.DWORD),('fl',W.DWORD),('t',W.DWORD),('ex',C.c_void_p)]
class UN(C.Union):_fields_=[('k',KI),('m',MI)]
class IN(C.Structure):_fields_=[('type',W.DWORD),('u',UN)]
u.VkKeyScanW.argtypes=[C.c_wchar];u.VkKeyScanW.restype=C.c_short
def _k(vk,sc,fl):i=IN(1);i.u.k=KI(vk,sc,fl,0,None);u.SendInput(1,C.byref(i),C.sizeof(i))
def _m(fl,d=0):i=IN(0);i.u.m=MI(0,0,d&0xffffffff,fl,0,None);u.SendInput(1,C.byref(i),C.sizeof(i))
def ch(c):
    """type one character with real key presses: unicode packets can overtake each other"""
    k=13 if c=='\n' else u.VkKeyScanW(c)
    if k==-1 or k>>8&6:_k(0,ord(c),4);_k(0,ord(c),6)                         # not on a US keyboard
    else:
        a=([16] if k>>8&1 else[])+[k&255]
        for x in a:_k(x,u.MapVirtualKeyW(x,0),0)
        for x in a[::-1]:_k(x,u.MapVirtualKeyW(x,0),2)
def key(*v):
    for x in v:_k(x,0,0)
    for x in reversed(v):_k(x,0,2)
def move(x,y):u.SetCursorPos(int(x),int(y));_m(1)
def click(x,y):move(x,y);_m(2);_m(4)
def wins():
    o=[]
    @C.WINFUNCTYPE(W.BOOL,W.HWND,W.LPARAM)
    def f(h,l):
        if u.IsWindowVisible(h):
            t=C.create_unicode_buffer(256);c=C.create_unicode_buffer(256);u.GetWindowTextW(h,t,256);u.GetClassNameW(h,c,256);r=W.RECT();u.GetWindowRect(h,C.byref(r));o.append((h,c.value,t.value,(r.left,r.top,r.right-r.left,r.bottom-r.top)))
        return True
    u.EnumWindows(f,0);return o
def win(s,t=20):
    e=time.monotonic()+t
    while time.monotonic()<e:
        for w in wins():
            if s.lower() in (w[1]+'|'+w[2]).lower():return w[0]
        time.sleep(.2)
    raise SystemExit('no window '+s+'\n'+'\n'.join(map(str,wins())))
def place(h,x,y,w,t):u.ShowWindow(h,1);u.SetWindowPos(h,0,x-7,y,w+14,t+7,0x40)   # visible frame, minus the invisible resize border
def front(h):
    if u.GetForegroundWindow()!=h:_k(0xE8,0,0);_k(0xE8,0,2);u.SetForegroundWindow(h);time.sleep(.15)      # a key no program knows lifts the foreground lock; Alt would open menus
def reg(p,n,v,t=winreg.REG_DWORD,root=winreg.HKEY_CURRENT_USER):
    with winreg.CreateKey(root,p) as k:winreg.SetValueEx(k,n,0,t,v)
def wall(p):u.SystemParametersInfoW(20,0,os.path.abspath(p),3)
def grab(p):
    from PIL import ImageGrab
    im=ImageGrab.grab();im.save(p);return im.size

# ---------------------------------------------------------------- stepped engine
import re,json,math,random,bisect,datetime,shutil,numpy as np
from PIL import Image,ImageDraw,ImageFont
g=C.WinDLL('gdi32');k32=C.WinDLL('kernel32');dwm=C.WinDLL('dwmapi')
for f,a,r in[(u.GetDC,[W.HWND],W.HDC),(g.CreateCompatibleDC,[W.HDC],W.HDC),(g.SelectObject,[W.HDC,W.HANDLE],W.HANDLE),(g.BitBlt,[W.HDC]+[C.c_int]*4+[W.HDC,C.c_int,C.c_int,W.DWORD],W.BOOL),
 (u.DefWindowProcW,[W.HWND,W.UINT,W.WPARAM,W.LPARAM],C.c_ssize_t),(u.SetWindowPos,[W.HWND,W.HWND]+[C.c_int]*4+[W.UINT],W.BOOL),(u.PostMessageW,[W.HWND,W.UINT,W.WPARAM,W.LPARAM],W.BOOL),(u.SendMessageW,[W.HWND,W.UINT,W.WPARAM,W.LPARAM],C.c_ssize_t),
 (u.GetWindowLongPtrW,[W.HWND,C.c_int],C.c_ssize_t),(u.SetWindowLongPtrW,[W.HWND,C.c_int,C.c_ssize_t],C.c_ssize_t),(u.SetLayeredWindowAttributes,[W.HWND,W.DWORD,C.c_ubyte,W.DWORD],W.BOOL),(u.DrawIconEx,[W.HDC,C.c_int,C.c_int,W.HANDLE]+[C.c_int]*2+[W.UINT,W.HANDLE,W.UINT],W.BOOL),
 (u.LoadCursorW,[W.HINSTANCE,C.c_void_p],W.HANDLE),(u.SendMessageTimeoutW,[W.HWND,W.UINT,W.WPARAM,W.LPARAM,W.UINT,W.UINT,C.c_void_p],C.c_ssize_t),(u.FindWindowW,[C.c_wchar_p,C.c_wchar_p],W.HWND),(u.IsWindow,[W.HWND],W.BOOL),(u.GetForegroundWindow,[],W.HWND),(u.SetForegroundWindow,[W.HWND],W.BOOL)]:f.argtypes=a;f.restype=r
class BIH(C.Structure):_fields_=[('s',W.DWORD),('w',W.LONG),('h',W.LONG),('pl',W.WORD),('bc',W.WORD),('cm',W.DWORD),('si',W.DWORD),('x',W.LONG),('y',W.LONG),('cu',W.DWORD),('ci',W.DWORD)]
class DIB:
    def __init__(s,w,h):
        s.w,s.h=w,h;s.dc=g.CreateCompatibleDC(None);p=C.c_void_p();b=BIH(40,w,-h,1,32,0,0,0,0,0,0);g.CreateDIBSection.argtypes=[W.HDC,C.c_void_p,W.UINT,C.c_void_p,W.HANDLE,W.DWORD];g.CreateDIBSection.restype=W.HANDLE
        s.bm=g.CreateDIBSection(s.dc,C.byref(b),0,C.byref(p),None,0);g.SelectObject(s.dc,s.bm);s.a=np.ctypeslib.as_array(C.cast(p,C.POINTER(C.c_ubyte)),(h,w,4))
WP=C.WINFUNCTYPE(C.c_ssize_t,W.HWND,W.UINT,W.WPARAM,W.LPARAM)
class WC(C.Structure):_fields_=[('st',W.UINT),('fn',WP),('a',C.c_int),('b',C.c_int),('hi',W.HINSTANCE),('ic',W.HANDLE),('cu',W.HANDLE),('br',W.HANDLE),('mn',C.c_wchar_p),('cn',C.c_wchar_p)]
_wp=WP(lambda h,m,w,l:u.DefWindowProcW(h,m,w,l));_wc=WC(0,_wp,0,0,None,None,None,None,None,'mvlayer');u.RegisterClassW(C.byref(_wc))
u.CreateWindowExW.argtypes=[W.DWORD,C.c_wchar_p,C.c_wchar_p,W.DWORD]+[C.c_int]*4+[W.HWND,W.HANDLE,W.HINSTANCE,C.c_void_p];u.CreateWindowExW.restype=W.HWND
_Z=[1]
class Layer:
    """Click-through per-pixel-alpha real window. below=True sits on the desktop behind every app, else above everything. set(PIL image) or edit .px (premultiplied BGRA as uint32, h x w) and call show(x0,y0,x1,y1) = the only part that is visible"""
    def __init__(s,x,y,w,h,below=False):
        s.x,s.y,s.d,s.below=x,y,DIB(w,h),below;s.px=s.d.a.view(np.uint32)[...,0]
        s.h=u.CreateWindowExW(0x80000|0x20|0x80|0x8000000|(0 if below else 8),'mvlayer','',0x80000000,x,y,w,h,None,None,None,None);s.px[:]=0;s.show(0,0,1,1);u.ShowWindow(s.h,4);s.z()
    def z(s):u.SetWindowPos(s.h,1 if s.below else W.HWND(-1),0,0,0,0,0x13)
    def show(s,x0=0,y0=0,x1=None,y1=None):
        x1=x1 or s.d.w;y1=y1 or s.d.h
        sz=(W.LONG*2)(x1-x0,y1-y0);p0=(W.LONG*2)(x0,y0);p=(W.LONG*2)(s.x+x0,s.y+y0);bl=(C.c_ubyte*4)(0,0,255,1);u.UpdateLayeredWindow(W.HWND(s.h),None,p,sz,W.HDC(s.d.dc),p0,0,bl,2);_Z[0] and s.z()
    def set(s,im):s.px[:]=premul(im);s.show()
def premul(im):
    """PIL image -> premultiplied BGRA uint32 array"""
    a=np.asarray(im.convert('RGBA')).astype(np.uint16);al=a[...,3:4];o=np.empty(a.shape,np.uint8);o[...,0:3]=(a[...,2::-1]*al+127)//255;o[...,3]=al[...,0];return o.view(np.uint32)[...,0].copy()
def pump():
    m=W.MSG()
    while u.PeekMessageW(C.byref(m),None,0,0,1):u.TranslateMessage(C.byref(m));u.DispatchMessageW(C.byref(m))
def alpha(h,a):
    e=u.GetWindowLongPtrW(h,-20);u.SetWindowLongPtrW(h,-20,e|0x80000);u.SetLayeredWindowAttributes(h,0,int(max(0,min(1,a))*255),2)
def close(h):u.PostMessageW(h,16,0,0)
def settle(h,ms=250):
    """wait until window h has handled its input"""
    r=C.c_size_t();u.SendMessageTimeoutW(h,0,0,0,2,ms,C.byref(r)) if h else None
SONG=json.load(open('assets/data/song.json'));L=SONG['lines'];BEATS=SONG['beats']
def line(i):return L[i]
def beat(t):return min(BEATS,key=lambda b:abs(b-t))       # nearest beat
def band(t,i):f=SONG['bands'];return f[max(0,min(len(f)-1,int(t*SONG['fps'])))][i]/255
def feat(n,t):f=SONG[n];return f[max(0,min(len(f)-1,int(t*SONG['fps'])))]
ease=lambda p:4*p**3 if p<.5 else 1-(-2*p+2)**3/2
out=lambda p:1-(1-p)**3

DESK=r'C:\Users\sui\Desktop'
# sui's desktop, the same in every scene: (name, centre x, top y). 'x/' folder, 'x.lnk' program (icon from assets/icons/x.ico), else a file
ICONS=[(n,38+76*c,2+101*r) for c,col in enumerate(('Recycle Bin|Google Chrome.lnk|Discord.lnk|Steam.lnk|Spotify.lnk|Telegram.lnk|foobar2000.lnk|VLC media player.lnk|Anki.lnk|Thunderbird.lnk','Firefox.lnk|Audacity.lnk|OBS Studio.lnk|GIMP.lnk|qBittorrent.lnk|WinRAR.lnk|Notepad++.lnk|Sublime Text.lnk|Everything.lnk','LibreOffice Calc.lnk|LibreOffice Writer.lnk|Krita.lnk|KeePassXC.lnk|Rainmeter.lnk|Winamp.lnk|osu!.lnk','eSheep - Shortcut.lnk|Paint.lnk')) for r,n in enumerate(col.split('|'))]+[
 ('someone like you/',372,20),('uni/',452,20),('screenshots/',532,20),('music/',612,20),('New folder/',372,121),('New folder (2)/',452,121),('New folder (4)/',532,121),('osu skins/',612,121),('gmod/',372,222),('old desktop/',452,222),('scans/',532,222),
 ('rent 2026.xlsx',772,24),('dumplings (mom).docx',858,18),('you.png',938,14),('IMG_1041.jpg',1024,20),('things to sell.ods',776,132),('Screenshot (412).png',862,122),('parking ticket.jpg',944,126),('drafts.zip',860,226),
 ('screenshots2/',1452,20),('phone backup/',1540,12),('msn logs/',1618,24),('taxes/',1702,10),('mom/',1790,20),('DELETE THIS/',1880,12),('flash games/',1548,118),('cover letter.docx',1636,128),('resume_FINAL (2).docx',1722,112),('resume_2024.docx',1800,124),('fonts.zip',1880,114),
 ('voicemail_07.wav',1880,218),('phone.jpg',1800,232),('fridge.jpg',1716,220),('whiteboard.jpg',1880,330),('gmod_addons.rar',1798,340),
 ('todo.txt',360,584),('groceries.txt',442,592),('notes.txt',528,588),('asdf.txt',612,594),('New Text Document (9).txt',698,586),('alts.txt',784,590),
 ('npp.8.6.2.Installer.x64.exe',364,700),('ChromeSetup (3).exe',444,696),('winrar-x64-701.exe',524,704),('rufus-4.6.exe',606,698),('find_you.py',692,702),('test.py',776,696),
 ('esheep_setup.exe',362,808),('backup.bat',444,804),('aaaa.zip',692,810),('wifi.txt',776,804),
 ('lease.pdf',980,884),('lease (signed).pdf',1064,892),('syllabus (3).pdf',1148,882),('taxes_2025.pdf',1234,890),('bus 44.pdf',1318,886),('printme.pdf',1402,894),('habbo.txt',1484,888)]
TEXTS={}                                                                    # what the files hold: assets/pc/files (made by assets/pc/make_files.py), dates in dates.json
def _home():
    """sui's Desktop, Documents, Downloads and Pictures from assets/pc/files, with their dates"""
    R='assets/pc/files/'
    if not os.path.exists(R+'dates.json'):return
    for p,w in json.load(open(R+'dates.json')).items():
        o='C:\\Users\\sui\\'+p.replace('/','\\');w,n=w if isinstance(w,list) else(w,0)
        if os.path.exists(o):continue
        os.makedirs(os.path.dirname(o),exist_ok=True);shutil.copy(R+p,o)
        if n:open(o,'r+b').truncate(n)
        m=datetime.datetime.fromisoformat(w).timestamp();os.utime(o,(m,m))
def fit(wallp):
    """wallpaper as the exact 1920x1080 pixels Windows shows"""
    w=Image.open(wallp).convert('RGB')
    if w.size!=(1920,1080):k=max(1920/w.width,1080/w.height);w=w.resize((math.ceil(w.width*k),math.ceil(w.height*k)),3);x,y=(w.width-1920)//2,(w.height-1080)//2;w=w.crop((x,y,x+1920,y+1080))
    return w
def paper(wallp):
    """set the wallpaper at any time (then mark.paper(wallp) too)"""
    p=f'C:\\Users\\sui\\Pictures\\{os.path.basename(wallp)[:-4]}.bmp';fit(wallp).save(p);wall(p)
def _files(names):
    _home();want={n.split('=')[0].rstrip('/') for n in names}
    for f in os.listdir('assets/pc/files/Desktop') if os.path.exists('assets/pc/files/Desktop') else():
        if f not in want and os.path.exists(DESK+'\\'+f):os.remove(DESK+'\\'+f)
    lnk=[];meta=json.load(open('assets/icons/meta.json')) if os.path.exists('assets/icons/meta.json') else{};q=lambda x:x.replace("'","''")
    for n in names:
        p=DESK+'\\'+n.rstrip('/')
        if n=='Recycle Bin' or n in('Google Chrome.lnk','Firefox.lnk'):continue
        if n.endswith('/'):os.makedirs(p,exist_ok=True)
        elif '=' in n or n.endswith('.lnk'):
            a,b=n.split('=',1) if '=' in n else(n[:-4],(meta.get(n[:-4]) or r'C:\Windows\System32\mspaint.exe').replace('runneradmin','sui'));i=os.path.abspath(f'assets/icons/{a}.ico');lnk.append(f"$s=$w.CreateShortcut('{q(DESK)}\\{q(a)}.lnk');$s.TargetPath='{q(b)}';"+(f"$s.IconLocation='{q(i)},0';" if os.path.exists(i) else'')+'$s.Save()')
        elif not os.path.exists(p):
            im='assets/icons/desk/'+n
            if os.path.exists(im):shutil.copy(im,p)
            elif n in TEXTS:open(p,'w').write(TEXTS[n])
            else:open(p,'wb').write(random.Random(n).randbytes(random.Random(n).randrange(2000,900000)) if not n.endswith(('.txt','.bat','.py')) else b'')
            m=1782000000+random.Random(n+'t').randrange(15900000);os.utime(p,(m,m))
    if lnk:
        f=os.path.join(os.environ['TEMP'],'lnk.ps1');open(f,'w',encoding='utf-8-sig').write('$w=New-Object -Com WScript.Shell\n'+'\n'.join(lnk));r=subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',f],capture_output=True,text=True);r.stderr and print('LNK',r.stderr[:400])
def _assoc():
    """real program icons for file types whose program is not installed on this PC"""
    for x,i in dict(ods='calc',xlsx='calc',csv='calc',docx='writer',odt='writer',zip='rar',rar='rar',wav='vlc',mp3='vlc',m3u='vlc',mp4='vlc',mkv='vlc',flac='vlc',torrent='torrent',log=None).items():
        f=os.path.abspath(f'assets/icons/ext_{i}.ico')
        if not i or not os.path.exists(f):continue
        try:p=winreg.QueryValue(winreg.HKEY_CLASSES_ROOT,'.'+x)
        except OSError:p=''
        if not p:p='sui.'+x;reg('Software\\Classes\\.'+x,'',p,1)
        for q in(p,):reg(f'Software\\Classes\\{q}\\DefaultIcon','',f'{f},0',1)
def quiet():
    """stop what gives the rented PC away and call the account sui"""
    sv='docker MSMQ NetMsmqActivator NetPipeActivator NetTcpActivator NetTcpPortSharing W3SVC WAS AppHostSvc SQLWriter MSDTC WinRM RemoteRegistry vmms vmcompute UALSVC sacsvr vds'
    subprocess.run(['powershell','-NoProfile','-c',f"Stop-Service -Force -NoWait -ErrorAction SilentlyContinue {','.join(sv.split())};Set-MpPreference -DisableRealtimeMonitoring $true -ErrorAction SilentlyContinue"],capture_output=True)
    for n in 'SystemPropertiesAdvanced SystemPropertiesPerformance SystemPropertiesComputerName firefox default-browser-agent AzureArcSysTray ServerManager ServiceFabricLocalClusterManager OpenWith dockerd SecurityHealthSystray SMSvcHost DefenderSessionHelper'.split():subprocess.run(['taskkill','/f','/im',n+'.exe'],capture_output=True)
    for n in('AzureArcSetup','SecurityHealth'):
        try:winreg.DeleteValue(winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,r'SOFTWARE\Microsoft\Windows\CurrentVersion\Run',0,winreg.KEY_SET_VALUE),n)
        except OSError:pass
    subprocess.run(['tzutil','/s','Pacific Standard Time'],capture_output=True);b=r'C:\ProgramData\sui';os.makedirs(b,exist_ok=True)                    # the logon session keeps the runner's name: answer for it
    for n,v in(('whoami','sui-pc\\sui'),('hostname','SUI-PC')):open(f'{b}\\{n}.cmd','w').write('@echo '+v+'\n')
    if b not in os.environ['PATH']:os.environ['PATH']=b+';'+os.environ['PATH']
    os.environ.update(USERNAME='sui',COMPUTERNAME='SUI-PC',USERDOMAIN='SUI-PC');u.SystemParametersInfoW(0x2001,0,None,3)
def desktop(icons=None,wallp='assets/wall.jpg',taskbar_search=False,only=False):
    """1080p, wallpaper, no trace of the runner, sui's profile folders, clean taskbar and sui's whole messy desktop (ICONS), always the same.
    icons: extra names ('x/' folder, 'name=C:\\\\path.exe' shortcut), or (name,x,y) to choose the place; only=True shows just those. Returns the Icons object (move, scatter, shapes)"""
    print('res',res());E=r'Software\Microsoft\Windows\CurrentVersion\Explorer'
    for n in('Desktop','Documents','Pictures','Downloads','Music'):os.makedirs('C:\\Users\\sui\\'+n,exist_ok=True)
    for a,n in(('Desktop','Desktop'),('Personal','Documents'),('My Pictures','Pictures'),('My Music','Music'),('{374DE290-123F-4565-9164-39C4925E467B}','Downloads')):reg(E+r'\User Shell Folders',a,'C:\\Users\\sui\\'+n,2)
    for n,v in dict(HideFileExt=0,TaskbarGlomLevel=0,ShowTaskViewButton=0,TaskbarAnimations=0,IconsOnly=0,ListviewShadow=1,ListviewAlphaSelect=1).items():reg(E+r'\Advanced',n,v)
    reg(r'Software\Microsoft\Windows\Shell\Bags\1\Desktop','FFlags',0x40200220);reg(r'Software\Microsoft\Windows\CurrentVersion\Policies\Explorer','HideSCAVolume',0 if _sound() else 1);reg(E,'EnableAutoTray',0);reg(E.replace('\\Explorer','\\Policies\\Explorer'),'NoDrives',8);reg(r'Software\Classes\CLSID\{B2B4A4D1-2754-4140-A2EB-9A76D9D7CDC6}','System.IsPinnedToNameSpaceTree',0)
    reg(r'Software\Microsoft\Windows\CurrentVersion\Search','SearchboxTaskbarMode',2 if taskbar_search else 0);reg(r'Control Panel\Desktop','PaintDesktopVersion',0);reg(r'Control Panel\Desktop','JPEGImportQuality',100)
    reg(r'Software\Microsoft\Notepad','lfFaceName','Consolas',1);reg(r'Software\Microsoft\Notepad','iPointSize',280);reg(r'Software\Microsoft\Notepad','fWrap',1);reg(r'Software\Microsoft\Notepad','StatusBar',0)
    pub=r'C:\Users\Public\Desktop';[os.remove(pub+'\\'+f) for f in os.listdir(pub) if f.endswith('.lnk') and not f.startswith(('Google Chrome','Firefox'))]
    quiet();_assoc();L_=[] if only else list(ICONS);seen={a[0].rstrip('/') for a in L_};slot=[(x,y) for y in(438,340,239) for x in(266,342,418,494,570,646)]
    for a in icons or []:
        a=(a,) if isinstance(a,str) else tuple(a);n=a[0]
        if n.rstrip('/') in seen or n.split('=')[0]+'.lnk' in seen:continue
        L_.append(a if len(a)==3 else(n,*(slot.pop(0) if slot else(1880,540))));seen.add(n.rstrip('/'))
    if only:[os.remove(pub+'\\'+f) for f in os.listdir(pub) if f.endswith('.lnk') and f not in[a[0] for a in L_]]
    _files([a[0] for a in L_])
    try:_pins()
    except Exception as e:print('PINS',repr(e))
    u.SystemParametersInfoW(0x2002,0,0,3);u.SystemParametersInfoW(0x1003,0,0,3)            # no fades/combobox animation: the engine animates
    a=(W.UINT*2)(8,0);u.SystemParametersInfoW(0x49,8,a,3);u.SetCaretBlinkTime(0xffffffff);paper(wallp)
    subprocess.run('taskkill /f /im explorer.exe',shell=True,capture_output=True);time.sleep(1);subprocess.Popen('explorer.exe')
    for _ in range(60):
        time.sleep(.5)
        if u.FindWindowW('Shell_TrayWnd',None) and u.FindWindowW('Progman',None):break
    _tray();time.sleep(2);e=time.monotonic()+4
    while time.monotonic()<e:
        h=u.FindWindowW('#32770','System Properties');h and subprocess.run(['taskkill','/f','/im','SystemPropertiesPerformance.exe'],capture_output=True);time.sleep(.1)
    for z in wins():
        if z[2].startswith('qBittorrent') and os.path.exists(r'C:\pc'):u.ShowWindow(z[0],0)            # only its tray icon
    try:print('mark',_nomark());SHN=C.WinDLL('shell32').SHChangeNotify;SHN(0x8000000,0,None,None);wall(f'C:\\Users\\sui\\Pictures\\{os.path.basename(wallp)[:-4]}.bmp');u.RedrawWindow(None,None,None,0x85)
    except Exception as e:print('MARK',repr(e))
    hide_runner();ic=Icons([(re.sub(r'\.lnk$','',n.split('=')[0]).rstrip('/'),x,y) for n,x,y in L_]);return ic
PINS=[('Google Chrome',r'C:\Program Files\Google\Chrome\Application\chrome.exe'),('File Explorer',r'C:\Windows\explorer.exe'),('Discord',''),('Spotify',''),('Steam',''),('foobar2000',''),('Notepad++','')]
def _pins():
    """taskbar: the programs sui uses, pinned with their real icons (Windows' own layout policy, read when explorer starts)"""
    meta=json.load(open('assets/icons/meta.json'));b=r'C:\ProgramData\sui\apps';os.makedirs(b,exist_ok=True);sm=r'C:\ProgramData\Microsoft\Windows\Start Menu\Programs';ps=['$w=New-Object -Com WScript.Shell'];x=''
    for n,t in PINS:
        t=t or meta[n].replace('runneradmin','sui')
        if not os.path.exists(t):shutil.copy(r'C:\Windows\System32\write.exe',f'{b}\\{n}.exe');t=f'{b}\\{n}.exe'      # not installed in this run: the icon still needs something to point at
        i=os.path.abspath(f'assets/icons/{n}.ico');ps.append(f"$s=$w.CreateShortcut('{sm}\\{n}.lnk');$s.TargetPath='{t}';"+(f"$s.IconLocation='{i},0';" if os.path.exists(i) else '')+'$s.Save()');x+=f'<taskbar:DesktopApp DesktopApplicationLinkPath="{sm}\\{n}.lnk"/>'
    f=os.path.join(os.environ['TEMP'],'pins.ps1');open(f,'w',encoding='utf-8-sig').write('\n'.join(ps));subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',f],capture_output=True)
    l=r'C:\ProgramData\sui\layout.xml';m='http://schemas.microsoft.com/Start/2014/';open(l,'w').write(f'<?xml version="1.0" encoding="utf-8"?><LayoutModificationTemplate xmlns="{m}LayoutModification" xmlns:defaultlayout="{m}FullDefaultLayout" xmlns:start="{m}StartLayout" xmlns:taskbar="{m}TaskbarLayout" Version="1"><CustomTaskbarLayoutCollection PinListPlacement="Replace"><defaultlayout:TaskbarLayout><taskbar:TaskbarPinList>{x}</taskbar:TaskbarPinList></defaultlayout:TaskbarLayout></CustomTaskbarLayoutCollection></LayoutModificationTemplate>')
    for r_ in(winreg.HKEY_CURRENT_USER,winreg.HKEY_LOCAL_MACHINE):reg(r'Software\Policies\Microsoft\Windows\Explorer','StartLayoutFile',l,2,r_);reg(r'Software\Policies\Microsoft\Windows\Explorer','LockedStartLayout',1,root=r_)
TRAY=[('Everything.exe',r'C:\pc\Everything\Everything.exe -startup'),('Rainmeter.exe',r'C:\pc\Rainmeter\Rainmeter.exe'),('qbittorrent.exe',r'C:\pc\qBittorrent\qbittorrent.exe --no-splash'),('AutoHotkeyU64.exe',r'C:\pc\AutoHotkey\AutoHotkeyU64.exe C:\pc\AutoHotkey\keys.ahk')]
def _tray():
    """real small programs with their icon next to the clock (C:\\pc, put there by assets/pc/setup.py)"""
    if not os.path.exists(r'C:\pc\Everything'):return
    d=os.path.expandvars(r'%APPDATA%\qBittorrent');os.makedirs(d,exist_ok=True)
    if not os.path.exists(d+r'\qBittorrent.ini'):open(d+r'\qBittorrent.ini','w').write('[LegalNotice]\nAccepted=true\n[GUI]\nStartUpWindowState=Hidden\n[Preferences]\nGeneral\\Locale=en\nGeneral\\SystrayEnabled=true\nGeneral\\StartMinimized=true\nGeneral\\CloseToTray=true\nAdvanced\\trackerPort=9000\nGeneral\\CustomUIThemePath=\n[Application]\nGUI\\Notifications\\Enabled=false\n')
    r=subprocess.run(['tasklist','/fo','csv','/nh'],capture_output=True,text=True).stdout.lower()
    for n,c in TRAY:
        if n.lower() not in r and os.path.exists(c.split('.exe')[0]+'.exe'):subprocess.Popen(c,stdin=-3,stdout=-3,stderr=-3,creationflags=8)
def _nomark():
    """the rented PC writes 'Test Mode, Windows Server 2022, Build ...' into the corner of the desktop itself (so also into Task View): blank these words where explorer keeps them"""
    pr=u.FindWindowW('Progman',None);pid=W.DWORD();u.GetWindowThreadProcessId(pr,C.byref(pid));q=k32.OpenProcess(0x438,0,pid.value);n=0
    class MB(C.Structure):_fields_=[('base',C.c_ulonglong),('ab',C.c_ulonglong),('ap',W.DWORD),('pa',W.WORD),('size',C.c_ulonglong),('st',W.DWORD),('pr',W.DWORD),('ty',W.DWORD)]
    k32.VirtualQueryEx.argtypes=[W.HANDLE,C.c_ulonglong,C.c_void_p,C.c_size_t];k32.VirtualQueryEx.restype=C.c_size_t;k32.VirtualProtectEx.argtypes=[W.HANDLE,C.c_ulonglong,C.c_size_t,W.DWORD,C.c_void_p]
    rd,wr=C.WinDLL('kernel32').ReadProcessMemory,C.WinDLL('kernel32').WriteProcessMemory
    for f in(rd,wr):f.argtypes=[W.HANDLE,C.c_ulonglong,C.c_void_p,C.c_size_t,C.c_void_p]
    T=[x.encode('utf-16le') for x in('Test Mode','Windows Server 2022 Datacenter','Windows Server 2022','Build %','%ws Build %','Evaluation copy.','%WINDOWS_LONG%')];a=0;m=MB()
    while a<0x7fffffff0000 and k32.VirtualQueryEx(q,a,C.byref(m),C.sizeof(m)):
        a=m.base+m.size
        if m.st!=0x1000 or m.pr&0x101 or m.size>1<<27 or m.pr in(0x10,):continue
        b=C.create_string_buffer(m.size);g_=C.c_size_t()
        if not rd(q,m.base,b,m.size,C.byref(g_)):continue
        v=b.raw
        for t in T:
            i=v.find(t)
            while i>=0:
                e=i+len(t)
                if t.startswith('Build'.encode('utf-16le')) or b'%\0w' in t:                                  # a format: end the text at its first letter
                    z=b' \0'*(len(t)//2-1)+b' \0'
                    while v[e:e+2] not in(b'\0\0',b'') and 32<=v[e]<127 and v[e+1]==0 and e-i<80:e+=2;z+=b' \0'
                else:z=b' \0'*(len(t)//2)
                o=W.DWORD();ok=k32.VirtualProtectEx(q,m.base+i,len(z),8 if m.ty!=0x20000 else 4,C.byref(o));w=wr(q,m.base+i,z,len(z),None);k32.VirtualProtectEx(q,m.base+i,len(z),o.value,C.byref(o));n+=bool(w)
                if not w:print('MARK',t.decode('utf-16le'),hex(m.base+i),hex(m.ty),ok,C.GetLastError())
                i=v.find(t,e)
    k32.CloseHandle(W.HANDLE(q));return n
def _sound():
    """is there a sound device?"""
    try:return winreg.QueryInfoKey(winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,r'SOFTWARE\Microsoft\Windows\CurrentVersion\MMDevices\Audio\Render',0,winreg.KEY_READ|0x100))[0]>0 and 'RUNNING' in subprocess.run('sc query Audiosrv',capture_output=True,text=True).stdout
    except OSError:return False
class Icons:
    """the real desktop icons. ic.names; ic.home = [(centre x, centre y)]; ic.move(i,x,y); ic.to(points); ic.mix(A,B,p) for tweens: s.tween(a,b,lambda p:ic.mix(ic.home,ic.heart(960,480,380),ease(p))).
    Shapes (one point per icon, matched so that paths are short): ic.heart(cx,cy,r), ic.moon(cx,cy,r), ic.ring(cx,cy,r), ic.text('97%',cx,cy,height), each with fill=True/False; ic.scatter(seed); ic.jitter(pts,px,seed)"""
    def __init__(s,home=()):
        s.h=None;e=time.monotonic()+30
        while time.monotonic()<e:
            for top in[u.FindWindowW('Progman',None)]+[z for z in _tops('WorkerW')]:
                v=u.FindWindowExW(top,None,'SHELLDLL_DefView',None);s.h=v and u.FindWindowExW(v,None,'SysListView32',None)
                if s.h:break
            if s.h and u.SendMessageW(s.h,0x1004,0,0)>=len(home):break
            time.sleep(.3)
        p=W.DWORD();u.GetWindowThreadProcessId(s.h,C.byref(p));k32.OpenProcess.restype=W.HANDLE;k32.VirtualAllocEx.argtypes=[W.HANDLE,C.c_void_p,C.c_size_t,W.DWORD,W.DWORD];k32.VirtualAllocEx.restype=C.c_void_p
        for f in(k32.ReadProcessMemory,k32.WriteProcessMemory):f.argtypes=[W.HANDLE,C.c_void_p,C.c_void_p,C.c_size_t,C.c_void_p]
        s.p=k32.OpenProcess(0x38,0,p.value);s.m=k32.VirtualAllocEx(s.p,None,4096,0x3000,4)
        st=u.GetWindowLongPtrW(s.h,-16)
        if st&0x100:u.SetWindowLongPtrW(s.h,-16,st&~0x100)
        u.SendMessageW(s.h,0x1036,0x80000,0);s.names=s.list();w={n:(x,y) for n,x,y in home}
        for n in w:n in s.names or print('ICON MISSING',n)
        s.home=[(w[n][0],w[n][1]+24) if n in w else None for n in s.names];P=[q for q in s.home if q];r=random.Random(5)
        free=[(x,y) for x in range(38,1900,76) for y in range(26,980,101) if not(840<x<1900 and 560<y<880 or 1520<x and y>880) and all(abs(x-a)>60 or abs(y-b)>80 for a,b in P)];r.shuffle(free)
        s.home=[q or(free.pop() if free else(r.uniform(320,1880),r.uniform(26,960))) for q in s.home]      # files put on the desktop by a scene: free places, then on top of each other
        for _ in range(2):s.to(s.home);time.sleep(.4)
        s.cur=list(s.home)
    def list(s):
        class LI(C.Structure):_fields_=[('mask',W.UINT),('i',C.c_int),('sub',C.c_int),('st',W.UINT),('sm',W.UINT),('txt',C.c_void_p),('n',C.c_int),('im',C.c_int),('lp',C.c_void_p),('r',C.c_byte*32)]
        o=[]
        for i in range(u.SendMessageW(s.h,0x1004,0,0)):
            q=LI(1,i,0,0,0,s.m+256,260);k32.WriteProcessMemory(s.p,s.m,C.byref(q),C.sizeof(q),None);u.SendMessageW(s.h,0x1073,i,s.m);b=C.create_unicode_buffer(260);k32.ReadProcessMemory(s.p,s.m+256,b,520,None);o.append(b.value)
        return o
    def i(s,name):return s.names.index(name)
    def move(s,i,x,y):
        i=s.i(i) if isinstance(i,str) else i;q=(W.LONG*2)(round(x)-24,round(y)-24);k32.WriteProcessMemory(s.p,s.m+1024,q,8,None);u.SendMessageW(s.h,0x1031,i,s.m+1024)
    def to(s,pts):
        u.SendMessageW(s.h,11,0,0)
        for i,(x,y) in enumerate(pts):s.move(i,x,y)
        u.SendMessageW(s.h,11,1,0);u.InvalidateRect(W.HWND(s.h),None,1);r=C.c_size_t();u.SendMessageTimeoutW(s.h,0,0,0,2,300,C.byref(r));s.cur=list(pts)
    def mix(s,A,B,p):s.to([(a[0]+(b[0]-a[0])*p,a[1]+(b[1]-a[1])*p) for a,b in zip(A,B)])
    def scatter(s,seed=1):r=random.Random(seed);return[(r.uniform(30,1890),r.uniform(30,980)) for _ in s.names]
    def jitter(s,pts,px,seed):r=random.Random(seed);return[(x+r.uniform(-px,px),y+r.uniform(-px,px)) for x,y in pts]
    def _shape(s,mask,poly,fill):
        n=len(s.names)
        if fill:
            lo,hi=4,400
            for _ in range(24):
                g_=(lo+hi)/2;P=[(x,y) for a,y in enumerate(np.arange(24,1010,g_*.9)) for x in np.arange(30+(a%2)*g_/2,1890,g_) if mask.getpixel((int(x),int(y)))];lo,hi=(g_,hi) if len(P)>=n else(lo,g_)
            P=[(x,y) for a,y in enumerate(np.arange(24,1010,lo*.9)) for x in np.arange(30+(a%2)*lo/2,1890,lo) if mask.getpixel((int(x),int(y)))];P=[P[int(i*len(P)/n)] for i in range(n)]
        else:
            q=np.array(poly+poly[:1],float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];e=np.linspace(0,d[-1],n,endpoint=False);P=list(zip(np.interp(e,d,q[:,0]),np.interp(e,d,q[:,1])))
        return s._match(P)
    def _match(s,P):
        n=len(s.names);D=np.array([[math.hypot(a[0]-b[0],a[1]-b[1]) for b in P] for a in s.home]);o=[None]*n
        for _ in range(n):i,j=divmod(int(D.argmin()),n);o[i]=tuple(map(float,P[j]));D[i,:]=1e9;D[:,j]=1e9
        for _ in range(4):                                                  # untangle: swap pairs that shorten the way
            for i in range(n):
                for j in range(i):
                    a,b,c,d_=s.home[i],s.home[j],o[i],o[j]
                    if math.dist(a,d_)+math.dist(b,c)<math.dist(a,c)+math.dist(b,d_)-1e-6:o[i],o[j]=d_,c
        return o
    def _poly(s,q,fill):m=Image.new('1',(1920,1080));ImageDraw.Draw(m).polygon([tuple(x) for x in q],fill=1);return s._shape(m,q,fill)
    def heart(s,cx=960,cy=480,r=400,fill=False):return s._poly([(cx+r*math.sin(a)**3,cy-r/16*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))) for a in np.linspace(0,2*math.pi,400,endpoint=False)],fill)
    def ring(s,cx=960,cy=500,r=400,fill=False):return s._poly([(cx+r*math.cos(a),cy+r*math.sin(a)) for a in np.linspace(0,2*math.pi,400,endpoint=False)],fill)
    def moon(s,cx=960,cy=500,r=420,fill=True):
        """waning crescent, open to the right"""
        A=np.linspace(math.radians(50),math.radians(310),200);k=.35*r;x0=r*math.cos(A[0]);y0=r*math.sin(A[0]);R=math.hypot(x0-k,y0);b=math.atan2(y0,x0-k)
        return s._poly([(cx+r*math.cos(a),cy+r*math.sin(a)) for a in A]+[(cx+k+R*math.cos(a),cy+R*math.sin(a)) for a in np.linspace(2*math.pi-b,b,200)],fill)
    def text(s,t,cx=960,cy=480,h=620,font='segoeuil.ttf'):
        """icons spaced along the strokes; readable up to about 3 characters"""
        m=Image.new('1',(1920,1080));ImageDraw.Draw(m).text((cx,cy),t,font=ImageFont.truetype(font,h),fill=1,anchor='mm');q=np.argwhere(np.asarray(m)[::4,::4])[:,::-1]*4.;n=len(s.names);I=[0];d=np.full(len(q),1e18)
        for _ in range(n-1):d=np.minimum(d,((q-q[I[-1]])**2).sum(1));I.append(int(d.argmax()))
        return s._match([tuple(q[i]) for i in I])
def _tops(c):
    h=None
    while h:=u.FindWindowExW(None,h,c,None):yield h
def hide_runner():
    for h,c,t,_ in wins():
        if 'hosted-compute-agent' in t or 'provjobd' in t or 'actions-runner' in t.lower() or t=='Server Manager':u.ShowWindow(h,0)
_CLK=None
def _pin():
    if _CLK:
        n=datetime.datetime.now()
        if (n.strftime('%H:%M'),n.day)!=_CLK:clock(*_CLK)
def clock(hhmm,day=24):
    """set the local clock (24/25 Dec 2026). Show.run holds it at that minute until the next clock(): s.at(t,lambda:clock('02:48',25)) to move on"""
    global _CLK
    class ST(C.Structure):_fields_=[(n,W.WORD) for n in('y','mo','dw','d','h','mi','s','ms')]
    if _CLK is None:                                                         # the host would put the real time back mid-take
        subprocess.run('sc config vmictimesync start= disabled & net stop vmictimesync & net stop w32time',shell=True,capture_output=True);a,b=time.time(),time.monotonic()
        def back():n=datetime.datetime.fromtimestamp(a+time.monotonic()-b);k32.SetLocalTime(C.byref(ST(n.year,n.month,0,n.day,n.hour,n.minute,n.second,0)))
        import atexit;atexit.register(back)
    H,M=map(int,hhmm.split(':'));_CLK=(hhmm,day);k32.SetLocalTime(C.byref(ST(2026,12,0,day,H,M,5,0)));u.SendMessageTimeoutW(0xffff,0x1e,0,0,2,200,None)
_GAP='walk run sleep fire black burn sit eat look graze alien'.split()
class Sheep:
    """eSheep pets. n(t) sheep walk the taskbar; each arrives at the time it is added and pops out (kill animation) when n drops. From the 25th on they pile up in the corners, from the 89th everywhere (up to 200+). New ones run in from the sides or fall near the screen edges, so nothing drops across the window being read.
    Everything is a function of t alone (the whole song is simulated at start), so takes that share n (default flock) join without a jump. mode(t,i): None/'walk' = natural life (walks, turns, sits, yawns, sleeps, eats), or 'run','sleep','fire' (keeps burning),'burn' (burns up to a crisp),'black','sit','eat','look','graze'.
    rects(t) -> [(x,y,w,h),...] visible window frames, front first: every 4th sheep (or those where on(i)) lands on a top edge, walks it, rides when it moves, falls when it goes. rects must depend on t only.
    put(t0,t1,x,y,frames,fps,flip) scripted extra sprite (x,y numbers or fn(t)); ufo(t0,t1,(x,y),(x,y)). sheet='assets/esheep64_snow.png' is the winter pack."""
    def __init__(s,n=None,size=64,mode=None,ground=1040,rects=None,on=None,sheet='assets/esheep64.png'):
        im=Image.open(sheet).convert('RGBA');a=np.array(im);k=(a[...,0]>240)&(a[...,1]<20)&(a[...,2]>240);a[k]=0;im=Image.fromarray(a);s.sz=size;s.k=size/40
        def cell(q):                                                        # even pixels at any size, hard edge
            z=np.array(q.resize((size*5,size*5),0).convert('RGBa').resize((size,size),4).convert('RGBA'));z[...,3]=(z[...,3]>127)*255;z[z[...,3]==0]=0;return Image.fromarray(z)
        s.im=[cell(im.crop((x*40,y*40,x*40+40,y*40+40))) for y in range(im.height//40) for x in range(16)]
        s.sp=[tuple((p,p>>24>0) for p in(premul(x),premul(x.transpose(0)))) for x in s.im]
        s.n,s.mode,s.G=n or flock,mode,ground;s.l=Layer(0,0,1920,ground);s.last=None;s.ex=[];s.rects=rects;s.on=on or(lambda i:i%4==1);s.rc={}
        s.life={};c=0;s.end=178.4
        for f in range(int(s.end*60)):
            m=max(0,int(s.n(f/60)))
            for i in range(c,m):s.life.setdefault(i,[]).append([f/60,1e9])
            for i in range(m,c):s.life[i][-1][1]=f/60
            c=m
        s.heap={};s.seg={}
    BASE=24;F={}                                                            # F: own modes, s.F={'ash':[144,145]}
    def _heap(s,i):
        """resting place of heap sheep i: rolls down the side of the mound until it is supported"""
        if i<s.BASE:return None
        for j in range(s.BASE+len(s.heap),i+1):
            r=random.Random(j*31+7);w,q=s.sz*.72,s.sz*.60;c=r.choices((70,1850,640,1290),(5,5)+((0,0) if j<s.BASE+64 else(4,4)))[0];x=min(1920-s.sz,max(0,c+r.gauss(0,1)*(50+3*(j-s.BASE)**.75)-s.sz/2))
            def top(x):return max([0]+[y+q*math.sqrt(max(0,1-((x-X)/w)**2)) for X,y in s.heap.values() if abs(x-X)<w])
            y=top(x)
            for _ in range(60):
                b=min((top(x+d),abs(d),x+d) for d in(-9,-4,4,9) if 0<=x+d<=1920-s.sz)
                if b[0]>=y-.5:break
                y,x=b[0],b[2]
            s.heap[j]=(x,y)
        return s.heap[i]
    def _act(s,r,m,x,still):
        """one behaviour: (duration, speed, dir, frames, fps, loop-from); frame<0 = mirrored"""
        d=r.choice((-1,1));w=1920-s.sz;d=1 if x<90 else -1 if x>w-90 else d;k=s.k
        if m in(None,'walk'):
            m='run' if (q:=r.random())<.06 else 'walk' if q<.62 else 'sit' if q<.74 else 'look' if q<.82 else 'eat' if q<.9 else 'sleep' if q<.97 else 'graze'
            if still:m=r.choice(('sit','sit','sleep','front','look','graze','back','legs'))
        if still and m in('run','black'):still=False
        if m in('walk','run','black'):
            v=(k*r.uniform(15,24) if m=='walk' else k*r.uniform(85,120))*(0 if still else 1);T=r.uniform(3,9) if m=='walk' else r.uniform(1.2,3);T=min(T,max(.1,(w-x if d>0 else x)/max(1,v)))
            return T,v*d,d,dict(walk=[2,3],run=[4,5],black=[155,154])[m],dict(walk=5,run=10,black=10)[m],0
        if m in s.F:return 999,0,d,s.F[m],10,0
        F,fps,lp,T=dict(burn=([134,134,135,135,136,137,138,139,140,141,142,143,144,145],10,12,999),sleep=([3,107,108,107,108,107,31,32,33]+[0]*5+[1]*5,5,9,r.uniform(6,16)),sit=([3,9,10,34,34,34,34,34,35,34,34,34,34,34,34,35,36,36,35],5,3,r.uniform(3,8)),front=([10]*9+[101,102,101],5,0,r.uniform(3,9)),look=([6,78,78,78,79,80,79,78,78,78],6,1,r.uniform(1.6,4)),
            graze=([3,6,7,8,8,7,8,8],5,1,r.uniform(3,7)),eat=([6,6,58,59,59,60,61,60,61],3.3,5,r.uniform(3,6)),fire=([135,136,137,138,137,138],10,2,999),back=([13],5,0,r.uniform(4,12)),legs=([99,100],4,0,r.uniform(4,12)),alien=([166,167,168],5,0,5))[m]
        return T,0,d,F,fps,lp
    def _plan(s,i,k,t0,x,y,till,key=0):
        """list of [t0,x,y,v,dir,frames,fps,loop] from t0 to till"""
        o=[];t=t0;hp=i>=s.BASE;d0=0;f=s.mode;md=lambda t:(f(t,i) if f else None);m=md(t);r=random.Random(f'{i},{k},{key}');nm=0
        while t<till:
            T,v,d,F,fps,lp=s._act(r,m,x,hp);w=1920-s.sz
            if d0 and d!=d0 and v and m in(None,'walk'):
                o.append([t,x,y,0,d0,[3,9,10,10,-9,-3],10,5]);t+=.5          # turn round through the camera
            e=t+T;c=t
            if f:                                                       # a change of mode cuts the behaviour short
                q=math.ceil(c*30)/30
                while q<min(e,till) and md(q)==m:q+=1/30
                if q<min(e,till):e=q;m=md(q)
            o.append([t,x,y,v,d,F,fps,lp]);x=min(w,max(0,x+v*(e-t)));y=0 if v else y;hp=hp and not v;t=e;d0=d if v else 0
        return o
    G_=1500
    def _fall(s,h):return math.sqrt(2*h/s.G_)
    def _sim(s,i,k):
        """whole life k of sheep i: list of plan segments, or per-tick list while on windows"""
        if (i,k) in s.seg:return s.seg[i,k]
        b,e=s.life[i][k];till=min(e+1,s.end+1);r=random.Random(i*7919+3+k);x=r.uniform(0,1920-s.sz);y=0;hp=s._heap(i)
        if hp:x,y=hp
        o=[];tick=[]
        if s.rects and s.on(i):
            R=s._rects(min(s.end,b+.45)) or s._rects(b)
            if R:q=r.choice(R);x=q[0]+r.uniform(.1,.8)*max(1,q[2]-s.sz)
            tick,b,x=s._ride(i,b,x,till,r);o=s._plan(i,k,b,x,0,till,1);land=b
        elif b<=.02:o=s._plan(i,k,0,x,y,till);land=0
        elif not hp and r.random()<.75:                                       # runs in from the nearer side, then lives on
            d=r.choice((-1,1));x=-s.sz if d>0 else 1920;v=s.k*r.uniform(85,120)*d;T=(s.sz+r.uniform(40,520))/abs(v);land=b;o=[[b,x,0,v,d,[4,5],10,0]]+s._plan(i,k,b+T,x+v*T,0,till)
        else:
            x=x if hp else r.choice((r.uniform(0,130),r.uniform(1726,1920-s.sz)));land=b+s._fall(s.G+s.sz-y)
            o=[[b,x,y,0,1,[42,42,43,43,42,42,44,44],12,0],[land,x,y,0,1,r.choice(([49,13,12,6],[48,48,47,47,10],[133,49,13,12,6])),7,3]];o+=s._plan(i,k,land+.65,x,y,till)
        s.seg[i,k]=(o,tick,land);return s.seg[i,k]
    def _rects(s,t):
        f=round(t*60)
        if f not in s.rc:s.rc[f]=[tuple(q[:4]) for q in s.rects(f/60)]
        return s.rc[f]
    def _ride(s,i,b,x,till,r):
        f=math.ceil(b*60-1e-6);y=-s.sz;vy=0;on=None;tick=[];d=r.choice((-1,1));act=None;c=s.sz/2
        while f/60<till:
            R=s._rects(min(f/60,s.end))
            if on:
                n=min(R,key=lambda q:abs(q[0]-on[0])+abs(q[1]-on[1])+abs(q[2]-on[2]),default=None)
                if n is None or abs(n[0]-on[0])+abs(n[1]-on[1])+abs(n[2]-on[2])>160:on=None;vy=0
                else:
                    x+=n[0]-on[0];on=n;y=n[1]-s.sz
                    if act is None or f>=act[0]:
                        q=r.random();act=(f+int(r.uniform(90,400)),'walk') if q<.6 else (f+int(r.uniform(90,260)),r.choice(('look','sit','sleep','eat')));A=s._act(r,act[1] if act[1]!='walk' else 'graze',900,True) if act[1]!='walk' else (0,0,0,[2,3],5,0);st=f
                    v=0
                    if act[1]=='walk':
                        v=s.k*19*d
                        if not n[0]-c*.4<=x+v/60<=n[0]+n[2]-s.sz+c*.4:d=-d;v=0
                    x+=v/60;F,fps,lp=A[3],A[4],A[5];j=int((f-st)/60*fps);j=j if j<len(F) else lp+(j-lp)%(len(F)-lp);tick.append((x,y,F[j],d))
            if not on:
                vy+=s.G_/60;y1=y+vy/60;hit=None
                for z,q in enumerate(R):
                    if q[0]<=x+c<=q[0]+q[2] and y+s.sz<=q[1]+2<=y1+s.sz+2 and q[1]>60 and not any(p[0]<x+c<p[0]+p[2] and p[1]<q[1]<p[1]+p[3] for p in R[:z]):
                        if hit is None or q[1]<hit[1]:hit=q
                y=y1
                if hit:on=hit;y=hit[1]-s.sz;act=(f+30,'land');A=(0,0,0,[49,13,12,6],8,3);st=f
                elif y>=s.G-s.sz:return tick,f/60,x
                tick.append((x,y,42+(f//5)%3,1))
            f+=1
        return tick,till,x
    def put(s,t0,t1,x,y,frames,fps=5,flip=False):s.ex.append((t0,t1,x,y,frames,fps,flip));return s
    def ufo(s,t0,t1,a,b,light=True):
        q=lambda t:ease(min(1,max(0,(t-t0)/(t1-t0))));return s.put(t0,t1,lambda t:a[0]+(b[0]-a[0])*q(t),lambda t:a[1]+(b[1]-a[1])*q(t)+math.sin(t*3)*9,[162,163,164,165] if light else [158,159,160,161],8)
    def at(s,i,t):
        """(x,y,frame,flip,opacity) of sheep i, y = top of the sprite; None if it is not there"""
        for k,(b,e) in enumerate(s.life.get(i,())):
            if b<=t<e+.8:
                o,tick,land=s._sim(i,k);t_=min(t,e);f=round((t_-b)*60)
                if f<len(tick):x,y,fr,d=tick[f]
                else:
                    q=o[max(0,bisect.bisect_right([a[0] for a in o],t_+1e-7)-1)];u_=t_-q[0];F=q[5];j=int(u_*q[6]);j=j if j<len(F) else q[7]+(j-q[7])%(len(F)-q[7]);fr=F[j];d=q[4];x=q[1]+q[3]*u_;h=q[2]
                    if q[3] and i>=s.BASE:h0=s._heap(i)[1];h=max(0,h0-900*(t_-q[0])**2) if q is next((a for a in o if a[3]),0) else 0
                    y=s.G-s.sz-h
                    if t_<land:y=min(y,-s.sz+s.G_/2*(t_-b)**2)
                fl=(d>0)!=(154<=abs(fr)<=157);fl=fl!=(fr<0)
                if t>=e:fr=3 if t<e+.1 else 96
                return x,y,abs(fr),fl,1 if t<e else 1-(t-e)/.8
    def _blit(s,x,y,fr,fl,op=1):
        x,y=round(x),round(y);x0,y0,x1,y1=max(0,x),max(0,y),min(1920,x+s.sz),min(s.G,y+s.sz)
        if x1<=x0 or y1<=y0:return
        p,m=s.sp[fr][1 if fl else 0]
        if op<1:c=(p.view(np.uint8).reshape(*p.shape,4)*max(0,op)).astype(np.uint8);p=c.view(np.uint32)[...,0]
        np.copyto(s.l.px[y0:y1,x0:x1],p[y0-y:y1-y,x0-x:x1-x],where=m[y0-y:y1-y,x0-x:x1-x]);b=s.bb;s.bb=(min(b[0],x0),min(b[1],y0),max(b[2],x1),max(b[3],y1))
    def draw(s,t):
        if s.last:a=s.last;s.l.px[a[1]:a[3],a[0]:a[2]]=0
        s.bb=(1920,s.G,0,0);I=sorted(s.life,key=lambda i:(i<s.BASE,i if i<s.BASE else -i))
        for i in I:
            q=s.at(i,t)
            if q:s._blit(*q)
        for a,b,x,y,F,fps,fl in s.ex:
            if a<=t<b:s._blit(x(t) if callable(x) else x,y(t) if callable(y) else y,F[int((t-a)*fps)%len(F)],fl)
        s.last=s.bb if s.bb[2] else None;s.l.show(*(s.last or(0,0,1,1)))
def flock(t):
    """the story's sheep count for the whole song: one till the first drop, a few by the breakdown, a crowd at the second, 120 at the collapse, one asleep after it"""
    K=((0,1),(24.1,1),(24.2,2),(47,4),(70,6),(81.8,6),(100,10),(116.5,16),(117.65,16),(128,32),(141,56),(152,88),(162.5,120),(163.7,120),(163.75,1),(999,1));i=bisect.bisect_right([k[0] for k in K],t)-1
    a,b=K[max(0,i)],K[min(len(K)-1,i+1)];return int(a[1]+(b[1]-a[1])*(t-a[0])/max(1e-6,b[0]-a[0]))
class Visualizer:
    """Rainmeter-style bars on the desktop, behind every app"""
    def __init__(s,x=850,y=590,w=1040,title='someone like you',artist='suigetsu'):
        s.w,s.l=w,Layer(x,y,w,270,True);im=Image.new('RGBA',(w,270));d=ImageDraw.Draw(im)
        d.text((2,166),title.upper(),font=ImageFont.truetype('assets/Montserrat-SemiBold.ttf',46),fill='white');d.text((3,224),artist.upper(),font=ImageFont.truetype('assets/Montserrat-Regular.ttf',27),fill='white');s.l.set(im)
    def draw(s,t):
        n=64;p=s.w/n;s.l.px[:153]=0
        for i in range(n):h=2+band(t,i)*150;s.l.px[int(152-h):153,int(i*p):int(i*p+p-6)+1]=0xffffffff
        s.l.show()
class Mark:
    """covers the runner's bottom-right 'Test Mode' text with the same pixels of the wallpaper (always add it)"""
    def __init__(s,wallp='assets/wall.jpg',text=True):s.l=Layer(1600,984,320,56,True);s.paper(wallp)
    def paper(s,wallp):s.l.set(fit(wallp).crop((1600,984,1920,1040)));return s
    def draw(s,t):_Z[0] and s.l.z()
class Nag:
    def __init__(s):
        s.l=Layer(1540,930,360,80);im=Image.new('RGBA',(360,80));d=ImageDraw.Draw(im);c=(255,255,255,120);d.text((12,8),'Activate Windows',font=ImageFont.truetype('segoeui.ttf',20),fill=c);d.text((12,38),'Go to Settings to activate Windows.',font=ImageFont.truetype('segoeui.ttf',15),fill=c);s.l.set(im)
    def draw(s,t):_Z[0] and s.l.z()
class Show:
    """s=Show(t0,t1); s.at(t,fn) once; s.tween(a,b,fn(p)) every frame; s.type(line_or_str,...); s.cursor([(t,x,y),...]); s.open/close/drag; s.add(widget); s.run()"""
    def __init__(s,t0,t1):s.t0,s.t1,s.ev,s.tw,s.wd,s.cur,s.dn=t0,t1,[],[],[],[],[];s.fx,s.fz,s.st,s.op=[],[],[],[]
    def at(s,t,fn,settle=.03):s.ev.append((t,len(s.ev),fn,settle));return s
    def tween(s,a,b,fn):s.tw.append((a,b,fn,[0]));return s
    def add(s,*w):s.wd+=w;return s
    def cursor(s,k):s.cur+=k;return s
    def click(s,t,x,y,dbl=False):
        s.dn.append((t,t+.09));f=lambda:(move(x,y),_m(2),_m(4),dbl and(_m(2),_m(4)));return s.at(t,f,.08)
    def type(s,what,t0=None,t1=None,sub=lambda w:w,sep=' ',before=None):
        """what=lyric id: each word is typed across its sung span. what=str: typed evenly t0..t1"""
        n=0
        if t0 is None:
            for i,w in enumerate(line(what)['words']):
                x=(sep if i else'')+sub(w['w']);W_=line(what)['words'];nx=W_[i+1]['t0'] if i+1<len(W_) else w['t1']+.1;dt=max(.004,min((w['t1']-w['t0'])*.75,(nx-w['t0'])*.9)/len(x))
                for j,c in enumerate(x):s.at(w['t0']-.02+j*dt,lambda c=c:ch(c),.012)
        else:
            for j,c in enumerate(what):s.at(t0+(t1-t0)*j/max(1,len(what)),lambda c=c:ch(c),.012)
        return s
    def open(s,t,h,x=None,y=None,w=None,ht=None,d=.13):
        """fade a prepared (alpha 0) window in at t, raised and focused"""
        s.op.append(h);s.at(t,lambda:(tab(h,True),x is not None and place(h,x,y,w,ht),u.SetWindowPos(h,0,0,0,0,0,0x43),front(h)),.04);return s.tween(t,t+d,lambda p:alpha(h,.12+.88*out(p)))
    def close(s,t,h,d=.1):s.tween(t,t+d,lambda p:alpha(h,1-p));return s.at(t+d+.001,lambda:u.ShowWindow(h,0))
    def drag(s,t0,t1,h,x1,y1):
        o={}
        def f(p):
            if not o:r=W.RECT();u.GetWindowRect(h,C.byref(r));o.update(x=r.left,y=r.top)
            e=ease(p);u.SetWindowPos(h,None,int(o['x']+(x1-7-o['x'])*e),int(o['y']+(y1-o['y'])*e),0,0,0x15)
        return s.tween(t0,t1,f)
    def post(s,a,b,fn):
        """per-frame effect on the finished picture (cursor included) for a<=t<b: fn(img,p), img = H x W x 3 RGB uint8, edit in place or return a new one. Ready-made: rgbsplit, invert, black, white, shake"""
        s.fx.append((a,b,fn));return s
    def freeze(s,a,b):"""hold the frame of time a until b (events and programs go on underneath)""";s.fz.append((a,b));return s
    def select(s,t0,t1,x0,y0,x1,y1):
        """press at x0,y0, drag to x1,y1, release: selects text; the cursor follows a straight line"""
        s.cursor([(t0,x0,y0),(t1,x1,y1)]);s.st.append((t0,t1));s.at(t0,lambda:(move(x0,y0),_m(2)),.04);return s.at(t1,lambda:(move(x1,y1),_m(4)),.04)
    def msg(s,t,h,**k):"""show a prepared msgbox() at t""";return s.open(t,h,d=.03,**k)
    def toast(s,t,title,text='',dur=4,app='Messages',icon=None,image=None):
        """real Windows toast (slides in by itself, about 5 frames), gone after dur seconds of video"""
        PS.start();return s.at(t,lambda:toast(title,text,app,icon,image),.02).at(t+dur,lambda:PS("[Windows.UI.Notifications.ToastNotificationManager]::History.Clear('%s')"%q_(app)),.02)
    def edit(s,t,h,name):"""put file `name` of explorer window h (or h='desktop') into rename mode at t; then s.type(...) and '\\n'""";PS.start();return s.at(t,lambda:shell_edit(h,name),.1)
    def rename(s,t0,t1,h,old,new):"""rename in place, typed evenly over t0..t1; give new without its extension if old has one""";s.edit(t0,h,old);return s.type(new+'\n',t0+.034,t1)
    def hang(s,t,h):"""window h really stops responding at t: '(Not Responding)', white film (video time stands still while Windows notices, ~8 s real). End it with s.kill or s.unhang""";return s.at(t,lambda:hang(h),.05)
    def unhang(s,t,h):return s.at(t,lambda:hang(h,False),.1)
    def kill(s,t,h):"""end the program of window h (also a hung one), like End task""";return s.at(t,lambda:hang(h,'kill'),.2)
    def pos(s,t):
        k=s.cur
        if not k:return None
        i=max(0,bisect.bisect_right([a[0] for a in k],t)-1)
        if i>=len(k)-1 or t<k[0][0]:return k[i][1:3]
        a,b=k[i],k[i+1];q=(t-a[0])/(b[0]-a[0]);e=ease(q);dx,dy=b[1]-a[1],b[2]-a[2];c=0 if any(x<=t<y for x,y in s.st) else math.sin(q*math.pi)*.06*(1 if i%2 else -1);return a[1]+dx*e-dy*c,a[2]+dy*e+dx*c
    def run(s,out_='out/take.mp4',fps=60,stills=None):
        """env FPS / STILLS='t,t,..' / FROM / TO override"""
        fps=int(os.environ.get('FPS') or fps);a,b=float(os.environ.get('FROM') or s.t0),float(os.environ.get('TO') or s.t1);S=[float(x) for x in(os.environ.get('STILLS') or'').split(',') if x];os.makedirs('out',exist_ok=True)
        s.cur.sort(key=lambda k:k[0]);s.ev.sort(key=lambda e:e[:2]);d=DIB(1920,1080);scr=u.GetDC(None);arrow=u.LoadCursorW(None,32512)
        class CI(C.Structure):_fields_=[('cb',W.DWORD),('fl',W.DWORD),('h',W.HANDLE),('p',W.POINT)]
        class II(C.Structure):_fields_=[('ic',W.BOOL),('x',W.DWORD),('y',W.DWORD),('m',W.HANDLE),('c',W.HANDLE)]
        ff=None
        if not S:
            ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','1920x1080','-r',str(fps),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int','-c:v','libx264','-preset','ultrafast','-crf','6','-pix_fmt','yuv444p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',out_],stdin=-1,creationflags=0x4000)
            free,full=queue.Queue(),queue.Queue();[free.put(np.empty((1080,1920,4),np.uint8)) for _ in range(16)];dead=[]
            def feed():
                while(x:=full.get()) is not None:
                    try:ff.stdin.write(x)
                    except OSError as e:dead.append(e)
                    free.put(x)
            th=threading.Thread(target=feed);th.start()
        F0,F1=round(s.t0*fps),round(s.t1*fps);T=time.monotonic();ei=0;n=0;tl=S and[round(x*fps) for x in S];hide_runner();base=np.empty((1080,1920,4),np.uint8);P=[0]*5;[tab(h,False) for h in s.op];pc=time.perf_counter;hold={};busy=1
        try:dup=Dup.get()
        except OSError as e:print(e);dup=None
        for f in range(F0,F1):
            t=f/fps
            if t>=b or(S and f>max(tl)):break
            need=(f in tl) if S else a-1e-6<=t<b;fz=next((x for x in s.fz if x[0]-1e-6<=t<x[1]),None);c0=pc()
            if fz and fz not in hold and(need or any(fz[0]<=x/fps<fz[1] for x in tl or[]) or(not S and fz[0]<b and fz[1]>a)):grab_=True
            else:grab_=need and not fz
            w=0
            while ei<len(s.ev) and s.ev[ei][0]<=t+1e-6:
                try:s.ev[ei][2]()
                except Exception as e:print('EVENT',s.ev[ei][0],repr(e))
                w+=s.ev[ei][3];ei+=1
            for A,B,fn,done in s.tw:
                if A<=t<=B or(t>B and not done[0]):
                    busy=1
                    try:fn(min(1,max(0,(t-A)/max(1e-6,B-A))))
                    except Exception as e:print('TWEEN',A,repr(e))
                    done[0]=t>=B
            p=s.pos(t)
            if p:move(*p)
            c1=pc()
            if grab_:
                _pin()
                _Z[0]=w or busy or n%16==0                                      # put the layers back in order only when something may have moved
                for x in s.wd:x.draw(t)
                unadmin()
            pump();c2=pc()
            if w:time.sleep(min(.6,w))
            if not need and not grab_:continue
            if grab_:
                if w or n<2:dwm.DwmFlush()
                dwm.DwmFlush();busy=0;c3=pc()
                if dup:
                    try:dup.read(base);d.a[:]=base
                    except OSError as e:
                        print('SCREEN',t,e)
                        try:dup=Dup.get(True);dup.read(base);d.a[:]=base
                        except OSError:dup=None
                if not dup:g.BitBlt(d.dc,0,0,1920,1080,scr,0,0,0xCC0020)
                if p:
                    c=CI(C.sizeof(CI));u.GetCursorInfo(C.byref(c));h=c.h or arrow;i=II();u.GetIconInfo(W.HANDLE(h),C.byref(i));u.DrawIconEx(d.dc,int(p[0])-i.x,int(p[1])-i.y,h,0,0,0,None,3)
                    for o in(i.m,i.c):o and g.DeleteObject(W.HANDLE(o))
                g.GdiFlush()
                if fz:hold[fz]=d.a.copy()
            else:c3=pc()
            if not need:continue
            if fz:d.a[:]=hold[fz]
            c4=pc();v=d.a[...,2::-1]
            for A,B,fn in s.fx:
                if A-1e-6<=t<B:
                    r=fn(v,(t-A)/(B-A))
                    if isinstance(r,np.ndarray) and r is not v:v[:]=r
            if S:Image.fromarray(v.copy()).save(f'out/s{t:07.2f}.png')
            else:x=free.get();x[:]=d.a;full.put(x)
            n+=1;c5=pc()
            for i_,q in enumerate((c1-c0,c2-c1,c3-c2,c4-c3,c5-c4)):P[i_]+=q
        if ff:full.put(None);th.join();ff.stdin.close();ff.wait();dead and print('ENCODER',dead[0])
        if not S:open(os.path.join(os.path.dirname(out_) or '.','span.txt'),'w').write(f'{max(F0,math.ceil(a*fps-1e-3))} {max(F0,math.ceil(a*fps-1e-3))+n} {fps}')      # render_all.sh names the take after it
        print(f'{n} frames in {time.monotonic()-T:.1f}s = {(time.monotonic()-T)/max(1,n)*1000:.0f} ms each: '+' '.join(f'{k} {q/max(1,n)*1000:.0f}' for k,q in zip(('events','layers','settle','grab','encode'),P)))
def rgbsplit(px=12,noise=0):"""s.post(a,b,rgbsplit(16)): red and blue pulled apart, fading out over the span""";return lambda v,p:(lambda k:np.stack((np.roll(v[...,0],-k,1),v[...,1],np.roll(v[...,2],k,1)),2))(int(px*(1-p)**1.5)+1)
def invert(v,p):v[:]=255-v
def black(v,p):v[:]=0
def white(v,p):v[:]=255
def shake(px=10):return lambda v,p:np.roll(v,(round(math.sin(p*61)*px*(1-p)),round(math.cos(p*47)*px*(1-p))),(0,1))
def unadmin():
    """drop 'Administrator: ' from console titles"""
    h=u.FindWindowW('#32770','System Properties');h and subprocess.run(['taskkill','/f','/im','SystemPropertiesPerformance.exe'],capture_output=True);h=None      # the runner's paging file nag
    while h:=u.FindWindowExW(None,h,'ConsoleWindowClass',None):
        t=C.create_unicode_buffer(300);u.GetWindowTextW(h,t,300)
        if t.value.startswith('Administrator: '):u.SetWindowTextW(h,t.value[15:])
TABS=['https://www.timeanddate.com/worldclock/','https://pypi.org/project/opencv-python/','https://www.recipetineats.com/egg-fried-rice/','https://www.imdb.com/title/tt0109424/','https://github.com/Adrianotiger/desktopPet','https://kingcounty.gov/en/dept/metro','https://www.last.fm/','https://seattle.craigslist.org/search/roo','https://news.ycombinator.com/','https://osu.ppy.sh/','https://archive.org/','https://www.rarlab.com/download.htm','https://www.voidtools.com/','https://letterboxd.com/','https://itch.io/','https://neocities.org/browse','https://www.foobar2000.org/','https://en.wikipedia.org/wiki/Counting_sheep','https://en.wikipedia.org/wiki/Neko_(software)','https://moodle.org/','https://www.speedtest.net/','https://www.nhs.uk/live-well/sleep-and-tiredness/','https://www.gutenberg.org/','https://genius.com/','https://rateyourmusic.com/','https://www.flightradar24.com/','https://weather.com/']
def _merge(a,b):
    """b over a, dict in dict"""
    for k,v in b.items():a[k]=_merge(a[k],v) if isinstance(v,dict) and isinstance(a.get(k),dict) else v
    return a
def profile(d,prefs=None,bar=True):
    """fill the Chrome user data folder d with sui's profile (assets/chrome: bookmarks, site icons, three weeks of history). Files that are already there win"""
    P=d+'\\Default';os.makedirs(P,exist_ok=True)
    for f in('Bookmarks','Favicons','History'):
        if os.path.exists('assets/chrome/'+f) and not os.path.exists(P+'\\'+f):shutil.copy('assets/chrome/'+f,P+'\\'+f)
    no=dict(notifications=2,geolocation=2,federated_identity_api=2)
    base=dict(bookmark_bar=dict(show_on_all_tabs=bar,show_apps_shortcut=False,show_tab_groups=False),browser=dict(has_seen_welcome_page=True,check_default_browser=False,default_browser_infobar_declined_count=5,custom_chrome_frame=True),signin=dict(allowed=False,allowed_on_next_startup=False),
     profile=dict(name='sui',avatar_index=26,exit_type='Normal',exited_cleanly=True,default_content_setting_values=no,created_by_version='118.0.5993.89'),privacy_sandbox=dict(m1=dict(consent_decision_made=True,eea_notice_acknowledged=True,row_notice_acknowledged=True,topics_enabled=False,fledge_enabled=False,ad_measurement_enabled=False)),
     translate=dict(enabled=False),credentials_enable_service=False,intl=dict(accept_languages='en-US,en',selected_languages='en-US,en'),download=dict(default_directory=r'C:\Users\sui\Downloads',prompt_for_download=False),session=dict(restore_on_startup=5),tab_search=dict(pinned_to_tabstrip=False),side_panel=dict(companion_pinned=False),glic=dict(pinned_to_tabstrip=False,completed_fre=0))
    try:old=json.load(open(P+'\\Preferences',encoding='utf8'))
    except (OSError,ValueError):old={}
    if not os.path.exists(P+'\\Secure Preferences') or prefs:json.dump(_merge(_merge(base,old),prefs or{}),open(P+'\\Preferences','w',encoding='utf8'))
    if not os.path.exists(d+'\\Local State'):json.dump(dict(browser=dict(enabled_labs_experiments=[]),profile=dict(info_cache=dict(Default=dict(name='sui',is_using_default_name=False,is_using_default_avatar=True,avatar_icon='chrome://theme/IDR_PROFILE_AVATAR_26')),last_used='Default',last_active_profiles=['Default'],picker_shown=True)),open(d+'\\Local State','w'))
def _nogoogle(port,s=6):
    """google.com asks PCs like this one to download Chrome, inside Chrome: answer it once (it remembers)"""
    import urllib.request,websocket
    e=time.monotonic()+s
    while time.monotonic()<e:
        for t in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json',timeout=3)):
            if t['type']!='page' or '//www.google.' not in t['url']:continue
            w=websocket.create_connection(t['webSocketDebuggerUrl'],timeout=4);w.send(json.dumps(dict(id=1,method='Runtime.evaluate',params=dict(returnByValue=True,expression="(()=>{let b=[...document.querySelectorAll('button,[role=button],a')].find(e=>/^Don.t use Chrome$/i.test((e.innerText||'').trim()));if(b)b.click();return b?2:document.readyState=='complete'?1:0})()"))));r=json.loads(w.recv())['result']['result'].get('value');w.close()
            if r==2:time.sleep(.5);return
        time.sleep(.4)
def chrome(url,x,y,w,h,port=0,extra=(),tabs=0,bar=True,prefs=None):
    """sui's Chrome: bookmarks bar, site icons and history, no first-run, sign-in, automation or 'managed' noise; returns hwnd. tabs=12 opens that many real tabs from TABS behind url (or give a list of urls); bar=False hides the bookmarks bar; prefs={...} = extra Chrome preferences"""
    k=winreg.HKEY_LOCAL_MACHINE;subprocess.run(['reg','delete',r'HKLM\SOFTWARE\Policies\Google\Chrome','/f'],capture_output=True)       # a policy shows as "managed by your organization"
    port=port or random.randrange(20000,30000);d=f'C:\\Users\\sui\\chrome{port}'
    try:profile(d,prefs,bar)
    except Exception as e:print('PROFILE',repr(e))
    C.windll.kernel32.SetFileAttributesW(d,2);ex=[];off=['Translate','PrivacySandboxSettings4','MediaRouter','OptimizationHints','GlobalMediaControls','CalculateNativeWinOcclusion','DefaultBrowserPromptRefresh','ChromeWhatsNewUI','Glic','TabGroupsSaveV2Promo']
    for a in extra:
        if a.startswith('--disable-features='):off+=[f for f in a.split('=',1)[1].split(',') if f not in off]
        else:ex.append(a)
    more=TABS[:tabs] if isinstance(tabs,int) else list(tabs);old={z[0] for z in wins()}
    subprocess.Popen([r'C:\Program Files\Google\Chrome\Application\chrome.exe','--no-first-run','--no-default-browser-check','--test-type','--lang=en-US','--hide-crash-restore-bubble','--propagate-iph-for-testing','--disable-search-engine-choice-screen','--disable-features='+','.join(off),f'--user-data-dir={d}',f'--remote-debugging-port={port}','--remote-allow-origins=*',*(() if any(a.startswith('--host-resolver-rules') for a in ex) else('--host-resolver-rules=MAP ogs.google.com ~NOTFOUND',)),f'--window-position={x},{y}',f'--window-size={w},{h}',*ex,'--new-window',url,*more])
    for _ in range(150):
        time.sleep(.2)
        for z in wins():
            if z[0] not in old and z[1]=='Chrome_WidgetWin_1':
                time.sleep(2);place(z[0],x,y,w,h)
                if '//www.google.' in url and '/maps' not in url:
                    try:_nogoogle(port)
                    except Exception as e:print('GOOGLE',repr(e))
                return z[0]
    raise SystemExit('chrome did not open')
def app(cmd,match,x=None,y=None,w=None,h=None,**k):
    """start a program, return its new window's handle, placed and invisible-ready (call alpha(h,0))"""
    old={z[0] for z in wins()};subprocess.Popen(cmd,**k);e=time.monotonic()+40
    while time.monotonic()<e:
        time.sleep(.2)
        for z in wins():
            if z[0] not in old and match.lower() in(z[1]+'|'+z[2]).lower():
                time.sleep(.6);x is not None and place(z[0],x,y,w,h);return z[0]
    raise SystemExit(f'no window {match}\n'+'\n'.join(map(str,wins())))
# ---------------------------------------------------------------- real dialogs, toasts, explorer, hangs
import threading,queue
u.FindWindowExW.argtypes=[W.HWND,W.HWND,C.c_wchar_p,C.c_wchar_p];u.FindWindowExW.restype=W.HWND;u.SetWindowTextW.argtypes=[W.HWND,C.c_wchar_p];u.GetWindowTextW.argtypes=[W.HWND,C.c_wchar_p,C.c_int];u.MessageBoxW.argtypes=[W.HWND,C.c_wchar_p,C.c_wchar_p,W.UINT];u.IsHungAppWindow.argtypes=[W.HWND];u.GetWindowThreadProcessId.argtypes=[W.HWND,C.c_void_p];u.FindWindowW.restype=W.HWND
def q_(x):return x.replace("'","''")
class _PS:
    """one hidden PowerShell kept running for COM and WinRT; PS('code') waits for it and returns its output"""
    def __init__(s):s.p=None
    def start(s):
        if s.p:return
        s.p=subprocess.Popen(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-Command','-'],stdin=-1,stdout=-1,stderr=subprocess.STDOUT,text=True,encoding='utf8',creationflags=0x8000000)
        s("[Console]::OutputEncoding=[Text.Encoding]::UTF8;[void][Windows.UI.Notifications.ToastNotificationManager,Windows.UI.Notifications,ContentType=WindowsRuntime];[void][Windows.Data.Xml.Dom.XmlDocument,Windows.Data.Xml.Dom,ContentType=WindowsRuntime];$sh=New-Object -Com Shell.Application")
    def __call__(s,code):
        s.start();import base64;b=base64.b64encode(code.encode()).decode();s.p.stdin.write(f"try{{. ([scriptblock]::Create([Text.Encoding]::UTF8.GetString([Convert]::FromBase64String('{b}'))))}}catch{{'ERR '+$_}};'<<ok>>'\n");s.p.stdin.flush();o=[]
        for l in s.p.stdout:
            if '<<ok>>' in l:break
            o.append(l.rstrip())
        if any(x.startswith('ERR') for x in o):print('PS',o[:3])
        return '\n'.join(o)
PS=_PS()
def toast(title,text='',app='Messages',icon=None,image=None):
    k=r'Software\Classes\AppUserModelId'+'\\'+app;reg(k,'DisplayName',app,1);icon and reg(k,'IconUri',os.path.abspath(icon),1);reg(r'Control Panel\Accessibility','MessageDuration',300)
    from xml.sax.saxutils import escape as e
    x=f'<toast duration="long"><visual><binding template="ToastGeneric"><text>{e(title)}</text>'+''.join(f'<text>{e(l)}</text>' for l in text.split('\n') if l)+(f'<image src="file:///{os.path.abspath(image)}"/>' if image else'')+'</binding></visual><audio silent="true"/></toast>'
    PS(f"$x=New-Object Windows.Data.Xml.Dom.XmlDocument;$x.LoadXml('{q_(x)}');[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier('{q_(app)}').Show((New-Object Windows.UI.Notifications.ToastNotification $x))")
    e=time.monotonic()+3
    while time.monotonic()<e and not u.FindWindowW('Windows.UI.Core.CoreWindow','New notification'):time.sleep(.01)
def msgbox(text,title='sui',x=None,y=None,flags=0x40):
    """real MessageBox, prepared invisible; s.msg(t,h) shows it. flags: 0x10 error 0x20 question 0x30 warning 0x40 info, +1 OK/Cancel +4 Yes/No +5 Retry/Cancel. A click or Enter really closes it"""
    old={z[0] for z in wins()};threading.Thread(target=lambda:u.MessageBoxW(u.CreateWindowExW(0x80,"mvlayer","",0x80000000,0,0,1,1,None,None,None,None),text,title,flags),daemon=True).start();e=time.monotonic()+10
    while time.monotonic()<e:
        for z in wins():
            if z[0] not in old and z[1]=='#32770' and z[2]==title:
                alpha(z[0],0);x is not None and u.SetWindowPos(z[0],None,int(x),int(y),0,0,0x15);return z[0]
        time.sleep(.01)
    raise SystemExit('no msgbox '+title)
def console(cmd,title,x,y,w,h,font=28,face='Consolas',cwd='C:\\Users\\sui',color=None):
    """console window with a big font, prepared at the given size: console('cmd /k prompt $P$G & cls','find_you.bat',300,600,980,400). color='0c' = cmd colours. '/k' keeps it open for typing"""
    k='Console';old={}
    gw=font*.55;reg(k,'FaceName',face,1);reg(k,'FontFamily',54);reg(k,'FontWeight',400);reg(k,'FontSize',font<<16);c,r=int((w-18)/gw),int((h-32)/font);reg(k,'WindowSize',r<<16|c);reg(k,'ScreenBufferSize',max(r,999)<<16|c);color and reg(k,'ScreenColors',int(color,16))
    b={z[0] for z in wins()};subprocess.Popen(f'cmd /c start "{title}" /d "{cwd}" {cmd}',creationflags=0x8000000);e=time.monotonic()+20;o=None
    while time.monotonic()<e and not o:
        time.sleep(.1);o=next((z[0] for z in wins() if z[0] not in b and z[1]=='ConsoleWindowClass'),None)
    if not o:raise SystemExit('no console '+title)
    time.sleep(.6);alpha(o,0);place(o,x,y,w,h);reg(k,'FontSize',16<<16);reg(k,'ScreenColors',7);reg(k,'WindowSize',30<<16|120);reg(k,'ScreenBufferSize',9001<<16|120);unadmin();return o
def explorer(path,x,y,w,h,view=None,icon=None):
    """real Explorer window of a folder, invisible-ready. view 1 icons 3 list 4 details 6 tiles; icon = icon size in px"""
    o=app(['explorer.exe',os.path.abspath(path)],'CabinetWClass',x,y,w,h);alpha(o,0);time.sleep(.5)
    if view:PS(f"$z=0;$d=$({_sw(o)}).Document;$d.CurrentViewMode={view};"+(f"$d.IconSize={icon}" if icon else''))
    return o
def _sw(h):return "$sh.Windows().FindWindowSW(0,0,8,[ref]$z,1)" if h=='desktop' else f"$sh.Windows()|?{{$_.HWND -eq {h}}}|select -First 1"
def shell_edit(h,name):
    front(u.FindWindowW('Progman',None) if h=='desktop' else h)
    PS(f"$z=0;$d=$({_sw(h)}).Document;$i=$d.Folder.ParseName('{q_(name)}');$d.SelectItem($i,29);$d.SelectItem($i,3)");time.sleep(.15)
def shell_select(h,*names):
    """select files in an Explorer window (or 'desktop')"""
    PS(f"$z=0;$d=$({_sw(h)}).Document;"+';'.join(f"$d.SelectItem($d.Folder.ParseName('{q_(n)}'),{29 if i==0 else 1})" for i,n in enumerate(names)))
def hang(h,on=True):
    p=W.DWORD();u.GetWindowThreadProcessId(h,C.byref(p));q=k32.OpenProcess(0x800,0,p.value);nt=C.WinDLL('ntdll')
    if on=='kill':return k32.TerminateProcess(W.HANDLE(k32.OpenProcess(1,0,p.value)),0)
    if not on:nt.NtResumeProcess(W.HANDLE(q));return time.sleep(1)
    front(h);r=W.RECT();u.GetWindowRect(h,C.byref(r));o=W.POINT();u.GetCursorPos(C.byref(o))
    for _ in range(3):                                                       # a program frozen while idle never counts as hung: freeze it while it works off a pile of messages
        for _ in range(4000):u.PostMessageW(h,0x84,0,0)
        nt.NtSuspendProcess(W.HANDLE(q));e=time.monotonic()+7
        while time.monotonic()<e:
            click((r.left+r.right)//2,r.top+12);move(o.x,o.y);pump();time.sleep(.3)
            if any(z[1]=='Ghost' for z in wins()):return time.sleep(1.5)
        nt.NtResumeProcess(W.HANDLE(q));time.sleep(.5)
    print('HANG failed',h)
class _Tabs:
    """taskbar buttons: a prepared window has none until s.open()"""
    def __init__(s):s.p=None
    def __call__(s,h,on):
        try:
            if s.p is None:
                G=lambda a,b:(C.c_ubyte*16).from_buffer_copy(__import__('uuid').UUID(a).bytes_le);o=C.WinDLL('ole32');o.CoInitialize(None);s.p=C.c_void_p();o.CoCreateInstance(G('56FDF344-FD6D-11d0-958A-006097C9A090',0),None,1,G('56FDF342-FD6D-11d0-958A-006097C9A090',0),C.byref(s.p));s.v=C.cast(C.cast(s.p,C.POINTER(C.c_void_p))[0],C.POINTER(C.c_void_p));C.WINFUNCTYPE(C.c_long,C.c_void_p)(s.v[3])(s.p)
            C.WINFUNCTYPE(C.c_long,C.c_void_p,W.HWND)(s.v[4 if on else 5])(s.p,h)
        except Exception as e:print('TABS',repr(e))
tab=_Tabs()
class Dup:
    """fast screen reader (DXGI desktop duplication); Dup.read(buffer) fills a 1080 x 1920 x 4 BGRA array with the newest composed frame"""
    one=None
    @classmethod
    def get(c,new=False):
        if c.one and new:c.one.m(c.one.du,2,[]);c.one=None
        if not c.one:c.one=c()
        c.one.first=True;return c.one
    def __init__(s):
        import uuid;V=C.c_void_p;s.G=lambda a:(C.c_ubyte*16).from_buffer_copy(uuid.UUID(a).bytes_le);d3=C.WinDLL('d3d11');s.dev,s.ctx=V(),V();r=-1
        for kind in(1,5):
            r=d3.D3D11CreateDevice(None,kind,None,0x20,None,0,7,C.byref(s.dev),None,C.byref(s.ctx))
            if r>=0:
                try:s._open();return
                except OSError as e:r=e
        raise OSError(f'duplication: {r}')
    def m(s,o,i,types,*a):
        f=C.WINFUNCTYPE(C.c_long,C.c_void_p,*types)(C.cast(C.cast(o,C.POINTER(C.c_void_p))[0],C.POINTER(C.c_void_p))[i]);return f(o,*a)
    def ck(s,r,w):
        if r<0:raise OSError(f'{w} {r&0xffffffff:#x}')
    def _open(s):
        V=C.c_void_p;P=C.POINTER(V);a,b,c,o1,s.du=V(),V(),V(),V(),V()
        s.ck(s.m(s.dev,0,[V,P],s.G('54ec77fa-1377-44e6-8c32-88fd5f44c84c'),C.byref(a)),'dxgidevice');s.ck(s.m(a,7,[P],C.byref(b)),'adapter');s.ck(s.m(b,7,[W.UINT,P],0,C.byref(c)),'output');s.ck(s.m(c,0,[V,P],s.G('00cddea8-939b-4b83-a340-a685226666cc'),C.byref(o1)),'output1');s.ck(s.m(o1,22,[V,P],s.dev,C.byref(s.du)),'DuplicateOutput')
        q=(W.UINT*9)();C.WINFUNCTYPE(None,V,V)(C.cast(C.cast(s.du,P)[0],P)[7])(s.du,q);s.sysmem=q[8]
        td=(W.UINT*11)(1920,1080,1,1,87,1,0,3,0,0x20000,0);s.st=V();s.ck(s.m(s.dev,5,[V,V,P],td,None,C.byref(s.st)),'staging');s.first=True
    def read(s,dst,wait=0):
        """False when nothing on screen changed since the last read"""
        V=C.c_void_p;P=C.POINTER(V);inf=(C.c_ubyte*64)();r_=V();new=False
        while 1:
            r=s.m(s.du,8,[W.UINT,V,P],2000 if s.first else wait,inf,C.byref(r_))
            if r&0xffffffff==0x887A0027:break
            s.ck(r,'acquire')
            if C.cast(inf,C.POINTER(C.c_int64))[0] or s.first:t=V();s.ck(s.m(r_,0,[V,P],s.G('6f15aaf2-d208-4e89-9ab4-489535d34f9c'),C.byref(t)),'tex');C.WINFUNCTYPE(None,V,V,V)(C.cast(C.cast(s.ctx,P)[0],P)[47])(s.ctx,s.st,t);s.m(t,2,[]);new=True
            s.first=False;s.m(r_,2,[]);s.m(s.du,14,[]);wait=0
        if not new:return False
        class MS(C.Structure):_fields_=[('p',V),('row',W.UINT),('dep',W.UINT)]
        ms=MS();s.ck(s.m(s.ctx,14,[V,W.UINT,W.UINT,W.UINT,V],s.st,0,1,0,C.byref(ms)),'map')
        if ms.row==7680:C.memmove(dst.ctypes.data,ms.p,7680*1080)
        else:np.copyto(dst,np.ctypeslib.as_array(C.cast(ms.p,C.POINTER(C.c_ubyte)),(1080,ms.row))[:,:7680].reshape(1080,1920,4))
        C.WINFUNCTYPE(None,V,V,W.UINT)(C.cast(C.cast(s.ctx,P)[0],P)[15])(s.ctx,s.st,0);return True
__all__=[n for n in dir() if not n.startswith("__")]                 # helpers with one underscore too
import builtins;[setattr(builtins,n,globals()[n]) for n in('_k','_m','_Z','_sw','_tops','_rects') if n in globals()]     # ...and through your own s5_lib, whose `import *` would drop them
