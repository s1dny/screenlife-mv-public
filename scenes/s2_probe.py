import sys;sys.path.insert(0,'.')
from lib import *
import urllib.request,urllib.parse,websocket
os.makedirs('out',exist_ok=True);desktop();clock('23:56',24)
U=[l.split(' ',1) for l in open('assets/s2/probe.txt').read().split('\n') if l]
H=chrome('about:blank',200,20,1400,1000,port=9400,extra=['--force-device-scale-factor=1.25'])
def J(p,m='GET'):return json.loads(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:9400/json'+p,method=m),timeout=20).read())
for i,(n,x) in enumerate(U):
    try:
        r=J('/new?'+urllib.parse.quote(x,safe=':/?&=%+-_.~'),'PUT');time.sleep(6)
        w=websocket.create_connection(r['webSocketDebuggerUrl'],timeout=15);w.send(json.dumps(dict(id=1,method='Runtime.evaluate',params=dict(expression="JSON.stringify([document.title,location.href,document.body.innerText.slice(0,300)])",returnByValue=True))))
        while 1:
            q=json.loads(w.recv())
            if q.get('id')==1:break
        print(n,q['result']['result'].get('value'),flush=True);w.close()
        from PIL import ImageGrab;ImageGrab.grab((193,20,1607,1027)).save(f'out/s{i:03}_{n}.png')
    except Exception as e:print(n,'FAIL',repr(e),flush=True)
