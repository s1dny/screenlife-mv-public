"""a small Matrix homeserver on localhost:8008 for two people and a few quiet rooms. Speaks the client-server API to Element. Rooms and messages: scenes/s1_talk.py"""
import json,time,threading,datetime,re,os,sys
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from urllib.parse import urlparse,parse_qs,unquote
from s1_talk import ROOMS,ME,PICS
D=':localhost';me=f'@{ME}{D}'
def ts(s):
    """local time as Windows has it (Python's own idea of the time zone can be older than the PC's)"""
    d=datetime.datetime.strptime('2026-'+s,'%Y-%m-%d %H:%M')
    if os.name=='nt':
        import ctypes as C;A=C.c_uint16*8;a=A(d.year,d.month,0,d.day,d.hour,d.minute,0,0);b=A();C.windll.kernel32.TzSpecificLocalTimeToSystemTime(None,a,b);d=datetime.datetime(b[0],b[1],b[3],b[4],b[5],tzinfo=datetime.timezone.utc)
    return int(d.timestamp()*1000)
R={}
def build():
    for i,(name,dm,who,msgs,unread) in enumerate(ROOMS):
        rid=f'!r{i}{D}';E=[];st=[];n=[0];t0=ts(msgs[0][0])-86400000
        def ev(ty,c,sender,t,key=None):
            n[0]+=1;e=dict(type=ty,content=c,sender=sender,origin_server_ts=t,event_id=f'$e{i}x{n[0]:04}',room_id=rid,unsigned={})
            if key is not None:e['state_key']=key
            return e
        U={u_:f'@{re.sub("[^a-z0-9]","",u_.lower())}{D}' for u_ in who};U[ME]=me
        st.append(ev('m.room.create',dict(creator=me,room_version='10'),me,t0,''))
        for u_,uid in U.items():
            c=dict(membership='join',displayname=u_)
            if u_ in PICS:c['avatar_url']=f'mxc://localhost/{PICS[u_][:-4]}'
            if dm:c['is_direct']=True
            st.append(ev('m.room.member',c,uid,t0,uid))
        st.append(ev('m.room.power_levels',dict(users={me:100},users_default=0,events_default=0),me,t0,''));st.append(ev('m.room.join_rules',dict(join_rule='invite'),me,t0,''));st.append(ev('m.room.history_visibility',dict(history_visibility='shared'),me,t0,''))
        if not dm:st.append(ev('m.room.name',dict(name=name),me,t0,''))
        if name in PICS and not dm:st.append(ev('m.room.avatar',dict(url=f'mxc://localhost/{PICS[name][:-4]}'),me,t0,''))
        k=0;last=None
        for d,w,m in msgs:
            t=ts(d);t=max(t,last+7000) if last else t;last=t                            # same minute: a few seconds apart
            if m.startswith('img:'):
                f=m[4:];from PIL import Image;W_,H_=Image.open(os.path.join('assets/s1/chat',f)).size;c=dict(msgtype='m.image',body=f,url=f'mxc://localhost/{f[:-4]}',info=dict(w=W_,h=H_,mimetype='image/jpeg',size=os.path.getsize(os.path.join('assets/s1/chat',f))))
            else:c=dict(msgtype='m.text',body=m)
            E.append(ev('m.room.message',c,U[w],t))
        R[rid]=dict(name=name,dm=dm,U=U,state=st,E=E,unread=unread)
def sync():
    J={}
    for rid,r in R.items():
        last=r['E'][-1];o=[u_ for u_ in r['U'].values() if u_!=me];mine=r['E'][-1-r['unread']]['event_id'];rc={}
        rc.setdefault(mine,{}).setdefault('m.read',{})[me]=dict(ts=last['origin_server_ts'])
        for x in o:rc.setdefault(last['event_id'],{}).setdefault('m.read',{})[x]=dict(ts=last['origin_server_ts'])
        J[rid]=dict(summary={'m.heroes':o[:5],'m.joined_member_count':len(r['U']),'m.invited_member_count':0},state=dict(events=r['state']),timeline=dict(events=r['E'][-80:],limited=False,prev_batch='p0'),ephemeral=dict(events=[dict(type='m.receipt',content=rc)]),
            account_data=dict(events=[dict(type='m.fully_read',content=dict(event_id=mine))]),unread_notifications=dict(notification_count=r['unread'],highlight_count=0))
    dm={}
    for rid,r in R.items():
        if r['dm']:
            for x in r['U'].values():
                if x!=me:dm.setdefault(x,[]).append(rid)
    return dict(next_batch='s1',rooms=dict(join=J,invite={},leave={}),presence=dict(events=[dict(type='m.presence',sender=x,content=dict(presence='offline')) for x in dm]),account_data=dict(events=[dict(type='m.direct',content=dm),dict(type='m.push_rules',content=PUSH)]),to_device=dict(events=[]),device_lists=dict(changed=[],left=[]),device_one_time_keys_count=dict(signed_curve25519=50),device_unused_fallback_key_types=['signed_curve25519'])
PUSH={'global':dict(override=[],content=[],room=[],sender=[],underride=[dict(rule_id='.m.rule.room_one_to_one',default=True,enabled=True,conditions=[dict(kind='room_member_count',**{'is':'2'}),dict(kind='event_match',key='type',pattern='m.room.message')],actions=['notify',dict(set_tweak='sound',value='default')]),dict(rule_id='.m.rule.message',default=True,enabled=True,conditions=[dict(kind='event_match',key='type',pattern='m.room.message')],actions=['notify'])])}
AD={}
LATE=[]
def push(room,who,text):
    """a message arrives now"""
    rid=next(k for k,r in R.items() if r['name']==room);r=R[rid];LATE.append((rid,dict(type='m.room.message',content=dict(msgtype='m.text',body=text),sender=r['U'][who],origin_server_ts=int(time.time()*1000),event_id=f'$late{len(LATE)}',room_id=rid,unsigned={})))
class H(BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a):pass
    def out(s,o,code=200,ct='application/json'):
        b=o if isinstance(o,bytes) else json.dumps(o).encode();s.send_response(code)
        for k,v in{'Content-Type':ct,'Content-Length':str(len(b)),'Access-Control-Allow-Origin':'*','Access-Control-Allow-Methods':'GET, POST, PUT, DELETE, OPTIONS','Access-Control-Allow-Headers':'*, Authorization, Content-Type, X-Requested-With','Cross-Origin-Resource-Policy':'cross-origin','Access-Control-Allow-Private-Network':'true'}.items():s.send_header(k,v)
        s.end_headers();s.wfile.write(b)
    def do_OPTIONS(s):s.out({})
    def go(s):
        n=int(s.headers.get('Content-Length') or 0);b=s.rfile.read(n);B=json.loads(b) if b[:1]==b'{' else {};q=urlparse(s.path);p=unquote(q.path);Q=parse_qs(q.query);m=s.command
        LOG.write(f'{m} {s.path[:200]}\n');LOG.flush()
        nf=lambda:s.out(dict(errcode='M_NOT_FOUND',error='Not found'),404)
        p=re.sub(r'^/_matrix/client/(r0|v1|v3|unstable)','',p) if p.startswith('/_matrix/client') else p
        if p=='/_matrix/client/versions' or p.endswith('/versions'):return s.out(dict(versions=['r0.6.1']+[f'v1.{i}' for i in range(1,12)],unstable_features={}))
        if p=='/login':return s.out(dict(flows=[dict(type='m.login.password')])) if m=='GET' else s.out(dict(user_id=me,access_token='t',device_id='SUIPC',home_server='localhost'))
        if p=='/sync':
            if 'since' not in Q:return s.out(sync())
            e=time.time()+min(25,int(Q.get('timeout',['0'])[0])/1000);n0=int(Q['since'][0][1:])
            while len(LATE)<n0 and time.time()<e:time.sleep(.01)
            if len(LATE)>=n0:
                rid,ev_=LATE[n0-1];c=sum(1 for a,_ in LATE[:n0] if a==rid)+R[rid]['unread'];return s.out(dict(next_batch=f's{n0+1}',rooms=dict(join={rid:dict(timeline=dict(events=[ev_],limited=False,prev_batch='p1'),state=dict(events=[]),ephemeral=dict(events=[]),account_data=dict(events=[]),unread_notifications=dict(notification_count=c,highlight_count=0))}),device_one_time_keys_count=dict(signed_curve25519=50),device_unused_fallback_key_types=['signed_curve25519']))
            return s.out(dict(next_batch=Q['since'][0],device_one_time_keys_count=dict(signed_curve25519=50),device_unused_fallback_key_types=['signed_curve25519']))
        if p=='/account/whoami':return s.out(dict(user_id=me,device_id='SUIPC',is_guest=False))
        if p=='/capabilities':return s.out(dict(capabilities={'m.room_versions':{'default':'10','available':{'10':'stable'}},'m.change_password':{'enabled':True}}))
        if p.startswith('/pushrules'):return s.out(PUSH)
        if p=='/keys/upload':return s.out(dict(one_time_key_counts=dict(signed_curve25519=50)))
        if p=='/keys/query':return s.out(dict(device_keys={},failures={},master_keys={},self_signing_keys={},user_signing_keys={}))
        if p in('/keys/claim',):return s.out(dict(one_time_keys={}))
        if p=='/keys/changes':return s.out(dict(changed=[],left=[]))
        if p=='/devices':return s.out(dict(devices=[dict(device_id='SUIPC',display_name='sui-pc')]))
        if p=='/voip/turnServer':return s.out({})
        if x:=re.match(r'/user/[^/]+/filter',p):return s.out(dict(filter_id='1') if m=='POST' else {})
        if x:=re.match(r'/user/[^/]+/(.*account_data/.*)',p):
            if m=='PUT':AD[x[1]]=B;return s.out({})
            return s.out(AD[x[1]]) if x[1] in AD else nf()
        if x:=re.match(r'/profile/([^/]+)(/\w+)?',p):
            for r in R.values():
                for n_,uid in r['U'].items():
                    if uid==x[1]:
                        o=dict(displayname=n_);n_ in PICS and o.update(avatar_url=f'mxc://localhost/{PICS[n_][:-4]}');return s.out(o)
            return nf()
        if x:=re.search(r'/(?:media/v\d|media)/(?:thumbnail|download)/[^/]+/([^/?]+)',p):
            f=os.path.join('assets/s1/chat',x[1].removesuffix('.jpg')+'.jpg');return s.out(open(f,'rb').read(),200,'image/jpeg') if os.path.exists(f) else nf()
        if p.endswith('/media/v3/config') or p=='/media/config':return s.out({'m.upload.size':50000000})
        if x:=re.match(r'/rooms/([^/]+)/(.*)',p):
            r=R.get(x[1]);k=x[2]
            if not r:return nf()
            if k=='messages':return s.out(dict(chunk=r['E'][:-80][::-1]+r['state'][::-1] if Q.get('from',[''])[0]=='p0' else [],start='p0',state=[]))
            if k=='members':return s.out(dict(chunk=[e for e in r['state'] if e['type']=='m.room.member']))
            if k=='state':return s.out(r['state'])
            if k.startswith('send/'):return s.out(dict(event_id=f'$s{time.time_ns()}'))
            if k.startswith('context/'):
                i=next((i for i,e in enumerate(r['E']) if e['event_id'] in k),0);return s.out(dict(event=r['E'][i],events_before=r['E'][:i][::-1],events_after=r['E'][i+1:],state=r['state'],start='p1',end='p2'))
            if k.startswith(('receipt','read_markers','typing')):return s.out({})
            if k.startswith(('relations','threads')):return s.out(dict(chunk=[]))
            return nf()
        if p.startswith('/presence'):return s.out({} if m=='PUT' else dict(presence='offline'))
        if p.startswith('/thirdparty'):return s.out({})
        return nf()
    do_GET=do_POST=do_PUT=do_DELETE=go
def start():
    global LOG;os.makedirs('out',exist_ok=True);LOG=open('out/hs.txt','w');build();h=ThreadingHTTPServer(('127.0.0.1',8008),H);h.daemon_threads=True;h.handle_error=lambda *a:None;threading.Thread(target=h.serve_forever,daemon=True).start()
if __name__=='__main__':start();print(json.dumps(sync())[:600])
