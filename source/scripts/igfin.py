import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
im=cv2.imread('r/ig_bg.png').astype(np.float32);H,W=im.shape[:2];q=W/3240
import json
n,ox,oy,k,_=json.load(open('r/ig.json'))[0]
# contact shadows under both tyres and the kickstand
sh=np.zeros((H,W),np.float32)
CR=json.load(open('crops.json'))['blanc'];kk=2576/1932
for x,y,rx,o in((415,1628,95,.9),(1500,1637,95,.9)):
    e=np.zeros_like(sh);cv2.ellipse(e,(int(ox+(x*kk-CR[0])*k),int(oy+(y*kk-CR[1])*k+2*q)),(int(rx*q),int(9*q)),0,0,360,o,-1);sh=np.maximum(sh,cv2.GaussianBlur(e,(0,0),7*q))
im*=(1-sh[...,None])
c=cv2.imread('c_blanc.png',-1).astype(np.float32);a=c[...,3:]/255;p=np.dstack([c[...,:3]*a,a*255])
if k<.7:p=cv2.GaussianBlur(p,(0,0),.38/k)
w=cv2.warpAffine(p,np.float32([[k,0,ox],[0,k,oy]]),(W,H),flags=cv2.INTER_LINEAR);al=w[...,3:]/255
yy=np.linspace(0,1,H)[:,None,None];lit=(1.0-.16*np.clip((yy-.72)/.28,0,1))
im=w[...,:3]*np.array((.965,1.,.985))*lit+im*(1-al)
# gentle falloff at the outer top corners, then fine grain so flat tones do not band
X=np.abs(np.linspace(-1,1,W))[None,:,None];im*=1-.22*np.clip(X-.55,0,1)**1.2*(1-yy*.5)
rng=np.random.default_rng(3);g=rng.normal(0,1.5,(H,W,1)).astype(np.float32)
im=np.clip(im+g,0,255).astype(np.uint8)
P=Image.fromarray(im[...,::-1]).resize((3240,1350),Image.LANCZOS) if q!=1 else Image.fromarray(im[...,::-1])
d=ImageDraw.Draw(P);OFF=(245,245,240);f=ImageFont.truetype('ig/text.ttf',47);b=ImageFont.truetype('ig/disp.ttf',44)
def t(x,y,s,f=f,fill=OFF,tr=.5):
    for ch in s: d.text((x,y),ch,font=f,fill=fill,anchor='ls');x+=f.getlength(ch)+tr
    return x
t(158,418,'A NEW WAY TO MOVE.');t(2299,806,'YOUR CITY.');t(2299,864,'YOUR FREEDOM.')
def mark(x,y,b,fill):
    x=t(x,y,'ya',b,fill,-1.5);s=b.size*.2;d.polygon([(x+s*.55,y-s),(x+s*1.55,y-s),(x+s*1.3,y),(x+s*.3,y)],fill=(198,243,106));t(x+s*1.95,y,'scooter',b,fill,-1.5)
import io,cairosvg
from nlogo import svg,O as OF,L as LI
lg=Image.open(io.BytesIO(cairosvg.svg2png(svg(OF,LI,'mw').encode(),output_width=300))).convert('RGBA');P.paste(lg,(158,1268-lg.height),lg)
P.save('ig/master.png')
