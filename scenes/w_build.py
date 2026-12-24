"""World agent: makes pc.zip = C:\\pc, small real programs for the tray"""
import subprocess,os,shutil,glob,json,urllib.request,re
P=r'C:\pc';os.makedirs(P,exist_ok=True);os.makedirs('out',exist_ok=True);T=os.environ['TEMP']
def dl(u,f):
    r=subprocess.run(['curl.exe','-fsSL','--retry','4','-o',f,u],capture_output=True,text=True);print(u,r.returncode,os.path.exists(f) and os.path.getsize(f),r.stderr[:200],flush=True);return f
def gh(repo,pat):
    j=json.loads(subprocess.run(['curl.exe','-fsSL','-H','Authorization: Bearer '+os.environ.get('GH_TOKEN',''),f'https://api.github.com/repos/{repo}/releases?per_page=15'],capture_output=True,text=True).stdout or '[]')
    for x in j:
        if x['prerelease']:continue
        for a in x['assets']:
            if re.search(pat,a['name']):return a['browser_download_url']
    print('none',repo,pat,len(j))
def z(f,d):r=subprocess.run(['7z','x','-y',f'-o{P}\\{d}',f],capture_output=True,text=True);print(d,r.returncode,r.stdout[-200:] if r.returncode else os.listdir(P+'\\'+d)[:12],flush=True)
def go(f,*a):
    try:f(*a)
    except Exception as e:print('ERR',a,repr(e),flush=True)
go(lambda:z(dl('https://www.voidtools.com/Everything-1.4.1.1026.x64.zip',T+r'\ev.zip'),'Everything'))
def qb():
    subprocess.run('choco install -y --no-progress qbittorrent rainmeter sharex autohotkey.install flux keepassxc',shell=True)
    for b in('qBittorrent','Rainmeter','ShareX','AutoHotkey','KeePassXC'):
        for a in(r'C:\Program Files',r'C:\Program Files (x86)'):
            if os.path.exists(a+'\\'+b):shutil.copytree(a+'\\'+b,P+'\\'+b,dirs_exist_ok=True);print(b,os.listdir(P+'\\'+b)[:30])
    for f in glob.glob(os.path.expandvars(r'%LOCALAPPDATA%\FluxSoftware\**\*.exe'),recursive=True)+glob.glob(os.path.expandvars(r'%LOCALAPPDATA%\Programs\*')):print(f)
go(qb)
go(lambda:dl('https://download.vb-audio.com/Download_CABLE/VBCABLE_Driver_Pack45.zip',P+r'\vbcable.zip'))
go(lambda:os.path.getsize(P+r'\vbcable.zip')>1e5 or dl('https://download.vb-audio.com/Download_CABLE/VBCABLE_Driver_Pack43.zip',P+r'\vbcable.zip'))
for x in glob.glob(P+r'\qBittorrent\translations')+glob.glob(P+r'\*\$PLUGINSDIR'):shutil.rmtree(x,ignore_errors=True)
for x in glob.glob(P+r'\qBittorrent\*.pdb'):os.remove(x)
subprocess.run('dir /s /-c C:\\pc | findstr /c:"File(s)"',shell=True)
print(subprocess.run('dir C:\\pc /b & dir "%LOCALAPPDATA%\\Discord" & dir "C:\\Program Files (x86)\\Steam"',shell=True,capture_output=True,text=True).stdout)
subprocess.run(['7z','a','-mx=5','out\\pc.zip',P+'\\*'],stdout=-3);print(os.path.getsize('out/pc.zip'))
