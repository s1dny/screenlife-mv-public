# choco=obsidian
import sys;sys.path[:0]=['.','scenes']
from s7_4_lib import *
import s7_4_graph as Q
T0,T1=8111/60,8442/60                                       # 135.18 140.70
o=notes();clock('04:52',25);B=Q.B
print(o("""(async()=>{let w=app.workspace,m=S7.p[0].leaf,Z=q=>new Promise(r=>setTimeout(r,q)),L=[m];
let mk=async(from,dir,y)=>{let l=w.createLeafBySplit(from,dir);await l.setViewState({type:'graph',state:{}});await Z(300);l.view.dataEngine.setOptions({search:'path:"daily/'+y+'"',close:true,'textFadeMultiplier':3,'nodeSizeMultiplier':1.5,'lineSizeMultiplier':.5});l.view.dataEngine.requestUpdateSearch.run&&l.view.dataEngine.requestUpdateSearch.run();await Z(1500);return l};
let c2=await mk(m,'vertical',2026),c3=await mk(c2,'vertical',2025),c4=await mk(c3,'vertical',2024);
let r1=await mk(m,'horizontal',2023),r2=await mk(c2,'horizontal',2022),r3=await mk(c3,'horizontal',2025),r4=await mk(c4,'horizontal',2024);
S7.L=[m,c2,r1,r2,c3,c4,r3,r4];let out=[];for(let l of S7.L.slice(1))out.push(S7.take(l));
S7.show=n=>{S7.n=n;S7.L.forEach((l,i)=>{let g=l.parent.containerEl;g.style.display=i<n?'':'none'});for(let l of S7.L){let p=l.parent.parent.containerEl;let any=S7.L.some((x,i)=>i<n&&x.parent.parent===l.parent.parent);if(l.parent.parent!==w.rootSplit)p.style.display=any?'':'none'}S7.p[0].r.setRenderOptions({textFadeMultiplier:2,nodeSizeMultiplier:n>1?1.5:.75,lineSizeMultiplier:.5});S7.p.forEach((x,i)=>i<n&&x.r.onResize());return S7.p.map(x=>[x.r.width,x.r.height,x.n.length])};
S7.show(1);await Z(500);S7.p[0].r.onResize();return JSON.stringify([out,app.customCss.enabledSnippets&&[...app.customCss.enabledSnippets],S7.p[0].r.colors])})()"""))
# the notes themselves, opened one after the other
r=random.Random(12);D=sorted(glob.glob(VAULT+r'\daily\2026-*.md'));F=[f for f in D if 60<os.path.getsize(f)<150];r.shuffle(F);NP=[]
F=[VAULT+r'\people\night bus driver.md',VAULT+r'\people\girl with your bag.md',VAULT+r'\someone like you.md',*F]
POS=[(70,90),(1250,120),(640,600),(980,330),(180,560),(1330,640),(420,250),(860,80),(1090,560),(60,330)]
for i,(x,y) in enumerate(POS):
    h=app(['notepad.exe',F[i]],'Notepad',x,y,r.randrange(470,620),r.randrange(210,300))
    if h:alpha(h,0);NP.append(h)
WH=json.loads(o("JSON.stringify(S7.show(1))"));now=[1];PAR=(0,1,1,0,0,1,1,0);COL=(0,1,0,1,2,3,2,3);ROW=(0,0,1,1,0,0,1,1);front(o.h)
def f(t):
    n=1 if t<B(23) or t>=B(28) else 2 if t<B(24) else 4 if t<B(25) else 8
    if n!=now[0]:now[0]=n;o(f"S7.show({n})");time.sleep(.4);WH[:]=json.loads(o(f"JSON.stringify(S7.show({n}))"));print(n,WH[:n])
    if n==1:
        P,C=Q.state4(t);x,y,z=Q.cam4(t);k=Q.skin(t);o(f"S7.skin(0,'{k}',{Q.line(k)});S7.put(0,'{pack(P,C)}',{z},{x},{y},{Q.HUB if t>=B(30.35) else 'null'},{0 if t>=B(30.35) else 2})")
    else:
        q=int((t-B(23))/.182705+1e-6);J=[]                    # half beats
        for i in range(n):
            w,h,m=WH[i];kind='bust' if n==2 and i==0 else 'moon' if n==2 else ('star','moon')[(PAR[i]+q//2)%2] if n==4 else 'moon' if t<B(26) else 'star' if t<B(27) else 'bust'
            a,b=('black','red') if t<B(24) else('night','ice') if t<B(25) else('black','black') if t<B(25.5) else('black','ice') if t<B(26) else('red','paper') if t<B(27) else('black','red')
            k=(a,b)[(PAR[i]+q)%2];M=min(m,360);z=min(w,h)/1010
            ph=COL[i]+4*ROW[i]+q if kind=='moon' and n==8 else i+q//2
            if n==2 and i==0:P,C=Q.person(t,-.5 if q%2 else -.36,k,False);z=.93*min(w,h)/1010
            else:
                P,C=Q.pane(kind,t,M,k,ph,min(1.9,w/h))
                if m>M:e=np.full((m-M,2),1e5,'f4');P=np.concatenate([P,e]);C=np.concatenate([C,np.zeros((m-M,3))])
            J.append(f"S7.skin({i},'{k}',{Q.line(k)});S7.put({i},'{pack(P,C)}',{z},0,0,null,3)")
        o(';'.join(J))
    o("S7.paint()")
f(T0);s=Show(T0,T1);s.at(T0,lambda:front(o.h));s.add(Each(T0,T1,f),Sheep(),Nag())
for i,h in enumerate(NP):s.open(B(27)+.02+i*.034,h,d=.02)
s.at(B(28)-.001,lambda:[u.ShowWindow(h,0) for h in NP])
s.cursor([(T0,1300,800),(B(18),1510,760),(B(20.5),1180,690),(B(23),970,560),(B(25),1030,520),(B(27),1240,300),(B(28),1290,390),(B(29.8),1330,420),(B(30.6),1080,640),(T1,1076,644)])
s.run()
