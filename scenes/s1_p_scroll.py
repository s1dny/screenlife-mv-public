from s1_lib import *
element_install();desk();H,js=element((52,34,1456,906),1.85);fr(H);move(1000,500)
print('SCROLLERS',js("[...document.querySelectorAll('*')].filter(e=>e.scrollHeight>e.clientHeight+40&&e.clientHeight>150&&/auto|scroll/.test(getComputedStyle(e).overflowY)).map(e=>e.tagName+'.'+e.className+' '+e.clientWidth+'x'+e.clientHeight+'/'+e.scrollHeight+' top '+e.scrollTop).join('\\n')"))
I="[...document.querySelectorAll('img')].map(i=>i.className+' '+i.parentElement.className+' '+i.clientWidth+'x'+i.clientHeight+' '+i.src.slice(0,60)).join('\\n')"
print('IMGS',js(I))
for i in range(5):wheel(1);time.sleep(.4)
time.sleep(1.5);sh('up');print('IMGS2',js(I));print('EVENTS',js("[...document.querySelectorAll('[data-event-id]')].length"))
