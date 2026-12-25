import cv2,numpy as np
S={'kick':'24b00856','noir':'08ff57b9','blanc':'fae0bd59'}
I={n:cv2.imread(f'/mnt/user-data/uploads/{f}-image.jpg') for n,f in S.items()}
med=np.median(np.stack(list(I.values())),axis=0).astype(np.int16)
A=med[8:18].mean((0,2));B=med[64:76].mean((0,2))
ref=np.stack([A[:112],B[:112]],1);cur=np.stack([A,B],1)
xr=np.abs(cur[:,None]-ref[None]).sum(2).argmin(1)
bg=med[:,xr]
f=2576/700
W={'kick':[(434,476,542,612),(163,480,222,580)],'noir':[(462,466,522,552)],'blanc':[(485,482,602,596)]}
for n,im in I.items():
    d=np.abs(im-bg).max(2).astype(np.uint8)
    d=cv2.GaussianBlur(d,(3,3),0)
    r=cv2.imread(f'r_{n}.png',0)
    near=cv2.dilate((r>30).astype(np.uint8),np.ones((61,61)))
    z=np.zeros_like(near)
    if n=='blanc': z[int(1105*1.3333):int(1540*1.3333)]=1
    if n=='noir':
        for a,b in((706,792),(948,1074)): z[int(294*1.3333):int(362*1.3333),int(a*1.3333):int(b*1.3333)]=1
    if n=='kick':
        cv2.fillPoly(z,[(np.array([[1165,975],[1215,975],[1250,1150],[1215,1330],[1150,1460],[1070,1460],[1070,1320]])*1.3333).astype(int)],1)
        z[int(1420*1.3333):int(1530*1.3333),int(560*1.3333):int(960*1.3333)]=1
        cv2.fillPoly(z,[(np.array([[1040,255],[1240,290],[1240,345],[1160,340],[1285,930],[1165,950],[1120,580],[1100,330],[1040,310]])*1.3333).astype(int)],1)
    m=(((d>28)|((d>5)&(z>0)))&(near>0)).astype(np.uint8)
    # drop hairlines from checker edges
    k,l,s,_=cv2.connectedComponentsWithStats(m,connectivity=8)
    m=(np.isin(l,[i for i in range(1,k) if s[i,4]>2500])).astype(np.uint8)
    solid=(cv2.erode(r,np.ones((5,5)))>190).astype(np.uint8)
    wh=np.zeros_like(m)
    for a,b,c,e in W[n]: wh[int(b*f):int(e*f),int(a*f):int(c*f)]=1
    u=m|(solid&(1-wh))
    c=cv2.morphologyEx(u,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(21,21)))
    if 1: u=np.where((z>0)&(wh==0)&(d>3),u|c,u).astype(np.uint8)
    if n=='kick':
        for P in ([[1172,990],[1200,985],[1213,1130],[1236,1135],[1232,1170],[1160,1440],[1118,1440],[1095,1315]],[[1110,335],[1160,335],[1200,570],[1160,570]],[[1165,640],[1220,640],[1262,890],[1205,890]],[[1045,268],[1235,302],[1230,332],[1045,300]]):
            cv2.fillPoly(u,[(np.array(P)*1.3333).astype(int)],1)
    if 1:
        sm=(cv2.GaussianBlur(u.astype(np.float32),(0,0),6)>.5).astype(np.uint8);zz=cv2.dilate(z,np.ones((25,25) if n!='noir' else (9,9)));u=np.where((zz>0)&(wh==0),sm,u).astype(np.uint8)
    if n=='noir': u[int(280*1.3333):int(312*1.3333),int(940*1.3333):int(1080*1.3333)][im[int(280*1.3333):int(312*1.3333),int(940*1.3333):int(1080*1.3333)].min(2)>240]=0
    # fill enclosed holes outside wheels, unless large open gap
    k,l,s,_=cv2.connectedComponentsWithStats(1-u,connectivity=4)
    for i in range(1,k):
        x,y,w,h,a=s[i]
        if x==0: continue
        cx,cy=x+w//2,y+h//2
        lim=350 if wh[cy,cx] else (350 if n=='noir' else 1500)
        if a<lim: u[l==i]=1
        else: print(n,'hole',[int(v/f) for v in (x,y,w,h)],a,bool(wh[cy,cx]))
    u=cv2.morphologyEx(u,cv2.MORPH_OPEN,np.ones((3,3)))
    k,l,s,_=cv2.connectedComponentsWithStats(u,connectivity=8);u=(l==1+s[1:,4].argmax()).astype(np.uint8)
    core=cv2.erode(u,np.ones((5,5)))
    # defringe
    w=core.astype(np.float32);col=im.astype(np.float32)*w[...,None]
    num=cv2.GaussianBlur(col,(0,0),2.2);den=cv2.GaussianBlur(w,(0,0),2.2)
    ext=num/np.maximum(den,1e-3)[...,None]
    out=np.where((core==1)|(den<.02),0,1)[...,None]*ext+np.where((core==1)|(den<.02),1,0)[...,None]*im
    al=cv2.GaussianBlur(cv2.erode(u,np.ones((3,3))).astype(np.float32),(0,0),1.1)
    rgba=np.dstack([np.clip(out,0,255),al*255]).astype(np.uint8)
    ys,xs=np.where(al>.05);p=6;y0,y1,x0,x1=ys.min()-p,ys.max()+p,xs.min()-p,xs.max()+p
    print(n,x0,y0,x1,y1);cv2.imwrite(f'c_{n}.png',rgba[y0:y1,x0:x1])
def over(c,p):
    a=c[...,3:]/255.;return (c[...,:3]*a+np.array(p)*(1-a)).astype(np.uint8)
R=[]
for n,p in (('blanc',(106,243,198)),('noir',(106,243,198)),('kick',(47,45,41))):
    c=cv2.imread(f'c_{n}.png',-1);R.append(cv2.resize(over(c,p),None,fx=1400/c.shape[0],fy=1400/c.shape[0],interpolation=cv2.INTER_AREA))
cv2.imwrite('m.jpg',np.hstack(R))
