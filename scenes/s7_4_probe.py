# choco=obsidian
import sys;sys.path[:0]=['.','scenes']
from s7_4_lib import *
import s7_4_graph as Q
o=notes();clock('04:52',25)
print(o("""(async()=>{let v=S7.p[0].leaf.view,e=v.dataEngine;let z=q=>new Promise(r=>setTimeout(r,q));e.setOptions({close:false,'collapse-filter':true,'collapse-color-groups':false,'collapse-display':true,'collapse-forces':true,colorGroups:[{query:'path:daily/2026',color:{a:1,rgb:14431557}},{query:'path:daily/2025',color:{a:1,rgb:9876725}},{query:'path:people',color:{a:1,rgb:15526372}}]});await z(3000);return JSON.stringify([Object.keys(e),Object.keys(v.renderer),v.renderer.colors,document.querySelector('.graph-controls')?.outerHTML.slice(0,3500)])})()"""));grab('out/a_panel.png')
print(o("JSON.stringify([S7.p[0].r.nodes.length,S7.p[0].n[0].id,Object.getOwnPropertyNames(app.customCss.__proto__)])"))
h=chrome('https://www.timeanddate.com/moon/phases/uk/london',700,60,1100,760,9333);time.sleep(6);grab('out/a_moon.png')
import urllib.request
print([ (x['title'],x['url']) for x in json.load(urllib.request.urlopen('http://127.0.0.1:9333/json')) if x['type']=='page'])
