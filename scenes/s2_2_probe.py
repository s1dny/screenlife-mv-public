import sys;sys.path.insert(0,'scenes')
from s2_2_lib import *
os.makedirs('out',exist_ok=True);desktop();clock('00:23',25)
U=dict(gimg='https://www.google.com/search?q=back+of+someones+head+on+a+bus&hl=en&udm=2',coat='https://www.google.com/search?q=coat+that+looks+like+a+person&hl=en&udm=2',mop='https://www.google.com/search?q=mop+that+looks+like+a+person&hl=en&udm=2',
 bing='https://www.bing.com/images/search?q=mop+that+looks+like+a+person',ddg='https://duckduckgo.com/?q=coat+that+looks+like+a+person&iax=images&ia=images',scare='https://www.wikihow.com/Make-a-Scarecrow',world='https://www.worldometers.info/world-population/',
 ebay='https://www.ebay.com/sch/i.html?_nkw=mop+with+stand',amaz='https://www.amazon.com/s?k=mop',ever=gurl('is it normal to see someone everywhere'),mopq=gurl('can you be attracted to a mop'),yt='https://www.youtube.com/results?search_query=how+to+forget+someone',quiz='https://www.gotoquiz.com/are_you_over_your_ex_6',
 quora='https://www.quora.com/search?q=mop+looks+like+my+ex',reddit='https://www.reddit.com/r/Pareidolia/',capg='https://en.wikipedia.org/wiki/Pareidolia',doc='https://www.wikihow.com/Tell-if-You%27re-Over-Someone',flickr='https://www.flickr.com/search/?text=back+of+head+bus')
H,T=web('about:blank',200,20,1300,960,9400,1.5,'a')
from PIL import ImageGrab
for i,(n,x) in enumerate(U.items()):
    try:T.go('a',x,3.5,DISMISS);print(n,T.js('a','document.title+" | "+location.href'),flush=True);ImageGrab.grab((193,20,1507,987)).save(f'out/s{i:03}_{n}.png')
    except Exception as e:print(n,'FAIL',repr(e),flush=True)
