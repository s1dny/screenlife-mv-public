import sys;sys.path.insert(0,".")
from lib import *;from lib import _k
WD=r'C:\luanti\worlds\our place'
MOD=r'''
local wp=minetest.get_worldpath().."/fire.txt"
local def=table.copy(minetest.registered_nodes["fire:permanent_flame"].tiles)
def[1].animation.length=12
minetest.override_item("fire:permanent_flame",{tiles=def})
minetest.register_node("ours:gasoline",{description="gasoline",tiles={"tnt_top.png","tnt_bottom.png","tnt_side.png"}})
local spots={} local house={} local gone=0 local lit=0 local ready=false
local function build()
 local S=function(x,y,z,n,p) minetest.set_node({x=x,y=y,z=z},{name=n,param2=p or 0}) end
 local G=8
 for x=-14,16 do for z=-12,18 do for y=G+1,G+14 do S(x,y,z,"air") end S(x,G,z,"default:dirt_with_grass") end end
 for x=-4,4 do for z=0,6 do
  S(x,G,z,"default:cobble")
  for y=G+1,G+4 do
   if x==-4 or x==4 or z==0 or z==6 then
    local c=(x==-4 or x==4) and (z==0 or z==6)
    S(x,y,z,c and "default:tree" or "default:wood")
   end end end end
 for _,x in ipairs({-2,2,3}) do for y=G+2,G+3 do S(x,y,0,"default:glass") end end
 for y=G+2,G+3 do S(-4,y,3,"default:glass") S(-4,y,2,"default:glass") end
 S(0,G+1,0,"air") S(0,G+2,0,"air") minetest.set_node({x=0,y=G+1,z=0},{name="doors:door_wood_a",param2=0})
 for i=0,4 do for x=-5,5 do S(x,G+4+i,-1+i,"stairs:stair_acacia_wood",0) S(x,G+4+i,7-i,"stairs:stair_acacia_wood",2) end end
 for x=-5,5 do S(x,G+8,3,"default:acacia_wood") end
 for i=1,3 do for z=i,6-i do S(-4,G+4+i,z,"default:wood") S(4,G+4+i,z,"default:wood") end end
 for y=G+4,G+10 do S(3,y,4,"default:brick") end
 for _,p in ipairs({{-1,3,1},{1,3,1},{3,3,5},{-3,3,5}}) do S(p[1],G+p[2],p[3],"default:meselamp") end
 S(-1,G+3,-1,"default:torch_wall",4) S(1,G+3,-1,"default:torch_wall",4)
 for x=-9,8 do if x~=0 then S(x,G+1,-4,"default:fence_wood") end end
 for z=-3,-1 do S(0,G,z,"default:gravel") end S(0,G,-4,"default:gravel") S(0,G,-5,"default:gravel")
 for _,p in ipairs({{-3,-2},{-2,-2},{3,-2},{5,-2},{4,-3}}) do S(p[1],G+1,p[2],"flowers:rose") end
 for _,p in ipairs({{-7,1,-2},{-6,1,-2},{-6,1,-1},{-6,2,-2},{-7,1,-1},{-7,2,-1},{-6,1,0}}) do S(p[1],G+p[2],p[3],"ours:gasoline") end
 -- where flames can stand: air touching the barrels or the house, nearest first
 local D={{1,0,0},{-1,0,0},{0,1,0},{0,-1,0},{0,0,1},{0,0,-1}}
 for x=-9,6 do for y=G+1,G+12 do for z=-3,8 do
  if minetest.get_node({x=x,y=y,z=z}).name=="air" and not(x>-4 and x<4 and z>0 and z<6 and y<G+5) then
   for _,d in ipairs(D) do local n=minetest.get_node({x=x+d[1],y=y+d[2],z=z+d[3]}).name
    if n=="ours:gasoline" or n:find("wood") or n=="default:tree" or n:find("glass") then
     local dx,dy,dz=x+7,(y-G-2)*1.1,z+2
     spots[#spots+1]={p={x=x,y=y,z=z},d=dx*dx+dy*dy+dz*dz+((x*7+y*13+z*5)%9)*2} break end end end
 end end end
  for x=-5,5 do for y=G+1,G+12 do for z=-1,7 do local n=minetest.get_node({x=x,y=y,z=z}).name
  if n:find("wood") or n:find("glass") then house[#house+1]={p={x=x,y=y,z=z},d=(x+7)^2-y*y*.6+z*z*.5+((x*7+y*13+z*5)%11)*9} end end end end
 table.sort(house,function(a,b) return a.d<b.d end)
 table.sort(spots,function(a,b) return a.d<b.d end)
 local keep={} for i,s in ipairs(spots) do if (s.p.x*7+s.p.y*11+s.p.z*5)%6<5 then keep[#keep+1]=s end end spots=keep ready=true
 local f=io.open(minetest.get_worldpath().."/ready.txt","w") f:write(#spots) f:close()
end
minetest.register_on_joinplayer(function(p)
 minetest.set_timeofday(0.80)
 p:set_physics_override({gravity=0,speed=0,jump=0}) p:set_pos({x=-5.6,y=10.3,z=-10.5})
 p:set_look_horizontal(-0.30) p:set_look_vertical(-0.04)
 p:hud_set_flags({crosshair=false,minimap=false})
 local inv=p:get_inventory() inv:set_list("main",{"default:torch 12","ours:gasoline 7","flowers:rose","fire:flint_and_steel","doors:door_wood"})
 minetest.after(1,function() minetest.emerge_area({x=-32,y=0,z=-32},{x=32,y=32,z=48},function(_,_,left) if left==0 then minetest.after(1,function() build()
  minetest.chat_send_all("*** you left the game.") end) end end) end)
end)
minetest.register_on_chat_message(function(n,m) if m:sub(1,1)~="/" then minetest.chat_send_all("<sui> "..m) return true end end)
minetest.register_globalstep(function()
 if not ready then return end
 local f=io.open(wp) if not f then return end
 local v=tonumber(f:read("*a")) or 0 f:close() local n=math.floor(math.min(1,v)*#spots)
 -- past 1 the house comes down: a block goes, and two of three flames that stood on it
 local m=math.floor(math.max(0,v-1)*#house)
 while gone<m do gone=gone+1 local p=house[gone].p minetest.set_node(p,{name=p.y<10 and (p.x+p.y*3+p.z)%3==0 and "fire:permanent_flame" or "air"})
  for _,d in ipairs({{1,0,0},{-1,0,0},{0,1,0},{0,0,1},{0,0,-1}}) do local a={x=p.x+d[1],y=p.y+d[2],z=p.z+d[3]}
   if (a.y>9 or (a.x*5+a.y*3+a.z*7)%3==0) and minetest.get_node(a).name=="fire:permanent_flame" then minetest.set_node(a,{name="air"}) end end end
 while lit<n do lit=lit+1 local p=spots[lit].p minetest.set_node(p,{name="fire:permanent_flame"})
  if lit%3==0 and lit>40 then local q=spots[lit-40].p for _,d in ipairs({{0,-1,0},{0,0,1}}) do local a={x=q.x+d[1],y=q.y+d[2],z=q.z+d[3]} local m=minetest.get_node(a).name
   if m:find("wood") or m:find("stair") then minetest.set_node(a,{name="air"}) end end end end
end)
'''
def sk(v):_k(v,u.MapVirtualKeyW(v,0),0);_k(v,u.MapVirtualKeyW(v,0),2)
def luanti(x,y,w,h):
    os.makedirs(WD+r'\worldmods\ours',exist_ok=True)
    open(WD+r'\world.mt','w').write('gameid = minetest\nbackend = sqlite3\nplayer_backend = sqlite3\nauth_backend = sqlite3\nworld_name = our place\ncreative_mode = true\nenable_damage = false\n')
    open(WD+r'\worldmods\ours\init.lua','w').write(MOD);open(WD+r'\worldmods\ours\mod.conf','w').write('name = ours\ndepends = default, fire, doors, stairs, flowers, tnt\n')
    open(r'C:\luanti\sui.conf','w').write(f'screen_w = {w}\nscreen_h = {h-30}\nwindow_maximized = false\nfullscreen = false\nchat_font_size = 54\nfont_size = 18\nconsole_alpha = 150\nenable_sound = false\nmute_sound = true\nenable_clouds = false\nfps_max = 30\nfps_max_unfocused = 30\nenable_damage = false\ncreative_mode = true\nviewing_range = 70\nviewport_range = 70\npause_on_lost_focus = false\ntime_speed = 0\nmg_name = flat\nfixed_map_seed = 7\nenable_fire = false\nkeep_mouse = false\nshow_debug = false\nvideo_driver = opengl\nrecent_chat_messages = 4\nfov = 72\nview_bobbing_amount = 0\ncinematic = false\nautojump = false\nenable_fog = true\nhud_scaling = 1.4\n')
    a=app([r'C:\luanti\bin\luanti.exe','--config',r'C:\luanti\sui.conf','--world',WD,'--go'],'luanti',x,y,w,h,cwd=r'C:\luanti\bin')
    for _ in range(90):
        time.sleep(1)
        if os.path.exists(WD+r'\ready.txt'):break
    print('luanti spots',os.path.exists(WD+r'\ready.txt') and open(WD+r'\ready.txt').read());time.sleep(5);place(a,x,y,w,h);front(a);time.sleep(1);sk(ord('T'));time.sleep(1.5);return a
def fire(p):open(WD+r'\fire.txt','w').write(f'{p:.4f}')
nt_=C.WinDLL('ntdll');nt_.NtSuspendProcess.argtypes=nt_.NtResumeProcess.argtypes=[W.HANDLE];k32.OpenProcess.restype=W.HANDLE;_H={}
def _ph(h):
    if h not in _H:p=W.DWORD();u.GetWindowThreadProcessId(h,C.byref(p));_H[h]=k32.OpenProcess(0x800,False,p.value)
    return _H[h]
def suspend(h):nt_.NtSuspendProcess(_ph(h))
def resume(h):nt_.NtResumeProcess(_ph(h))
class Still:
    """add last: holds the game on a finished picture while the screen is read (it clears its window before every frame); resume() right after the read"""
    def __init__(s,h,t0):s.h,s.t0,s.d,s.scr,s.n=h,t0,DIB(300,130),u.GetDC(None),0
    def draw(s,t):
        if t<s.t0:return
        for k in range(60):
            time.sleep(.05 if k==0 else .012);suspend(s.h);dwm.DwmFlush();dwm.DwmFlush();r=W.RECT();u.GetWindowRect(s.h,C.byref(r));g.BitBlt(s.d.dc,0,0,300,130,s.scr,r.right-390,r.top+42,0xCC0020);g.GdiFlush();a=s.d.a[...,:3]
            if not(a.mean()>25 and a.std()<3):break
            s.n+=1;resume(s.h)
        else:print('STILL blank',t);suspend(s.h)
