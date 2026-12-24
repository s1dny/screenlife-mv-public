import subprocess,os,sys
def r(c):
    for k in 1,2,3:
        try:
            q=subprocess.run(c,shell=True,timeout=200).returncode;print(c[:90],q,flush=True)
            if not q:return
        except subprocess.TimeoutExpired:print('TIMEOUT',c[:90],flush=True)
os.makedirs(r'C:\dl',exist_ok=True);os.chdir(r'C:\dl')
G='https://github.com/'
r(f'curl.exe -sfL --max-time 120 -o l.zip {G}luanti-org/luanti/releases/download/5.18.1/luanti-5.18.1-win64.zip')
r(f'curl.exe -sfL --max-time 120 -o m.7z {G}pal1000/mesa-dist-win/releases/download/26.3.2/mesa3d-26.3.2-release-msvc.7z')
r(r'7z x -y l.zip -oC:\dl\lt >nul & 7z x -y m.7z -oC:\dl\mesa x64 >nul')
d=os.listdir(r'C:\dl\lt')[0];os.rename('C:\\dl\\lt\\'+d,r'C:\luanti')
r(r'copy /y C:\dl\mesa\x64\*.dll C:\luanti\bin\ >nul')
r(rf'git clone -q --depth 1 {G}luanti-org/minetest_game C:\luanti\games\minetest_game')
r(f'curl.exe -sfL --max-time 120 -o v.7z {G}shinchiro/mpv-winbuild-cmake/releases/download/20261210/mpv-x86_64-20261210-git-afd386480c.7z')
r(r'7z x -y v.7z -oC:\mpv >nul')
import glob
for p in glob.glob(r'C:\Program Files\Google\Chrome\Application\*\vulkan-1.dll')[:1]:r(f'copy /y "{p}" C:\\mpv\\ >nul')
print(len(os.listdir(r'C:\luanti\bin')),os.listdir(r'C:\mpv'))
