# choco=foobar2000
from s1_lib import *
desk();clock('23:40')
print(ps(r'Get-ChildItem "C:\Program Files\foobar2000","C:\Program Files (x86)\foobar2000",C:\pc -ea 0|select -exp FullName'))
U=dict(xmas='https://www.xmasclock.com/',norad='https://www.noradsanta.org/en/map',gsanta='https://santatracker.google.com/tracker.html',metro='https://kingcounty.gov/en/dept/metro/rider-tools/service-status/holiday-service',metro2='https://kingcounty.gov/en/dept/metro',rice='https://www.recipetineats.com/egg-fried-rice/',umb='https://www.ebay.com/sch/i.html?_nkw=red+umbrella+used',count='https://en.wikipedia.org/wiki/Counting_sheep',cl='https://seattle.craigslist.org/search/zip#search=1~gallery~0~0',ytr='https://www.youtube.com/results?search_query=how+to+bleed+a+radiator',tad='https://www.timeanddate.com/countdown/christmas',osu='https://osu.ppy.sh/beatmapsets',webcam='https://www.earthcam.com/usa/washington/seattle/',usps='https://tools.usps.com/go/TrackConfirmAction_input',doordash='https://www.doordash.com/food-delivery/seattle-wa-restaurants/',teriyaki='https://www.google.com/search?q=teriyaki+open+now')
h=chrome('https://en.wikipedia.org/wiki/Main_Page',60,30,1300,900,port=9455,extra=['--force-device-scale-factor=1.5']);js=cdp(9455,'wikipedia')
for k,v in U.items():
    def f():
        js.w.send(json.dumps(dict(id=7,method='Page.navigate',params=dict(url=v))));time.sleep(9);print(k,js("document.title+' | '+location.href"));grab(f'out/p_{k}.png')
        if k=='ytr':
            l=js("[...document.querySelectorAll('a#video-title')].slice(0,8).map(a=>a.title+' '+a.href).join('\\n')");print(l);w=re.findall(r'https\S+watch\S+',l or '')
            if w:js.w.send(json.dumps(dict(id=7,method='Page.navigate',params=dict(url=w[0].split('&')[0]+'&t=72s'))));time.sleep(10);grab('out/p_ytw0.png');print(js("(()=>{const v=document.querySelector('video');v.pause();return v.currentTime+' '+v.duration})()"));time.sleep(1);grab('out/p_ytw.png')
    T(f)
subprocess.run('taskkill /f /im chrome.exe',shell=True,capture_output=True)
# steam's own updater
r=subprocess.run(['curl.exe','-fsSL','-o','steam.exe','https://cdn.fastly.steamstatic.com/client/installer/SteamSetup.exe']);print('steam dl',r.returncode);T(subprocess.run,['steam.exe','/S'],timeout=90)
print(os.listdir(r'C:\Program Files (x86)\Steam'))
subprocess.Popen([r'C:\Program Files (x86)\Steam\steam.exe']);seen=0
for i in range(60):
    time.sleep(.5);z=[w for w in wins() if 'team' in w[1]+w[2]];
    if z and i%4==0:print(i,z);grab(f'out/st{i:02}.png')
subprocess.run('taskkill /f /im steam.exe & taskkill /f /im steamwebhelper.exe',shell=True,capture_output=True)
fb=(glob.glob(r'C:\Program Files*\foobar2000\foobar2000.exe')+[None])[0];print(fb)
if fb:subprocess.Popen([fb,os.path.abspath('assets/s2/song.mp3')]);time.sleep(8);sh('foobar')
