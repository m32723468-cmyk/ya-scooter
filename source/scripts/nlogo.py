import json,re,os,shutil,cairosvg
p=json.load(open('nl/p.json'))
B,L,O='#101214','#C6F36A','#F5F5F0'
poly=lambda *a:'M'+'L'.join(f'{x} {y}' for x,y in a)+'Z'
MW=poly((414,322),(537,322),(634,399),(755,323),(852,323),(553,534),(456,534),(566.5,447))+'M599 534L891 324H1007L1084 426L999 483H812L876 436H989.500L934.500 371.500Q929 366.500 920 372.500L700 534Z'
SW='M868 319C948 277 1052 250.500 1137 250.500C1203 250.500 1247.500 271 1247.500 308C1247.500 364 1158 427 1072 466C1032 485 984 507 943 526C1010 489 1092 443 1137 400C1178 361 1206 330 1206 303C1206 274 1168 258 1112 258C1030 258 946 285 868 319Z'
ML=poly((362,423),(503,415),(522,429))+poly((314,451),(537,441),(545,447.5),(529,460))+poly((362,477.5),(512,472),(497,485))+poly((1021,500),(1110,457),(1167,532),(1043,532))
def g(w,l,parts='mwt'):
    o=''
    q=lambda d,c:f'<path fill="{c}" fill-rule="evenodd" d="{d}"/>'
    if 'm' in parts:o+=q(MW,w)+q(ML+SW,l)
    if 'w' in parts:o+=q(p['ww'],w)+q(p['wl'],l)
    if 't' in parts:o+=q(p['tw'],w)+f'<path fill="{w}" d="M297 712.700L395 711.800V714.200ZM1155 711.800L1250 713L1155 714.200Z"/>'
    return o
VB={'mwt':(254,249,1060,478),'mw':(254,249,1060,410),'m':(313,249,936,286),'w':(254,585,1060,73)}
def svg(w,l,parts='mwt',bg=None,pad=0,extra=''):
    x,y,a,b=VB[parts];x-=pad;y-=pad;a+=2*pad;b+=2*pad
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {a} {b}" {extra}>'+(f'<path fill="{bg}" d="M{x} {y}h{a}v{b}h-{a}z"/>' if bg else '')+g(w,l,parts)+'</svg>'
def avatar(bg,w,l):
    s=.96;return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080"><path fill="{bg}" d="M0 0h1080v1080H0z"/><g transform="translate({540-781*s} {550-392*s}) scale({s})">{g(w,l,"m")}</g></svg>'
if __name__=='__main__':
    shutil.rmtree('nl/files',ignore_errors=True);os.makedirs('nl/files/svg');os.makedirs('nl/files/png')
    F={}
    for n,(w,l) in {'on-dark':(O,L),'black':(B,B),'white':(O,O)}.items():
        for k,t in (('mwt','logo-complet'),('mw','logo-sans-slogan'),('m','symbole'),('w','nom')):F[f'{t}-{n}']=svg(w,l,k)
    F['profil-noir']=avatar(B,O,L);F['profil-lime']=avatar(L,B,B)
    for n,s in F.items():
        open(f'nl/files/svg/ya-{n}.svg','w').write(s);cairosvg.svg2png(s.encode(),write_to=f'nl/files/png/ya-{n}.png',output_width=1080 if 'profil' in n else 2400)
    import cv2,numpy as np
    cairosvg.svg2png((f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="230 230 1110 520" ><path fill="{B}" d="M230 230h1110v520H230z"/>'+g(O,L)+'</svg>').encode(),write_to='a.png',output_width=1110)
    a=cv2.imread('a.png');b=cv2.imread('/mnt/user-data/uploads/7041a361-image.png')[230:750,230:1340]
    cv2.imwrite('m.png',np.vstack([np.hstack([a,b]),np.hstack([cv2.absdiff(a,b),cv2.resize(cv2.imread('nl/files/png/ya-profil-noir.png'),(520,520)),np.zeros((520,70,3),np.uint8),cv2.resize(cv2.imread('nl/files/png/ya-profil-lime.png'),(520,520))])]))
