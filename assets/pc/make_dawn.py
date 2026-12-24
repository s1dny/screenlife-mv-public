import sys,numpy as np
from PIL import Image
W=sys.argv[1];im=Image.open(W+'/assets/wall.jpg');a=np.asarray(im).astype(float)/255;y=np.linspace(0,1,1080)[:,None,None]
lum=a.mean(2,keepdims=True);l=a**.74*1.22                                   # half an hour later: more light, warm low in the sky; dark things stay dark
g=np.exp(-((y-.42)/.16)**2)*np.clip((.56-y)/.12,0,1);m=np.clip((lum-.16)/.22,0,1)
l=l*(1+g*m*np.array([.34,.10,-.08]))+m*np.clip((.5-y)/.3,0,1)*np.array([.02,.03,.05])
Image.fromarray((np.clip(l,0,1)*255).astype(np.uint8)).save(W+'/assets/wall_dawn.jpg',quality=93)
