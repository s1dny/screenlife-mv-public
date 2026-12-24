# no choco, no setup
"""105.22-109.62: v12 a well in Luanti, v13 a raccoon in mpv, v14 Ctrl+F on how to cook ramen in the microwave"""
from s6_2_lib import *
ic=desktop();clock('03:44',25)
def lua():
    l=Luanti(520,110,1280,800);K['lua']=l;H['lua']=l.h;front(l.h)
    for w in('hello','hello?'):skey(ord('T'));time.sleep(.5);tkey(w,.04);skey(13);time.sleep(.5)
    shot('lua')
def bg():goo('countdown')
prep(bg,errs,lua,mw,mpv);clock('03:44',25)
s=S(6313/60,6577/60);s.add(Mark(),Visualizer(),Sheep(rects=tops((0,999,70,50,1330,850),(0,105.24,560,600,1260,400),(105.24,999,520,110,1280,800),(106.70,999,200,50,1120,900),(108.12,999,430,70,1400,890))),Nag());s.there('goo','cmd')
# v12: look up from the water to the opening, then drift
def cam(p):q=min(1,p*1.9);K['lua'].cam(2,.4-1.82*ease(q)+.06*p,.05+.35*p);time.sleep(.09)
s.up(105.23,'lua',d=.08);s.at(105.24,lambda:(front(H['lua']),skey(ord('T')),time.sleep(.5)),.1);s.words(WD(12));s.tween(105.22,106.95,cam);s.at(106.64,lambda:(skey(13),time.sleep(.3)),.2)
# v13: every other film frame is the next picture of the clip, words from its .srt
s.at(106.68,lambda:clock('03:49',25));s.up(Z13,'vlc',d=.08);sk=[-1]
def seek(p):
    i=int(p*(108.3-Z13)*30+.5)
    if i!=sk[0]:sk[0]=i;K['mpv'].go(R0+i/30+.004)
s.tween(Z13,108.3,seek)
# v14: found one after the other
s.at(108.08,lambda:clock('03:52',25));s.up(108.12,'mw',d=.08);w=WD(14)
def find(i,first=False):
    s.at(w[i]['t0']-.03,lambda:(spot(w[i]['w']),key(0x11,ord('A'))),.05)
def put(txt,t0,t1):
    for j,c in enumerate(txt):s.at(t0-.012+(t1-t0)*j/len(txt),lambda c=c:ch(c),.16)
for i in(0,1,2):find(i)
for i,k in enumerate((.5,.5,.6,.9,.55)):put((' ' if i>2 else '')+w[i]['w'],w[i]['t0'],w[i]['t0']+(w[i]['t1']-w[i]['t0'])*k)
s.cursor([(105.22,1180,560),(106.55,1130,600),(106.8,1090,560),(107.95,1010,640),(108.3,1240,560),(109.0,1300,620),(109.62,1275,650)])
print('show at',round(time.monotonic()-T0));s.run()
