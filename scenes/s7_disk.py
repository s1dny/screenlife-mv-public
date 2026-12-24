"""sui's old phone's card: a real NTFS volume with photos of "you", whose folder has lost its index. chkdsk really repairs it; what it printed goes to C:\\s7\\chk.txt"""
import subprocess,os,time,re,glob,datetime,shutil,random
os.makedirs(r'C:\s7',exist_ok=True);V=r'C:\s7\usb.vhd';PH='20251102_164533.jpg'
def dp(x):
    open(r'C:\s7\d.txt','w').write(x);r=subprocess.run(['diskpart','/s',r'C:\s7\d.txt'],capture_output=True,text=True);print(r.stdout[-400:]);return r
dp(f'create vdisk file={V} maximum=128 type=fixed\nselect vdisk file={V}\nattach vdisk\ncreate partition primary\nformat fs=ntfs label="old phone" quick\nassign letter=E\n')
time.sleep(1);print(subprocess.run('fsutil 8dot3name set E: 1',shell=True,capture_output=True,text=True).stdout);D=r'E:\you';os.makedirs(D)
def when(n):
    m=re.search(r'(20\d{6})[_-](\d{6})?',n);return datetime.datetime.strptime(m[1]+(m[2] or '213000'),'%Y%m%d%H%M%S').timestamp() if m else None
W=('20251102_164533','20251102_192210','20251108_181922','IMG-20251122-WA0001','IMG-20260108-WA0003','IMG-20260108-WA0004','20260117_094110','20260124_151702','20260124_151719','20260411_134405','20260419_121151','20260425_131840')      # chkdsk names ten
for n in W:
    p=f'assets/s7_2/{n}.jpg';p=p if os.path.exists(p) else f'assets/you/{n}.jpg'
    if os.path.exists(p):shutil.copy(p,D);t=when(n);os.utime(f'{D}\\{n}.jpg',(t,t))
open(r'C:\s7\photo.txt','w').write(PH)
for f in('dcim','music','sms backup'):os.makedirs('E:\\'+f)
time.sleep(1);dp(f'select vdisk file={V}\ndetach vdisk\n');b=bytearray(open(V,'rb').read());c=0;i=0;K=[n.encode('utf-16le') for n in W]
while(i:=b.find(b'INDX',i))>=0:
    if i%512==0 and any(k in b[i:i+4096] for k in K):b[i:i+4]=b'\0\0\0\0';c+=1
    i+=4
print('broken index blocks',c);open(V,'wb').write(b);dp(f'select vdisk file={V}\nattach vdisk\n');time.sleep(2)
print(subprocess.run('dir E:\\you',shell=True,capture_output=True,text=True))
o=subprocess.run('chkdsk E: /f /x',shell=True,capture_output=True,input=b'\r\n').stdout;open(r'C:\s7\chk.txt','wb').write(o)
os.makedirs('out',exist_ok=True);open('out/chk.txt','wb').write(o);print(o.decode(errors='replace')[:3000]);print(os.listdir(D))
