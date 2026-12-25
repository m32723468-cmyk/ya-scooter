import cv2,numpy as np,json,sys
G={'ig':((.97,1,.985),.97,0),'wall':((.93,.97,1.0),1.0,0),'tunnel':((.88,1.0,.93),.86,0),'plinth':((.98,1,1),1,0),'columns':((.92,.96,1),.95,0),'studio':((.97,1,1),1,0),'slit':((.94,.98,1),.86,0)}
for n in sys.argv[1:]:
    bg=cv2.imread(f'r/{n}_bg.png').astype(np.float32);H,W=bg.shape[:2]
    for s,ox,oy,k,fl in json.load(open(f'r/{n}.json')):
        c=cv2.imread(f'c_{s}.png',-1).astype(np.float32)
        if fl:c=c[:,::-1]
        a=c[...,3:]/255;p=np.dstack([c[...,:3]*a,a*255])
        M=np.float32([[k,0,ox],[0,k,oy]])
        # area-average before warp to avoid aliasing
        if k<.6: p=cv2.GaussianBlur(p,(0,0),.42/k)
        w=cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_LINEAR);al=w[...,3:]/255
        t,g,_=G[n];x=w[...,:3]*np.array(t)*g
        bg=x+bg*(1-al)
    cv2.imwrite(f'r/{n}.png',np.clip(bg,0,255).astype(np.uint8))
