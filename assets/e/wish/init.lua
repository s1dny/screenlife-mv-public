-- sui fell in the well. depth 14, 3 wide, one wish
local P,ctl=vector.new(0,2,0),minetest.get_worldpath().."/ctl.txt"
local function build()
  local function s(x,y,z,n,p) minetest.swap_node({x=x,y=y,z=z},{name=n,param2=p or 0}) end
  for y=-2,16 do for x=-6,6 do for z=-6,6 do
    local r=math.max(math.abs(x),math.abs(z))
    local n="air"
    if y<=13 then n=y==13 and "default:dirt_with_grass" or y>9 and "default:dirt" or "default:stone" end
    if r==2 and y<=14 then n=(x*7+y*13+z*5)%4==0 and "default:mossycobble" or "default:cobble" end
    if r<=1 then n=y<1 and "default:cobble" or y==1 and "default:water_source" or "air" end
    s(x,y,z,n) end end end
  for y=15,16 do s(-2,y,0,"default:fence_wood");s(2,y,0,"default:fence_wood") end
  for x=-2,2 do s(x,17,0,"default:wood") end
  minetest.set_node({x=1,y=5,z=0},{name="default:torch_wall",param2=2});minetest.set_node({x=-1,y=10,z=1},{name="default:torch_wall",param2=4})
end
minetest.register_on_joinplayer(function(p)
  minetest.emerge_area({x=-32,y=-16,z=-32},{x=32,y=32,z=32},function(_,_,left) if left==0 then build() end end)
  minetest.set_timeofday(0.06);p:set_physics_override({gravity=0,speed=0,jump=0});p:set_pos(P)
  p:hud_set_flags({minimap=false,basic_debug=false});p:set_sky({type="regular",clouds=false});p:set_stars({count=2000,scale=1.4});p:set_moon({visible=true,scale=2})
  local i=p:get_inventory();i:set_list("main",{ItemStack("default:gold_ingot 1"),ItemStack("default:paper 1")})
end)
minetest.register_globalstep(function()
  local f=io.open(ctl);if not f then return end
  local y,pitch,yaw,say=f:read("n","n","n","l");f:close()
  for _,p in ipairs(minetest.get_connected_players()) do if yaw then p:set_pos({x=0,y=y,z=0});p:set_look_vertical(pitch);p:set_look_horizontal(yaw) end end
end)
minetest.register_on_chat_message(function(n,m) minetest.after(0,function() minetest.chat_send_all("*** 1 coin accepted. wishes granted: 0") end) end)
