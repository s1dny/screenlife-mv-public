"""makes assets/pc/files: what is on sui's PC. dates.json = modification times (local)"""
import sys,os,json,io,zipfile,random,shutil,datetime as D
from PIL import Image,ImageDraw,ImageFont
from docx import Document
from openpyxl import Workbook
from odf.opendocument import OpenDocumentText,OpenDocumentSpreadsheet
from odf import text as OT,table as TB
from reportlab.pdfgen import canvas
S,W=sys.argv[1:3];R=W+'/assets/pc/files';shutil.rmtree(R,ignore_errors=True);T={};r=random.Random(3)
def P(p,when):os.makedirs(os.path.dirname(R+'/'+p),exist_ok=True);T[p]=when;return R+'/'+p
def txt(p,w,s):open(P(p,w),'w',newline='\r\n').write(s)
def docx(p,w,L):
    d=Document()
    for l in L:
        if l.startswith('# '):d.add_heading(l[2:],1)
        elif l.startswith('- '):d.add_paragraph(l[2:],style='List Bullet')
        else:d.add_paragraph(l)
    d.core_properties.author='sui';d.core_properties.created=d.core_properties.modified=D.datetime.fromisoformat(w);d.save(P(p,w))
def xlsx(p,w,rows,wid=(),name='Sheet1'):
    b=Workbook();s=b.active;s.title=name
    for x in rows:s.append(x)
    for i,x in enumerate(wid):s.column_dimensions['ABCDEFGH'[i]].width=x
    b.properties.creator='sui';b.save(P(p,w))
def ods(p,w,rows):
    d=OpenDocumentSpreadsheet();t=TB.Table(name='Sheet1')
    for x in rows:
        q=TB.TableRow()
        for v in x:
            c=TB.TableCell(valuetype='float',value=v) if isinstance(v,(int,float)) else TB.TableCell(valuetype='string');c.addElement(OT.P(text=str(v)));q.addElement(c)
        t.addElement(q)
    d.spreadsheet.addElement(t);d.save(P(p,w))
def pdf(p,w,L,n=1):
    c=canvas.Canvas(P(p,w),invariant=1)
    for k in range(n):
        y=780
        for l in L if not k else[f'page {k+1}']:c.setFont('Times-Bold' if l.startswith('# ') else 'Times-Roman',15 if l.startswith('# ') else 11);c.drawString(72,y,l.lstrip('# '));y-=26 if l.startswith('# ') else 17
        c.showPage()
    c.save()
def pic(p,w,src,size=1024,crop=None,q=88):
    im=Image.open(f'{S}/w/snap/{src}.jpg').convert('RGB')
    if crop:im=im.crop(crop)
    im.thumbnail((size,size),3);e=Image.Exif();f=D.datetime.fromisoformat(w).strftime('%Y:%m:%d %H:%M:%S');e[306]=f;e[271]='SONY';e[272]='DSC-W55';im.save(P(p,w),quality=q,**({'exif':e} if p.endswith('jpg') else {}))
def blob(p,w,n):open(P(p,w),'wb').write(b'');T[p]=[w,n]                       # made at its size on the PC, to keep the repo small
k='Desktop/'
txt(k+'todo.txt','2026-12-22T21:14:00','laundry\ncall landlord re heater\nreturn library books (3)\nusps - where is my package\nmoodle quiz before jan 4\nbuy lightbulb\n')
txt(k+'groceries.txt','2026-12-23T17:40:00','milk\neggs\nrice\nspring onion\nbread\ndish soap\nthose noodles\nAA batteries\n')
txt(k+'notes.txt','2026-11-30T01:22:00','router reset: hold 10 sec not 3\n\nheater man said thursday\n\nmoms wifi: linksys_2G / the same as always\n\n44 bus stops running 12:51\n')
txt(k+'asdf.txt','2025-08-02T03:11:00','asdf\n');txt(k+'New Text Document (9).txt','2026-10-09T00:48:00','')
txt(k+'wifi.txt','2026-02-13T19:05:00','NETGEAR58\nfluffyviolet203\n');txt(k+'habbo.txt','2011-07-19T16:20:00','user: sui_xx\npass: in the blue notebook\n')
txt(k+'alts.txt','2024-04-06T02:31:00','sui\nsui2\nnotsui\nsuilent\n')
py='''import cv2, glob, os

ref = cv2.imread("you.png")
ref = cv2.resize(ref, (64, 64))

for f in glob.glob("faces/*.jpg"):
    img = cv2.imread(f)
    if img is None:
        print("cant open", f)
        continue
    img = cv2.resize(img, (64, 64))
    d = cv2.norm(ref, img) / (64 * 64)
    print(os.path.basename(f), round(d, 2))
'''
txt(k+'find_you.py','2026-12-12T02:47:00',py);txt(k+'test.py','2026-12-12T02:20:00','import cv2\nprint(cv2.__version__)\n')
txt(k+'backup.bat','2025-01-12T14:02:00','@echo off\nxcopy "%USERPROFILE%\\Documents" "E:\\backup\\Documents" /E /Y /D\nxcopy "%USERPROFILE%\\Pictures" "E:\\backup\\Pictures" /E /Y /D\npause\n')
rent=[['month','rent','electric','internet','me','paid']]+[[m,1450,e,55,f'=B{i+2}+C{i+2}+D{i+2}' if i>5 else f'=(B{i+2}+C{i+2}+D{i+2})/2',p] for i,(m,e,p) in enumerate(zip('jan feb mar apr may jun jul aug sep oct nov dec'.split(),(118.4,121.07,96.2,71.15,52.9,44.03,41.88,43.5,47.26,68.9,102.33,131.7),['y']*11+['']))]+[[],['deposit',1450]]
xlsx(k+'rent 2026.xlsx','2026-12-01T18:33:00',rent,(10,9,10,10,10,8))
ods(k+'things to sell.ods','2026-09-14T15:50:00',[['thing','price','where','sold?'],['desk chair (wobbly)',20,'craigslist','no'],['monitor 19in',25,'craigslist','yes'],['bike',80,'craigslist','no'],['rice cooker',10,'','keeping it'],['textbooks x4',30,'ebay','2 of 4'],['futon',40,'craigslist','guy never came']])
res=['# Sui','Seattle, WA','# Experience','IT help desk, part time, 2023 - now','- reset passwords, imaged laptops, about 30 tickets a day','- wrote the printer guide everybody uses','Barista, 2021 - 2023','- opening shifts, trained new people','# Skills','Windows, Office, some Python, very patient on the phone','# Education','Certificate, computer support, 2023']
docx(k+'resume_2024.docx','2024-03-08T22:15:00',res);docx(k+'resume_FINAL (2).docx','2026-08-19T01:03:00',res[:4]+['- moved 140 PCs to Windows 11']+res[4:])
docx(k+'cover letter.docx','2026-08-19T01:41:00',['Hi,','I am applying for the IT support job I saw on Craigslist. I have worked on a help desk for three years and I like it more than I expected to.','I can start two weeks after you say yes. I do not have a car but the 44 stops in front of your building.','Thank you for reading,','Sui'])
docx(k+'dumplings (mom).docx','2023-02-11T12:26:00',['# dumplings','400 g pork, half a cabbage, salt it first and squeeze the water out','ginger, spring onion, soy sauce, sesame oil, white pepper','one egg','do not overfill','boil until they float, then one more minute','freeze on a tray first or they stick'])
lease=['# RESIDENTIAL LEASE AGREEMENT','','1. TERM. The term begins September 1, 2025 and ends August 31, 2027.','2. RENT. Tenants shall pay $1,450.00 per month, due on the first day of each month.','3. DEPOSIT. $1,450.00, returned within 30 days of the end of the term less damages.','4. OCCUPANTS. No more than two (2) adults shall occupy the unit.','5. PETS. No pets.','6. NOISE. Quiet hours are 10:00 PM to 7:00 AM.']
pdf(k+'lease.pdf','2025-08-20T10:12:00',lease,9);pdf(k+'lease (signed).pdf','2025-08-22T16:31:00',lease+['','signed 8/22/2025'],9)
pdf(k+'syllabus (3).pdf','2026-09-24T09:14:00',['# CIS 120  Networking basics','Fall 2026, online','Weekly quiz 30%, labs 40%, final 30%','Late work loses 10% a day'],3);pdf(k+'bus 44.pdf','2026-03-29T08:22:00',['# 44  Ballard - University District','effective March 28, 2026'],2);pdf(k+'taxes_2025.pdf','2026-04-14T23:52:00',['# Form 1040 (2025)','copy for my records'],2);pdf(k+'printme.pdf','2025-11-19T12:40:00',['return label'],1)
for n,w,z in(('npp.8.6.2.Installer.x64.exe','2024-01-15T20:11:00',4875224),('ChromeSetup (3).exe','2025-10-04T11:30:00',11243520),('winrar-x64-701.exe','2024-06-02T13:07:00',3930128),('esheep_setup.exe','2026-10-30T02:16:00',2914816),('rufus-4.6.exe','2025-01-26T17:45:00',1573960),('aaaa.zip','2025-05-05T05:05:00',18833021),('fonts.zip','2023-11-02T22:58:00',6120443),('drafts.zip','2026-06-30T03:20:00',90118),('gmod_addons.rar','2024-08-11T21:09:00',182004211),('voicemail_07.wav','2026-06-17T00:41:00',1323044)):blob(k+n,w,z)
pic(k+'you.png','2026-02-22T19:50:00','f4_113',512,(330,100,602,602));pic(k+'IMG_1041.jpg','2025-12-14T18:22:00','f4_036');pic(k+'fridge.jpg','2026-07-03T01:12:00','f4_079',640);pic(k+'parking ticket.jpg','2026-05-08T09:31:00','f4_089')
pic(k+'phone.jpg','2026-10-17T22:05:00','f4_143');pic(k+'whiteboard.jpg','2026-11-04T15:55:00','f4_199')
import glob
if os.path.exists(S+'/ss.png'):Image.open(S+'/ss.png').convert('RGB').save(P(k+'Screenshot (412).png','2026-11-21T03:41:00'))
# pictures folder
for n,w,s in(('DSC00218.jpg','2025-08-31T16:02:00','f4_161'),('DSC00219.jpg','2025-08-31T16:03:00','f4_182'),('DSC00231.jpg','2025-09-14T20:44:00','f4_057'),('DSC00260.jpg','2025-10-25T23:10:00','f4_116'),('DSC00297.jpg','2025-12-14T18:22:00','f4_036'),('DSC00298.jpg','2025-12-14T18:24:00','f4_046'),('DSC00340.jpg','2026-03-07T13:15:00','f4_070'),('DSC00341.jpg','2026-03-07T13:16:00','f4_075'),('DSC00377.jpg','2026-06-20T17:08:00','f4_124'),('DSC00402.jpg','2026-08-22T20:25:00','f4_155')):pic('Pictures/'+n,w,s)
for n,w,s in(('train.jpg','2026-01-01T15:25:00','f3_133'),('snow on our street.jpg','2025-12-28T21:12:00','f3_010'),('car park.jpg','2025-12-21T21:13:00','f3_142'),('bench.jpg','2026-01-20T20:34:00','f3_146'),('blurry.jpg','2025-11-30T19:24:00','f3_034')):
    shutil.copy(f'{S}/w/big/{s}.jpg',f'{S}/w/snap/{s}.jpg');pic('Pictures/'+n,w,s,1600)
# documents
d='Documents/'
txt(d+'passwords (old).txt','2022-05-17T20:10:00','moved to keepass\n')
txt(d+'songs.txt','2026-12-20T02:09:00','someone like you  164 bpm\nneeds a second verse\nvocal too loud at 2:06\nexport 44.1 not 48\n');txt(d+'dreams.txt','2026-10-28T06:40:00','28 oct - the bus went to the old school\n14 oct - teeth again\n3 oct - nothing, sheep\n')
docx(d+'letter to landlord.docx','2026-12-09T19:20:00',['December 9, 2026','Hello Mr. Alvarez,','The heater in unit 12 still makes the clicking noise and turns off at about 2 AM. I have a video. Could someone look at it before the holidays?','Also my name is the only one on the mailbox now, that is correct.','Thank you,','Sui, unit 12'])
docx(d+'essay_networking_v3.docx','2026-11-22T23:58:00',['# How DHCP gives a computer its address','When a computer joins a network it does not know its own address, so it shouts to everybody and waits for an offer.','The first server that answers wins. The computer asks for that address and the server says yes.','The address is only borrowed. When the lease is half over the computer asks if it can keep it.'])
rows='date,start,end,hours\n'+''.join(f'2026-{m:02}-{a:02},{s},{s+4},4\n' for m,a,s in[(11,x,17) for x in(2,4,6,9,11,13,16,18,20,23,24,30)]+[(12,x,17) for x in(2,4,7,9,11,14,16,18,21,23)]);txt(d+'hours.csv','2026-12-23T21:06:00',rows)
xlsx(d+'budget.xlsx','2026-12-15T20:47:00',[['','oct','nov','dec'],['pay',1612,1540,1398],['rent',1450,1450,1450],['food',212.35,198.2,141.77],['bus',99,99,99],['other',64.1,20.99,38.5],['left','=B2-SUM(B3:B6)','=C2-SUM(C3:C6)','=D2-SUM(D3:D6)']],(12,10,10,10))
o=OpenDocumentText();[o.text.addElement(OT.P(text=l)) for l in('minutes, tenants meeting 3 dec','present: 7, 12, 14, 15','1. heater. everyone','2. the washing machine eats quarters','3. somebody feeds the raccoons, please stop (it is 15)')];o.save(P(d+'tenants meeting.odt','2026-12-03T20:31:00'))
txt(d+'scripts/rename_photos.py','2025-09-15T22:30:00','import os\n\nfor i, f in enumerate(sorted(os.listdir("."))):\n    if f.lower().endswith(".jpg"):\n        os.rename(f, f"DSC{i:05}.jpg")\n')
# downloads
for n,w,z in(('vlc-3.0.21-win64.exe','2025-02-08T21:00:00',44727712),('Audacity-win-3.7.5-64bit.exe','2025-11-11T23:42:00',16203144),('KeePassXC-2.7.9-Win64.msi','2024-09-01T18:20:00',47906816),('osu!install.exe','2024-02-20T01:15:00',4460312),('DiscordSetup.exe','2024-02-19T22:03:00',99614720),('SteamSetup.exe','2023-02-03T20:30:00',2379016),('drive-download-20260630T032011Z-001.zip','2026-06-30T03:21:00',214958080),('rain_10_hours.mp3','2026-08-02T03:33:00',57613225),('Wallpapers.7z','2024-12-05T19:19:00',38802144),('foobar2000_v2.1.6.exe','2024-10-10T10:10:00',6381064)):blob('Downloads/'+n,w,z)
pdf('Downloads/pay_stub_1218.pdf','2026-12-18T17:12:00',['# Earnings statement','12/01/2026 - 12/15/2026','Regular 40.00 h'],1);pdf('Downloads/VA0412_Manual_EN.pdf','2023-04-15T20:07:00',['# Space heater, owner\'s manual'],12);pic('Downloads/IMG_0611 (1).jpg','2026-06-16T23:58:00','f4_217',800)
txt('Downloads/readme.txt','2024-12-05T19:20:00','thanks for downloading! please dont reupload :)\n')
json.dump(T,open(R+'/dates.json','w'),indent=0);print(len(T))
