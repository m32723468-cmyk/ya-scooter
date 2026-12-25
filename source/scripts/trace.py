import cv2,numpy as np,potrace,json
im=cv2.imread('/mnt/user-data/uploads/7041a361-image.png');print(im.shape)
Z=4;big=cv2.resize(im,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC).astype(np.int16)
b,g,r=big[...,0],big[...,1],big[...,2]
lime=((g>125)&(g-b>62)).astype(np.uint8)
white=((np.minimum(np.minimum(b,g),r)>128)&(g-b<62)).astype(np.uint8)
def keep(m,boxes,amin=250):
    o=np.zeros_like(m)
    for x0,y0,x1,y1 in boxes:
        s=m[y0*Z:y1*Z,x0*Z:x1*Z];n,l,st,_=cv2.connectedComponentsWithStats(s,connectivity=8)
        for i in range(1,n):
            if st[i,4]>amin*Z: o[y0*Z:y1*Z,x0*Z:x1*Z][l==i]=1
    return o
P={'mw':keep(white,[(400,312,1100,545)],800),'ml':keep(lime,[(300,240,1260,545)],60),
   'ww':keep(white,[(500,575,1330,668)],150),'wl':keep(lime,[(245,575,520,668)],60),
   'tw':keep(((np.minimum(np.minimum(b,g),r)>95)).astype(np.uint8),[(435,695,1125,732)],8)}
out={}
for k,m in P.items():
    pl=potrace.Bitmap(m==0).trace(turdsize=20,alphamax=.85 if k!='tw' else 1,opttolerance=.6);s=''
    f=lambda p:f'{p.x/Z:.2f} {p.y/Z:.2f}'
    for c in pl:
        s+='M'+f(c.start_point)
        for q in c.segments: s+=('L'+f(q.c)+'L'+f(q.end_point)) if q.is_corner else 'C'+f(q.c1)+' '+f(q.c2)+' '+f(q.end_point)
        s+='Z'
    out[k]=s;ys,xs=np.where(m);print(k,len(pl),len(s),xs.min()/Z,ys.min()/Z,xs.max()/Z,ys.max()/Z)
json.dump(out,open('nl/p.json','w'))
import cairosvg
d=lambda k,c:f'<path fill="{c}" fill-rule="evenodd" d="{out[k]}"/>'
g=lambda w,l:d('mw',w)+d('ml',l)+d('ww',w)+d('wl',l)+d('tw',w)
s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="230 230 2220 530"><path fill="#101214" d="M230 230h1110v530h-1110z"/><path fill="#C6F36A" d="M1340 230h1110v530h-1110z"/>'+g('#F5F5F0','#C6F36A')+f'<g transform="translate(1110 0)">{g("#101214","#101214")}</g></svg>'
cairosvg.svg2png(s.encode(),write_to='m.png',output_width=2200)
