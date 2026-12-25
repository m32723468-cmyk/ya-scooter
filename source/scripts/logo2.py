import math
from shapely.geometry import Polygon,Point,box
from shapely.ops import unary_union as U
from logo import word,svg,B,L,O,K
import cairosvg
def path(g):
    out=''
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        for r in (p.exterior,*p.interiors): out+='M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in list(r.coords)[:-1])+'Z'
    return out
def build(T=84,D=52,R=78,r=30,X1=130,X2=640,CY=610,top=40,gap=14,arm=(250,.62),style='gap',dy=0):
    h=T/2;sx=lambda y:X1+18+(CY-y)*K
    stem=Polygon([(sx(top)-h,top),(sx(top)+h,top),(sx(CY)+h,CY),(sx(CY)-h,CY)])
    jy,sl=arm   # arm meets the stem's left edge; sl = horizontal run per unit height
    w=T*1.06;x0=sx(jy+top)-h
    ex=lambda y:sx(y)-(jy+top-y)*(sl)
    a=Polygon([(ex(top)-w,top),(ex(top),top),(sx(top+jy)+0,top+jy+0),(sx(top+jy+w*.75)-0,top+jy+w*.75)]) 
    dt=CY-D/2-26;deck=Polygon([(sx(dt),dt),(X2-6,dt),(X2-6,dt+D),(sx(dt+D),dt+D)])
    body=U([stem,a,deck])
    f,b=Point(X1,CY),Point(X2,CY)
    w1=f.buffer(R,40)-f.buffer(r,40);w2=b.buffer(R,40)-b.buffer(r,40)
    if style=='gap': body=body-f.buffer(R+gap,40)-b.buffer(R+gap,40)
    else: body=body-f.buffer(R-1,40)-b.buffer(R-1,40);return U([body,w1,w2]),None
    return body,U([w1,w2])
if __name__=='__main__':
    V=[build(),build(style='join',arm=(220,.62)),build(T=96,D=60,R=86,r=0.01,arm=(230,.5)),build(T=72,D=44,R=70,r=34,arm=(210,.8),X2=600)]
    o=f'<path fill="{B}" d="M0 0h3400v1150H0z"/>'
    for i,(b,w) in enumerate(V):
        for s,x,y in((1,60,40),(.18,60,860),(.08,260,900),(.045,370,920)):
            o+=f'<g transform="translate({i*840+x} {y}) scale({s})"><path fill="{L if w else O}" fill-rule="evenodd" d="{path(b)}"/>'+(f'<path fill="{O}" fill-rule="evenodd" d="{path(w)}"/>' if w else '')+'</g>'
    cairosvg.svg2png(svg(3400,1150,o).encode(),write_to='m.png',output_width=1900)
