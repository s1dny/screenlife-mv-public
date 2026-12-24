"""sui's old usb disk (E:, folder "you", as repaired in s7_2) plus HxD: its site is sometimes down, then the Internet Archive's copy"""
import subprocess,glob
import subprocess,os,random,shutil,time,sys
os.makedirs(r'C:\s7',exist_ok=True);V=r'C:\s7\usb.vhd'
def dp(x):
    open(r'C:\s7\d.txt','w').write(x);r=subprocess.run(['diskpart','/s',r'C:\s7\d.txt'],capture_output=True,text=True);print(r.stdout[-700:]);return r
dp(f'create vdisk file={V} maximum=128 type=fixed\nselect vdisk file={V}\nattach vdisk\ncreate partition primary\nformat fs=ntfs label="old phone" quick\nassign letter=E\n')
time.sleep(1);r=random.Random(11);D=r'E:\you';os.makedirs(D);im=open('assets/s7/snow.jpg','rb').read()
n=[];k=611
n=['IMG_%04d.JPG'%x for x in(611,612,614,702,703,790,803,804,805,811)]
for i,x in enumerate(n):
    b=im if x==n[-1] else r.randbytes(r.randrange(20000,300000));open(D+'\\'+x,'wb').write(b);m=1261000000+i*70000+r.randrange(60000);os.utime(D+'\\'+x,(m,m))
print('photo',n[-1]);open(r'C:\s7\photo.txt','w').write(n[-1])
for f in('dcim','music','sms backup'):os.makedirs('E:\\'+f)
time.sleep(1);dp(f'select vdisk file={V}\ndetach vdisk\n');b=bytearray(open(V,'rb').read());c=0;i=0
while(i:=b.find(b'INDX',i))>=0:
    if 'IMG_0'.encode('utf-16le') in b[i:i+4096] and i%512==0:b[i:i+4]=b'\0\0\0\0';c+=1
    i+=4
print('broken index blocks',c);open(V,'wb').write(b);dp(f'select vdisk file={V}\nattach vdisk\n');time.sleep(2)
print(subprocess.run('dir E:\\you',shell=True,capture_output=True,text=True))
o=subprocess.run('chkdsk E: /f /x',shell=True,capture_output=True,input=b'\r\n').stdout;open(r'C:\s7\chk.txt','wb').write(o)
os.makedirs('out',exist_ok=True);open('out/chk.txt','wb').write(o);print(o.decode(errors='replace')[:3000]);print(len(os.listdir(D)))
G=lambda:glob.glob(r'C:\Program Files*\HxD\HxD*.exe')
for u in('https://mh-nexus.de/downloads/HxDSetup.zip',*[f'https://web.archive.org/web/{y}id_/https://mh-nexus.de/downloads/HxDSetup.zip' for y in(2025,2024,2023,2022)]):
    if G():break
    subprocess.run(f'curl.exe -fsSL -m 90 --retry 1 -o C:\\s7\\hxd.zip {u} && 7z x -y -oC:\\s7\\hxd C:\\s7\\hxd.zip',shell=True,capture_output=True)
    for e in glob.glob(r'C:\s7\hxd\*.exe'):subprocess.run([e,'/VERYSILENT','/SUPPRESSMSGBOXES','/NORESTART'],timeout=120);print(u)
print('HXD',G())
