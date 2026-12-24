# choco=vlc
import sys;sys.path.insert(0,'scenes')
from s2_lib import *
from lib import _m
T0,T1=1447/60,2148/60
desktop();os.makedirs(PF,exist_ok=True);PIC=pics();KEEP=r'C:\Users\sui\.t';os.makedirs(KEEP,exist_ok=True)
for i,p in enumerate(PIC):
    q=KEEP+'\\'+os.path.basename(p);shutil.copy(p,q)
V=Vlc(1130,110,730,800,hold=lambda t:min(t,35.2));alpha(V.h,0)
G,g_=web(gurl('someone like you'),360,90,1200,900,9401,1.75,'g');time.sleep(2);g_.js('g',DISMISS);print('google',g_.ls()[0]['url'])
WD="(()=>{document.querySelectorAll('.frb-close,[class*=frb-close]').forEach(e=>e.click());const h=[...document.querySelectorAll('h1')].find(e=>/^(someone|like|you)/i.test(e.innerText.trim()))||document.querySelector('h1');const b=h.getBoundingClientRect();scrollTo(b.left+scrollX-6,b.top+scrollY-6)})()"
D=[]
def word(T,w):
    """Wiktionary turns this shared address away now and then: ask again, then try the next dictionary"""
    for i,x in enumerate(['']*4+['https://www.vocabulary.com/dictionary/%s','https://www.dictionary.com/browse/%s','https://www.dictionary.com/browse/%s']):
        t=T.js('w','document.title') or '';print('word',w,i,t,flush=True)
        if t.lower().startswith(w) and 'moment' not in t:break
        time.sleep(8 if i<3 else 0);T.go('w',x%w if x else 'https://en.wiktionary.org/wiki/'+w,2)
    T.js('w',WD)
for i,(w,x,y,ww,hh) in enumerate((('someone',40,8,1250,400),('like',330,322,860,400),('you',130,636,860,392))):
    H,T=web('https://en.wiktionary.org/wiki/'+w,x,y,ww,hh,9410+i,1,'w',ZOOM(5));time.sleep(1.5);word(T,w);alpha(H,0);D.append((H,T))
EX=explorer(PF,1230,330,660,680,1,150);alpha(EX,0)
time.sleep(1)
for H,T in D:T.js('w',WD)
URL=json.load(open('assets/s2/urls.json'));K=sorted(URL);u_=lambda i:URL[K[i]];g_.warm([u_(k) for k in(17,33,20,12,4,16,26,24)]);g_.front('g');g_.js('g',DISMISS);clock('23:55',24);front(G)
gap=[(35.2,35.9)];s=Show(T0,T1);s.add(Mark(),Hold(Visualizer(),gap),Hold(Sheep(),gap),Nag(),V);s.op+=[]
s.at(B(8),lambda:clock('23:57',24)).at(B(16),lambda:clock('00:04',25)).at(B(24),lambda:clock('00:11',25))
def scroll(t,n):
    """a finger on the wheel, n notches; the page glides as with Chrome's smooth scrolling: every frame gets its share"""
    m=8+n;q=[round(120*n*ease(i/m)) for i in range(m+1)]
    for i in range(m):s.at(t+i/60,lambda d=q[i+1]-q[i]:d and(_m(0x800,-d),time.sleep(.16)),.02)
# results
s.cursor([(24.12,905,330),(24.5,840,520),(24.85,800,560),(25.3,905,610),(25.6,1010,600)])
scroll(B(1),2);scroll(B(2),3);scroll(B(3),3)
# the words
for i,(H,T) in enumerate(D):s.open(B(4+i),H)
s.open(B(8),V.h)
s.cursor([(26.1,1010,560),(27.0,1090,560),(27.6,1240,420),(28.2,1500,300)])
for i,(H,T) in enumerate(D[::-1]):s.close(B(11)+i*B(0)*0+i*.0913,H,.06)
# rabbit hole
def big():u.ShowWindow(V.h,6) if 0 else None;alpha(G,1);place(G,120,20,1560,990);front(G)
def tabnew(n,url,wait=2.,js='',then=None):return lambda:(g_.new(n,url,wait,DISMISS+';'+js),then and then())
s.at(B(12)-.02,big)
s.at(B(12),tabnew('yt','https://www.youtube.com/results?search_query=someone+like+you',3))
scroll(B(12.5),2)
s.at(B(13),tabnew('dopp','https://en.wikipedia.org/wiki/Doppelg%C3%A4nger',1.5,WIKI));s.at(B(13.5),lambda:g_.js('dopp',SEL))
s.at(B(14),tabnew('gf','https://www.google.com/search?q=keep+seeing+people+who+look+like+my+ex&hl=en',1.5));s.at(B(14.5),lambda:(print('forums',g_.js('gf',TAB('Forums'))),time.sleep(3.5)))
s.at(B(15.5),tabnew('wh','https://www.wikihow.com/Find-Your-Doppelganger'))
def cookies():
    """Accept, if Flickr asked"""
    r=g_.js('fl',"(()=>{const e=document.elementFromPoint(innerWidth*.81,innerHeight*.8);return e?e.tagName+' '+e.id+' '+(e.closest('[id*=truste],[class*=truste],[id*=consent],[class*=consent]')?'consent':''):'none'})()");print('cookies',r)
    if r and('IFRAME' in r or 'consent' in r):click(1382,813);time.sleep(1.2)
FL="(()=>{document.querySelectorAll('[id*=truste],[class*=truste],[id*=consent]').forEach(e=>e.remove());const p=document.querySelector('.photo-list-photo-view');if(p)scrollTo(0,p.getBoundingClientRect().top+scrollY-150);return !!p})()"
s.at(B(16),tabnew('fl','https://www.flickr.com/search/?text=blurry%20person%20from%20behind',5,FL));s.at(B(16.45),cookies);scroll(B(16.7),3)
s.cursor([(29.0,980,520),(29.75,900,560),(B(16.4),1384,812),(B(16.5),1382,813),(30.4,870,600)])
# opens one, right click, save image as
s.at(B(17.3),tabnew('im',u_(17),1.));t_rc=B(17.8);X,Y=790,560
s.cursor([(t_rc,X,Y),(t_rc+.17,X+78,Y+104),(t_rc+.32,X+112,Y+94),(31.25,900,640)])
s.at(t_rc,lambda:(move(X,Y),_m(8),_m(0x10),time.sleep(.7)))
s.at(B(18.5),lambda:(key(ord('V')),time.sleep(2)))
s.at(B(18.95),lambda:(key(13),time.sleep(1.8),PS(f"$z=0;$({E._sw(EX)}).Refresh()"),time.sleep(.6),print('saved',os.listdir(PF))))
# then faster: open, save, open, save
s.open(B(19),EX);s.cursor([(31.5,840,620),(32.0,860,560),(32.4,800,590)])
def save(k):return lambda:(shutil.copy(KEEP+'\\'+K[k],PF),time.sleep(.8))
for j,k in enumerate((33,20,12,4,16,26,24)):s.at(B(19.5+j*.5),lambda k=k:(g_.go('im',u_(k),.5)),.05).at(B(19.75+j*.5),save(k),.05)
# missed connections
s.at(B(23),tabnew('cl','https://sydney.craigslist.org/search/mis',2.5));s.at(B(23)+.02,lambda:front(G));s.cursor([(32.7,700,600),(33.0,640,560)])
s.at(B(24.5),tabnew('cn','https://newyork.craigslist.org/search/mis',2.5));scroll(B(25.25),3)
s.at(B(26),tabnew('qz','https://www.gotoquiz.com/find_your_soul_mate',2.));scroll(B(26.6),4)
MANY=['https://en.wikipedia.org/wiki/Capgras_delusion','https://www.youtube.com/results?search_query=i+found+my+doppelganger','https://twinstrangers.net/','https://www.wikihow.com/Get-Over-a-Break-Up','https://www.urbandictionary.com/define.php?term=doppelganger','https://en.wikipedia.org/wiki/Mere-exposure_effect']
for i,x in enumerate(MANY):s.at(B(27.35+i*.5),tabnew('m%d'%i,x,1.2,WIKI if 'wikipedia' in x else ''))
s.cursor([(34.0,760,560),(35.1,900,470),(35.8,905,468)])
s.at(B(30.1),lambda:g_.js('m5',WIKI)).at(35.2,lambda:real_hang(G))
s.run()
