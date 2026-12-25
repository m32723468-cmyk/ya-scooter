import cv2,numpy as np,json,sys,os
CR=json.load(open('crops.json'));k=2576/1932
CT={'blanc':((415,1626),(1500,1636)),'noir':((676,1642),(1340,1514)),'kick':((1345,1683),(533,1591))}
A='site/assets/'
def save(n,im,q=84):cv2.imwrite(A+n+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q])
def shr(im,h):return cv2.resize(im,(round(im.shape[1]*h/im.shape[0]),h),interpolation=cv2.INTER_AREA)
meta={}
for n in CT:
    c=cv2.imread(f'c_{n}.png',-1);H,W=c.shape[:2];pb,ps=130,70
    f=np.zeros((H+pb,W+2*ps,4),np.float32);f[:H,ps:-ps]=c
    pts=[((x*k-CR[n][0]+ps),(y*k-CR[n][1])) for x,y in CT[n]]
    sh=np.zeros(f.shape[:2],np.float32)
    cv2.line(sh,tuple(int(v) for v in pts[0]),tuple(int(v) for v in pts[1]),.34,34);sh=cv2.GaussianBlur(sh,(0,0),26)
    for x,y in pts:
        e=np.zeros_like(sh);cv2.ellipse(e,(int(x),int(y+2)),(105,13),0,0,360,.85,-1);sh=np.maximum(sh,cv2.GaussianBlur(e,(0,0),11))
    a=f[...,3]/255;ao=a+sh*(1-a);rgb=f[...,:3]*(a/np.maximum(ao,1e-4))[...,None]
    o=np.dstack([rgb,ao*255]).clip(0,255).astype(np.uint8)
    for h in(1500,800):save(f'{n}-{h}',shr(o,h),86)
    meta[n]=[o.shape[1],o.shape[0]]
print(meta)
def macro(name,n,box,col,sz):
    c=cv2.imread(f'c_{n}.png',-1);x0,y0,x1,y1=box;H,W=c.shape[:2]
    p=np.zeros((y1-y0,x1-x0,4),np.uint8);sx0,sy0=max(x0,0),max(y0,0);sx1,sy1=min(x1,W),min(y1,H)
    p[sy0-y0:sy1-y0,sx0-x0:sx1-x0]=c[sy0:sy1,sx0:sx1]
    a=p[...,3:]/255.;im=(p[...,:3]*a+np.array(col[::-1])*(1-a)).astype(np.uint8);save(name,shr(im,sz) if im.shape[0]>sz else im);return im
macro('macro-wheel','noir',(-60,1000,760,2000),(198,243,106),1000)
macro('macro-bars','noir',(-40,-120,900,580),(245,245,240),900)
macro('macro-fork','kick',(620,800,1440,2000),(41,45,47),1100)
macro('macro-disc','blanc',(1320,1180,1990,1980),(198,243,106),1000)
for n in('tunnel','wall','columns','slit','plinth','studio'):
    if not os.path.exists(f'r/{n}.png'):continue
    im=cv2.imread(f'r/{n}.png')
    if n in('plinth','studio'):
        h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);h[...,1]=np.where(h[...,0]//1<60,(h[...,1]*.86).astype(np.uint8),h[...,1]) if False else h[...,1]
        l=(h[...,0]>28)&(h[...,0]<60);h[...,1]=np.where(l,h[...,1]*.84,h[...,1]).astype(np.uint8);im=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
    save(n,im,82);save(n+'-s',cv2.resize(im,(900,round(im.shape[0]*900/im.shape[1])),interpolation=cv2.INTER_AREA),80);print(n,im.shape)
