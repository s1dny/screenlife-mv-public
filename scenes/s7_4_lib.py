import sys;sys.path[:0]=['.','scenes']
from lib import *
import urllib.request,websocket,glob,datetime as dt
os.makedirs('out',exist_ok=True)
VAULT=r'C:\Users\sui\Documents\notes'
PEOPLE='''the girl at the pharmacy|guy on the 412|barista (wednesdays)|lena from level 3|the other alex|bass player at the vanguard|dog park guy|person in the red scarf|marcus|noor|the locksmith|girl who laughed at the cinema|tall one at the library|someone's cousin|the busker|upstairs neighbour|dentist receptionist|ikea couple|the courier|jo (flatmate's ex)|person asleep on the train|night bus driver|guy with your jacket|girl with your bag|the new guy at work|dana|priya|woman at the post office|chess guy|umbrella person'''.split('|')
TOPICS='''you|sui|mom|flat|work|sleep|rent|tax|songs|films|recipes|dreams|trains|june|the lake|your hoodie|sheep|moon|things you said|someone like you|places|cafe on king st|passport|bikes|gym (lol)|books|doctor|christmas|birthdays|passwords hint'''.split('|')
BODY='''slept 4h|didnt go out|work was ok|rained all day|noodles again|saw %s|forgot the bins|walked home the long way|[[mom]] called|cant sleep|same dream|[[rent]] due|new song, not finished|laundry|dentist moved to thursday|bought milk|nothing|ok day actually|bus was late|cold'''.split('|')
def vault(seed=4):
    """sui's notes: a daily note for each day plus people and topics. Returns the note of every place in the graph"""
    import s7_4_graph as Q
    r=random.Random(seed);[os.makedirs(VAULT+x,exist_ok=True) for x in(r'\daily',r'\people',r'\.obsidian')]
    near=[int(i) for i in np.argsort(np.hypot(Q.BX-Q.BX[Q.HUB],Q.BY-Q.BY[Q.HUB])) if i!=Q.HUB and i not in Q.KEY.values()][:900];r.shuffle(near)
    nm={Q.HUB:'you.md',Q.KEY['slu']:'someone like you.md',Q.KEY['said']:'things you said.md'};nm.update({near.pop():f'people/{x}.md' for x in PEOPLE});nm.update({near.pop():x+'.md' for x in TOPICS if x+'.md' not in nm.values()})
    rest=[i for i in range(Q.N) if i not in nm];r.shuffle(rest);d=dt.date(2026,12,24)
    for k,i in enumerate(rest):nm[i]=f'daily/{d-dt.timedelta(k)}.md'
    ln={}
    for i,j in Q.links():ln.setdefault(i,[]).append(j)
    for i,x in nm.items():
        t=['- '+(lambda b:b%r.choice(PEOPLE) if '%s' in b else b.replace('[','').replace(']',''))(r.choice(BODY)) for _ in range(r.randint(1,4))]
        for j in ln.get(i,()):y=nm[j].split('/')[-1][:-3];t.append(r.choice(('see [[%s]]','- same as [[%s]]','- [[%s]]') if y[:2]=='20' else('- [[%s]]','- thought about [[%s]]','- dreamt about [[%s]]'))%y)
        open(VAULT+'\\'+x.replace('/','\\'),'w').write('\n'.join(t)+'\n')
    names=[nm[i] for i in range(Q.N)]
    J=lambda f,o:json.dump(o,open(f'{VAULT}\\.obsidian\\{f}.json','w'))
    J('app',{'promptDelete':False});J('appearance',{'theme':'obsidian','accentColor':'#e22a40','enabledCssSnippets':['graph colours']});os.makedirs(VAULT+r'\.obsidian\snippets',exist_ok=True);open(VAULT+r'\.obsidian\snippets\graph colours.css','w').write('\n'.join('.workspace-leaf.s-%s, .workspace-leaf.s-%s .workspace-leaf-content { --background-primary: rgb%s; --background-primary-alt: rgb%s; --text-muted: %s; --icon-color: %s; }'%(k,k,v[0],v[0],*(['#222' if k in('red','paper','ice') else '#999']*2)) for k,v in Q.SKIN.items()));J('graph',{'collapse-filter':True,'collapse-color-groups':True,'collapse-display':True,'collapse-forces':True,'showArrow':False,'textFadeMultiplier':2,'nodeSizeMultiplier':.75,'lineSizeMultiplier':.5,'close':True})
    a=os.environ['APPDATA']+r'\obsidian';os.makedirs(a,exist_ok=True);json.dump({'vaults':{'5f1c2a90be774d1e':{'path':VAULT,'ts':1782000000000,'open':True}},'updateDisabled':True},open(a+r'\obsidian.json','w'));return names
class Obs:
    def __init__(s,port=9555,flags=('--use-angle=d3d11-warp','--ignore-gpu-blocklist')):
        P=[p for p in(os.environ['LOCALAPPDATA']+r'\Programs\Obsidian\Obsidian.exe',os.environ['LOCALAPPDATA']+r'\Obsidian\Obsidian.exe',r'C:\Program Files\Obsidian\Obsidian.exe') if os.path.exists(p)];print(P)
        subprocess.Popen([P[0],f'--remote-debugging-port={port}','--remote-allow-origins=*','--no-sandbox',*flags,'--disable-renderer-backgrounding','--disable-background-timer-throttling','--disable-backgrounding-occluded-windows'],stdout=open('out/obs.txt','w'),stderr=-2);s.port=port;e=time.monotonic()+60;s.n=0
        while time.monotonic()<e:
            time.sleep(1)
            try:
                T=[x for x in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json')) if x['type']=='page' and 'index.html' in x['url']]
                if T:s.ws=websocket.create_connection(T[0]['webSocketDebuggerUrl'],timeout=120,suppress_origin=True);break
            except OSError as x:err=x
        else:grab('out/fail.png');raise SystemExit('no obsidian '+open('out/obs.txt').read()[-1500:])
        s.h=win('Obsidian',30)
    def __call__(s,js):
        s.n+=1;s.ws.send(json.dumps({'id':s.n,'method':'Runtime.evaluate','params':{'expression':js,'awaitPromise':True,'returnByValue':True,'userGesture':True}}))
        while 1:
            r=json.loads(s.ws.recv())
            if r.get('id')==s.n:
                q=r.get('result',{})
                if 'exceptionDetails' in q:print('JS',str(q['exceptionDetails'])[:900])
                return q.get('result',{}).get('value')
JS="""window.S7={p:[],dark:true,
skin(k,name,line){let o=this.p[k];if(o.skin!==name){let c=o.leaf.containerEl.classList;for(let x of [...c])if(x.startsWith('s-'))c.remove(x);c.add('s-'+name);o.skin=name}if(o.r.colors&&o.r.colors.line)o.r.colors.line={a:1,rgb:line}},
take(leaf,ids){let r=leaf.view.renderer;r.worker.terminate();r.workerResults=null;r.interactiveEl.style.pointerEvents='none';r.cancelRender&&r.cancelRender();r.cancelRender=null;r.queueRender=()=>{};let n=ids?ids.map(i=>r.nodeLookup[i]):r.nodes;let bad=n.filter(x=>!x).length;let o={r,n,leaf};this.p.push(o);return [this.p.length-1,n.length,bad,r.links.length,r.width,r.height]},
put(k,b,z,cx,cy,hi,tf){let {r,n}=this.p[k];if(tf!=null)r.fTextShowMult=tf;let u=Uint8Array.from(atob(b),c=>c.charCodeAt(0)),f=new Float32Array(u.buffer),m=f.length/3;for(let i=0;i<m;i++){let q=n[i];if(!q)continue;q.x=f[i*3];q.y=f[i*3+1];q.fadeAlpha=1;q.color={a:1,rgb:f[i*3+2]};if(q.circle&&hi==null)q.circle.tint=f[i*3+2]}
 r.workerResults=null;r.highlightNode=hi==null?null:n[hi];r.targetScale=z;r.setScale(z);r.setPan(r.width/2-cx*z,r.height/2-cy*z);r.idleFrames=0;r.renderCallback()},
theme(d){if(d===this.dark)return;this.dark=d;document.body.classList.toggle('theme-dark',d);document.body.classList.toggle('theme-light',!d);for(let x of this.p)x.r.testCSS()},
paint(){return new Promise(q=>requestAnimationFrame(()=>requestAnimationFrame(()=>q(1))))}};1"""
def pack(P,C):
    import base64;a=np.empty((len(P),3),'f4');a[:,:2]=P;c=np.clip(C,0,255).astype(int);a[:,2]=(c[:,0]<<16)+(c[:,1]<<8)+c[:,2];return base64.b64encode(a.tobytes()).decode()
def notes(side=False,flags=('--use-angle=d3d11-warp','--ignore-gpu-blocklist'),fresh=True):
    """Obsidian maximised on the graph of the whole vault, layout handed to s7_4_graph"""
    import s7_4_graph as Q
    nm=vault();fresh and desktop();o=Obs(flags=flags);time.sleep(4);u.ShowWindow(o.h,3)
    for _ in range(40):
        time.sleep(1)
        if (o("app.vault.getMarkdownFiles().length+(app.metadataCache.inProgressTaskCount?0:0)") or 0)>=len(nm):break
    for _ in range(90):
        time.sleep(1)
        if not o("[...document.querySelectorAll('.notice')].some(x=>/index/i.test(x.textContent))"):break
    time.sleep(6);o("document.querySelectorAll('.notice').forEach(x=>x.remove());document.querySelectorAll('.modal-close-button').forEach(x=>x.click());app.commands.executeCommandById('graph:open')");time.sleep(6)
    side or o("app.workspace.leftSplit.collapse()");time.sleep(1.5);o(JS);print('take',o("JSON.stringify(S7.take(app.workspace.getLeavesOfType('graph')[0],%s))"%json.dumps(nm)));return o
class Each:
    """call f(t) on every recorded frame between a and b"""
    def __init__(s,a,b,f):s.a,s.b,s.f=a,b,f
    def draw(s,t):
        if s.a-1e-6<=t<s.b-1e-6:s.f(t)
class Feed:
    """a console program whose recorded output is let out piece by piece: out(n) = up to byte n"""
    def __init__(s,port):import socket;s.v=socket.socket();s.v.bind(('127.0.0.1',port));s.v.listen(1);s.k=None;s.a=0
    def out(s,b):
        s.k=s.k or s.v.accept()[0]
        if b>s.a:s.k.sendall(f'{s.a} {b}\n'.encode());s.k.recv(1);s.a=b
