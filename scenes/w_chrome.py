"""World agent: makes assets/chrome (sui's Chrome profile): real visits for the site icons, then bookmarks and three weeks of history"""
import sys;sys.path.insert(0,'.')
from lib import *
import urllib.request,websocket,sqlite3
D=r'C:\Users\sui\prof';os.makedirs('out/chrome',exist_ok=True);PORT=9777
BAR=[('YouTube','https://www.youtube.com/'),('Gmail','https://mail.google.com/mail/'),('Maps','https://www.google.com/maps'),('reddit','https://old.reddit.com/'),('Twitter','https://x.com/'),
 ('uni',[('Moodle','https://moodle.org/'),('Overleaf','https://www.overleaf.com/'),('JSTOR','https://www.jstor.org/'),('Google Scholar','https://scholar.google.com/'),('Library Genesis - Wikipedia','https://en.wikipedia.org/wiki/Library_Genesis')]),
 ('rym','https://rateyourmusic.com/'),('last.fm','https://www.last.fm/'),('Bandcamp','https://bandcamp.com/'),('Wikipedia','https://en.wikipedia.org/wiki/Main_Page'),('osu!','https://osu.ppy.sh/'),('Steam','https://store.steampowered.com/'),
 ('food',[('Egg fried rice','https://www.recipetineats.com/egg-fried-rice/'),('Japanese curry','https://www.justonecookbook.com/simple-chicken-curry/'),('Dal','https://www.seriouseats.com/'),('Budget Bytes','https://www.budgetbytes.com/')]),
 ('eBay','https://www.ebay.com/'),('Letterboxd','https://letterboxd.com/'),('Pinterest','https://www.pinterest.com/'),('itch.io','https://itch.io/'),('Craigslist','https://seattle.craigslist.org/'),('King County Metro','https://kingcounty.gov/en/dept/metro'),('GitHub','https://github.com/'),('Neocities','https://neocities.org/'),('Speedtest','https://www.speedtest.net/'),('webcams','https://www.foto-webcam.eu/')]
OTHER=[('How to fall asleep','https://www.nhs.uk/live-well/sleep-and-tiredness/'),('Convertio','https://convertio.co/'),('Remove Background','https://www.remove.bg/'),('Pixiv','https://www.pixiv.net/en/'),('MyAnimeList','https://myanimelist.net/'),('Internet Archive','https://archive.org/'),('Desktop Goose','https://samperson.itch.io/desktop-goose'),('Stack Overflow','https://stackoverflow.com/')]
X=['https://www.google.com/','https://www.amazon.com/','https://open.spotify.com/','https://discord.com/','https://genius.com/','https://www.imdb.com/','https://weather.com/','https://www.twitch.tv/','https://news.ycombinator.com/','https://www.timeanddate.com/','https://www.geoguessr.com/','https://www.flightradar24.com/','https://tineye.com/','https://www.reddit.com/','https://www.facebook.com/','https://www.instagram.com/','https://www.nytimes.com/','https://www.webmd.com/','https://translate.google.com/','https://www.wikihow.com/','https://www.howtogeek.com/','https://www.linkedin.com/']
subprocess.Popen([r'C:\Program Files\Google\Chrome\Application\chrome.exe','--no-first-run','--no-default-browser-check','--test-type',f'--user-data-dir={D}',f'--remote-debugging-port={PORT}','--remote-allow-origins=*','about:blank']);time.sleep(8)
f=lambda b:sum(([x] if isinstance(x[1],str) else x[1] for x in b),[])
A=[u for _,u in f(BAR)+OTHER]+X
def tab(u):r=urllib.request.Request(f'http://127.0.0.1:{PORT}/json/new?{u}',method='PUT');return json.load(urllib.request.urlopen(r))['id']
for i in range(0,len(A),7):
    T=[]
    for u in A[i:i+7]:
        try:T.append(tab(u))
        except Exception as e:print(u,e)
    time.sleep(9)
    for t in T:
        try:urllib.request.urlopen(f'http://127.0.0.1:{PORT}/json/close/{t}')
        except Exception as e:print(e)
time.sleep(12)
v=json.load(urllib.request.urlopen(f'http://127.0.0.1:{PORT}/json/version'));w=websocket.create_connection(v['webSocketDebuggerUrl']);w.send('{"id":1,"method":"Browser.close"}');time.sleep(6);subprocess.run('taskkill /f /im chrome.exe',shell=True,capture_output=True)
P=D+r'\Default';print(v['Browser'],os.listdir(P))
wk=lambda dt:int((dt-datetime.datetime(1601,1,1)).total_seconds()*1e6);UT=datetime.timedelta(hours=8)          # Pacific time
r=random.Random(12);n=[10]
def node(x):
    n[0]+=1;d=str(wk(datetime.datetime(2023,2,1)+datetime.timedelta(days=r.random()*1300)));c=dict(date_added=d,date_last_used='0',guid=str(__import__('uuid').UUID(int=r.getrandbits(128),version=4)),id=str(n[0]),name=x[0])
    return dict(c,type='url',url=x[1]) if isinstance(x[1],str) else dict(c,type='folder',date_modified=d,children=[node(y) for y in x[1]])
roots={k:dict(children=[node(y) for y in z],date_added='13319000000000000',date_last_used='0',date_modified='13319000000000000',guid=g_,id=i,name=nm,type='folder') for k,z,i,nm,g_ in(('bookmark_bar',BAR,'1','Bookmarks bar','0bc5d13f-2cba-5d74-951f-3f233fe6c908'),('other',OTHER,'2','Other bookmarks','82b081ec-3dd3-529c-8475-ab6c344590dd'),('synced',[],'3','Mobile bookmarks','4cf2e351-0e85-532b-bb37-df045d8f8d0f'))}
json.dump(dict(roots=roots,version=1),open('out/chrome/Bookmarks','w'))
g_=lambda q:('https://www.google.com/search?q='+q.replace(' ','+'),q+' - Google Search')
R=lambda s,i,t:(f'https://www.reddit.com/r/{s}/comments/{i}/',f'{t} : r/{s}')
W_=lambda t:('https://en.wikipedia.org/wiki/'+t.replace(' ','_'),t+' - Wikipedia')
H=[g_(q) for q in('weather tomorrow','is safeway open christmas eve','safeway hours christmas','bus 44 schedule holiday','usps package stuck in transit','fried rice without soy sauce','can you freeze cooked rice','why is my pc fan so loud','windows 10 end of support what happens','vlc subtitles out of sync','python opencv compare two pictures','pip not recognized','opencv install windows','notepad++ dark mode','how to get wax out of carpet','laundry symbols','cheap monitors','sheep desktop pet','esheep download','esheep how to remove','how many sheep are there in the world','reverse image search','obs virtual camera not showing','resume template no photo','cover letter example it support','rent increase notice washington','broken phone screen repair cost','melatonin how long','cant sleep','what to do on christmas eve alone','movies like chungking express','lost in translation where to watch','jacket brown corduroy sherpa collar','old photos app timeline','zip extractor','winrar still 40 day trial','last bus tonight','how to boil eggs','time in tokyo','snow forecast seattle')]
H+=[W_(t) for t in('Neko (software)','Winamp','Sheep','Counting sheep','Doppelgänger','Chungking Express','Prosopagnosia','Kármán line','Phantom vibration syndrome','List of common misconceptions','Snow','Corduroy','Face perception','Voicemail','Insomnia','Tamagotchi','Seven-segment display')]
H+=[R(*a) for a in(('techsupport','1hf2k9','PC wakes itself up at 3am every night'),('buildapc','1p0xk2','2600 to 5600, worth it in 2026?'),('Seattle','1pq8s1','Anything open tomorrow?'),('Cooking','1oa3d7','What do you make when you are cooking for one'),('windows','1nn2ee','Desktop pets from the 90s that still run'),('tipofmytongue','1p7c0a','[TOMT][SONG] slow, female vocal, about a train'),('learnpython','1pv11q','cv2.imread returns None'),('osugame','1pb0a3','stuck at 4 star for a year'))]
H+=[('https://www.youtube.com/watch?v=jNQXAC9IVRw','Me at the zoo - YouTube'),('https://www.youtube.com/','YouTube'),('https://www.youtube.com/results?search_query=rain+sounds','rain sounds - YouTube'),('https://www.youtube.com/results?search_query=how+to+fold+a+fitted+sheet','how to fold a fitted sheet - YouTube'),('https://www.youtube.com/results?search_query=lofi','lofi - YouTube'),('https://stackoverflow.com/questions/11541154/checking-images-for-similarity-with-opencv','python - Checking images for similarity with OpenCV - Stack Overflow'),('https://stackoverflow.com/questions/23708898/pip-is-not-recognized-as-an-internal-or-external-command',"python - 'pip' is not recognized as an internal or external command - Stack Overflow"),('https://pypi.org/project/opencv-python/','opencv-python · PyPI'),('https://www.voidtools.com/','voidtools'),('https://www.foobar2000.org/','foobar2000'),('https://www.rarlab.com/download.htm','WinRAR archiver, a powerful tool to process RAR and ZIP files'),('https://adrianotiger.github.io/desktopPet/','eSheep 64bit - Desktop Pet'),('https://github.com/Adrianotiger/desktopPet','GitHub - Adrianotiger/desktopPet: eSheep 64bit'),('https://www.google.com/maps','Google Maps'),('https://mail.google.com/mail/','Gmail'),('https://old.reddit.com/','reddit: the front page of the internet'),('https://www.last.fm/','Last.fm'),('https://osu.ppy.sh/','osu!'),('https://store.steampowered.com/','Welcome to Steam'),('https://www.ebay.com/sch/i.html?_nkw=corduroy+sherpa+jacket','corduroy sherpa jacket for sale | eBay'),('https://seattle.craigslist.org/search/roo','seattle rooms & shares - craigslist'),('https://weather.com/','National and Local Weather Radar, Daily Forecast, Hurricane and information from The Weather Channel'),('https://www.timeanddate.com/worldclock/','The World Clock — Worldwide'),('https://www.budgetbytes.com/','Budget Bytes - Delicious Recipes Designed for Small Budgets')]
c=sqlite3.connect(P+r'\History');q=c.cursor()
for t in('visits','urls','keyword_search_terms','segments','segment_usage','downloads','downloads_url_chains','visit_source','content_annotations','context_annotations','clusters','clusters_and_visits','cluster_keywords','cluster_visit_duplicates','visited_links'):
    try:q.execute('delete from '+t)
    except Exception as e:print(e)
t=datetime.datetime(2026,12,24,23,36)+UT;kid=0;vid=0;Vs=[]
while t>datetime.datetime(2026,12,1):
    for _ in range(r.choice((1,2,2,3,5,8))):Vs.append((t,r.choice(H)));t-=datetime.timedelta(minutes=r.expovariate(1/6)+.4)
    t-=datetime.timedelta(minutes=r.expovariate(1/220))
    if 4<=(t-UT).hour<12:t-=datetime.timedelta(hours=7)
ids={}
for a,(url,ti) in sorted(Vs,key=lambda z:z[0]):
    if url not in ids:ids[url]=len(ids)+1;q.execute('insert into urls(id,url,title,visit_count,typed_count,last_visit_time,hidden) values(?,?,?,0,0,0,0)',(ids[url],url,ti))
    q.execute('update urls set visit_count=visit_count+1,last_visit_time=? where id=?',(wk(a),ids[url]));q.execute('insert into visits(url,visit_time,from_visit,transition,visit_duration) values(?,?,0,?,?)',(ids[url],wk(a),805306368,int(r.expovariate(1/60)*1e6)))
    if 'google.com/search' in url and url not in Vs[:0]:
        k=ti[:-16]
        try:q.execute('insert or ignore into keyword_search_terms(keyword_id,url_id,term,normalized_term) values(2,?,?,?)',(ids[url],k,k))
        except Exception as e:print(e)
c.commit();c.execute('vacuum');c.close();print(len(Vs),'visits',len(ids),'urls')
c=sqlite3.connect(P+r'\Favicons');q=c.cursor();M=q.execute('select page_url,icon_id from icon_mapping').fetchall();host=lambda x:'google.com/maps' if '/maps' in x else re.sub(r'^www\.','',x.split('/')[2]);I={}
for pu,i in M:
    if 'google.com' not in pu or 'mail.' in pu or '/maps' in pu or 'scholar' in pu:I.setdefault(host(pu),i)
for pu in [u for _,u in f(BAR)+OTHER]+list(ids):
    h=host(pu);i=I.get(h) or I.get('reddit.com' if 'reddit' in h else h) or (None if 'google' in h else next((I[k] for k in I if k.split('.')[-2:]==h.split('.')[-2:]),None))
    if i is None:
        i=None;big=None
        for z in(16,32):
            r_=subprocess.run(['curl.exe','-sL','-m','15',f'https://www.google.com/s2/favicons?domain={h.split('/')[0]}&sz={z}'],capture_output=True).stdout
            try:im=Image.open(__import__('io').BytesIO(r_)).convert('RGBA').resize((z,z),3)
            except Exception as e:print('no icon',h,e);break
            o=__import__('io').BytesIO();im.save(o,'PNG')
            if i is None:q.execute('insert into favicons(url,icon_type) values(?,1)',(f'https://{h}/favicon.ico',));i=q.lastrowid
            q.execute('insert into favicon_bitmaps(icon_id,last_updated,image_data,width,height,last_requested) values(?,?,?,?,?,0)',(i,1,o.getvalue(),z,z))
        if i is None:continue
        I[h]=i
    if not q.execute('select 1 from icon_mapping where page_url=? and icon_id=?',(pu,i)).fetchone():q.execute('insert into icon_mapping(page_url,icon_id) values(?,?)',(pu,i))
q.execute('update favicon_bitmaps set last_updated=?',(wk(datetime.datetime(2026,12,24)),))
c.commit();c.execute('vacuum');c.close()
for x in('History','Favicons'):shutil.copy(P+'\\'+x,'out/chrome/'+x)
shutil.copy(P+r'\Preferences','out/Preferences_raw.json');shutil.copy(D+r'\Local State','out/LocalState_raw.json')
print([(x,os.path.getsize('out/chrome/'+x)) for x in os.listdir('out/chrome')])
