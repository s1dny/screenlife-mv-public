from s1_lib import *
T(element_install);desk();clock('23:40')
def f():
    h,js=element((110,50,1480,920),1.85);sh('e1');print(js("new Promise(r=>{const i=new Image();i.onload=()=>r('LOADED');i.onerror=()=>r('ERR');i.src='http://localhost:8008/_matrix/client/v1/media/thumbnail/localhost/a_mom.jpg';setTimeout(()=>r('TIMEOUT'),5000)})"),js("fetch('http://localhost:8008/_matrix/client/v1/media/thumbnail/localhost/a_mom.jpg').then(r=>r.status,e=>String(e))"),js("[...document.images].map(i=>i.src).join(' ')"),js("(document.querySelector('meta[http-equiv]')||{}).content"),js("navigator.serviceWorker.getRegistrations().then(r=>r.length)"));fr(h);print(js("(()=>{const e=document.querySelector('[contenteditable=true]');e.focus();const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()"))
    move(1200,500)
    for i in range(6):wheel(1);time.sleep(.2)
    time.sleep(1);sh('e2')
    for i in range(6):wheel(1);time.sleep(.2)
    time.sleep(1);sh('e3')
    for i in range(20):wheel(-1);time.sleep(.05)
    for c in'someone like you':ch(c)
    time.sleep(1);sh('e4')
T(f)
def g():
    h,js=google((360,90,1200,900),1.75,TABS);sh('g1')
    for c in'someone like you':ch(c);time.sleep(.05)
    time.sleep(1.5);sh('g2');js("document.querySelectorAll('li').length")
T(g)
