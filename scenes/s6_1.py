# choco= setup=
"""97.93-100.83: v9 Google and a Halloween countdown, v10 a console"""
from s6_lib import *
ic=desktop();clock('03:33',25)
def cmd():
    """two real commands that already said no"""
    h=console('cmd /k prompt $P$G & cls','Command Prompt',770,120,1140,480,font=32);front(h)
    for c in('find you','where you'):tkey(c+'\n');time.sleep(1.5)
    H['cmd']=h;shot('cmd')
DAYS="(e=>{if(!e)return 0;const b=e.getBoundingClientRect();scrollBy({top:b.bottom-innerHeight+14,behavior:'instant'});return [b.x,b.y,innerHeight]})([...document.querySelectorAll('body *')].filter(e=>!e.children.length&&/^days$/i.test(e.textContent.trim())&&e.getBoundingClientRect().width).shift())"
HOLD="window.F_=window.F_||Date.now();window.D_=window.D_||Date;Date=class extends D_{constructor(...a){if(a.length)super(...a);else super(F_)}static now(){return F_}};1"   # the page's clock follows the film's, not the slower real recording
def days():K['cd']=Cdp(9334,'timeanddate');print('days',K['cd'].js(DAYS));time.sleep(.5);print(K['cd'].js(DAYS))
prep(goo,days,cmd);clock('03:33',25)
s=S(5876/60,6050/60);s.add(Mark(),Visualizer(),Sheep(rects=tops((0,999,70,50,1330,850),(99.46,999,770,120,1140,480))),Nag())
s.there('goo');s.at(97.8,lambda:(front(H['goo']),K['goo'].js(FOCUS),time.sleep(.3)));s.type('v9')
s.click(99.3,412,92);s.at(99.301,lambda:(time.sleep(.4),K['cd'].js(HOLD),K['cd'].js(DAYS),time.sleep(1.2)),.2);s.at(100.24,lambda:K['cd'].js('F_+=1000'))
s.up(99.46,'cmd',d=.1);w=WD(10);s.words(w[:2],enter=99.96);s.words(w[2:],enter=100.65)
s.cursor([(97.93,1010,600),(98.5,1150,640),(99.0,1168,655),(99.24,440,106),(99.3,412,92),(99.75,1420,420),(100.3,1540,505),(100.83,1552,498)])
print('show at',round(time.monotonic()-T0));s.run()
