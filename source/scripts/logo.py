import math,cairosvg
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
F=TTFont('ig/disp.ttf');G=F.getGlyphSet();cm=F.getBestCmap()
def glyph(ch,x,base,s):
    p=SVGPathPen(G,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));G[cm[ord(ch)]].draw(TransformPen(p,(s,0,0,-s,x,base)));return p.getCommands()
def bounds(ch):
    b=BoundsPen(G);G[cm[ord(ch)]].draw(b);return b.bounds
K=math.tan(math.radians(14))
CY=560;R=70;r=27;X1=150;X2=708;T=78
sx=lambda y:X1+(CY-y)*K          # stem centre line, 14 degrees
top=100;base=428
def P(*p):return 'M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in p)+'Z'
h=T/2
ring=lambda x:f'M{x-R} {CY}a{R} {R} 0 1 0 {2*R} 0a{R} {R} 0 1 0 {-2*R} 0Z'
dt,db=458,512
# scooter = stem + deck, wheels punched with an axle hole
stem=P((sx(top)-h,top),(sx(top)+h,top),(sx(CY)+h,CY),(sx(CY)-h,CY))
deck=P((sx(dt),dt),(X2-26,dt),(X2+8,CY-20),(X2-40,db+8),(X2-52,db),(sx(db),db))
hole=lambda x:f'<circle cx="{x}" cy="{CY}" r="{r}"/>'
# short arm of the y
j=352;g=17
def edge(y):return sx(y)-h-g
arm=P((20,top),(20+T+8,top),(edge(270),270),(edge(388),388))
b=bounds('a');s=(base-top)/(b[3]+0);a=glyph('a',338-b[0]*s,base,s);aw=338+(b[2]-b[0])*s
print('a right',aw)
def mark(sc,ink,uid='m'):
    return f'<mask id="{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="900" height="700"><rect width="900" height="700" fill="#fff"/>{hole(X1)}{hole(X2)}</mask><g mask="url(#{uid})" fill="{sc}"><path d="{stem}"/><path d="{deck}"/><path d="{ring(X1)}"/><path d="{ring(X2)}"/></g><path fill="{ink}" d="{arm}"/><path fill="{ink}" d="{a}"/>'
def word(x,base,size,ink,dot):
    s=size/F['head'].unitsPerEm;o='';tr=-.035*size
    for ch in 'ya.scooter':
        if ch=='.':
            q=size*.2;x+=size*.045;o+=f'<path fill="{dot}" d="{P((x+q*K,base-q),(x+q+q*K,base-q),(x+q,base),(x,base))}"/>';x+=q+size*.075;continue
        o+=f'<path fill="{ink}" d="{glyph(ch,x,base,s)}"/>';x+=F["hmtx"][cm[ord(ch)]][0]*s+tr
    return o,x
def svg(w,h,body,bg=None):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'+(f'<path fill="{bg}" d="M0 0h{w}v{h}H0z"/>' if bg else '')+body+'</svg>'
B,L,O='#101214','#C6F36A','#F5F5F0'
if __name__=='__main__':
    o=''
    for i,(bg,sc,ink) in enumerate(((B,L,O),(L,B,B),(O,B,B))):
        o+=f'<path fill="{bg}" d="M{900*i} 0h900v740h-900z"/><g transform="translate({900*i+50} 20)">{mark(sc,ink,"k%d"%i)}</g>'
    o+=f'<path fill="{B}" d="M0 740h2700v400H0z"/>'
    for k,x in ((.4,60),(.16,500),(.08,720),(.045,860)):o+=f'<g transform="translate({x} 800) scale({k})">{mark(L,O,"s%d"%x)}</g>'
    w,_=word(1300,1000,190,O,L);o+=w
    cairosvg.svg2png(svg(2700,1140,o).encode(),write_to='m.png',output_width=1800)
