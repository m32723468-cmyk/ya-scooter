import os,re,cairosvg,zipfile,shutil
from logo2 import build,path
from logo import word,B,L,O
shutil.rmtree('logo',ignore_errors=True);os.makedirs('logo/svg');os.makedirs('logo/png')
b,w=build(T=98,D=62,R=86,r=30,arm=(262,.53),X1=130,X2=650,gap=15)
x0,y0,x1,y1=b.union(w).bounds;MW,MH=x1-x0,y1-y0
def sym(c1,c2,x=0,y=0,h=MH):
    s=h/MH
    return f'<g transform="translate({x-x0*s:.3f} {y-y0*s:.3f}) scale({s:.5f})"><path fill="{c1}" fill-rule="evenodd" d="{path(b)}"/><path fill="{c2}" fill-rule="evenodd" d="{path(w)}"/></g>',MW*s
def S(w_,h_,body,bg=None):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w_:.1f} {h_:.1f}">'+(f'<path fill="{bg}" d="M0 0h{w_:.1f}v{h_:.1f}H0z"/>' if bg else '')+body+'</svg>'
def symbol(c1,c2):g,ww=sym(c1,c2);return S(ww,MH,g)
def lock(c1,c2,ink,dot):   # wheels stand on the wordmark's baseline
    g,ww=sym(c1,c2,0,0,300);t,e=word(ww+62,300,238,ink,dot);return S(e+4,352,g+t)
def stack(c1,c2,ink,dot):
    t,e=word(0,0,170,ink,dot);g,ww=sym(c1,c2,(e-MW*430/MH)/2+18,0,430);return S(e+4,640,g+f'<g transform="translate(0 592)">{t}</g>')
def avatar(bg,c1,c2):
    g,ww=sym(c1,c2,(1080-MW*560/MH)/2+6,258,560);return S(1080,1080,g,bg)
F={'symbol-color-on-dark':symbol(L,O),'symbol-black':symbol(B,B),'symbol-white':symbol(O,O),'symbol-lime':symbol(L,L),
'logo-on-dark':lock(L,O,O,L),'logo-on-light':lock(B,B,B,B),'logo-white':lock(O,O,O,O),
'logo-stacked-on-dark':stack(L,O,O,L),'logo-stacked-on-light':stack(B,B,B,B),
'profile-lime':avatar(L,B,B),'profile-black':avatar(B,L,O)}
if __name__=='__main__':
    for n,s in F.items():
        open(f'logo/svg/ya-{n}.svg','w').write(s);cairosvg.svg2png(s.encode(),write_to=f'logo/png/ya-{n}.png',output_width=1080 if 'profile' in n else 2400)
    inner=lambda n,x,y,wd:'<svg x="%s" y="%s" width="%s" height="%s" %s'%(x,y,wd,wd*float(re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',F[n])[2])/float(re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',F[n])[1]),F[n][5:])
    o=f'<path fill="{B}" d="M0 0h2400v1000H0z"/><path fill="{L}" d="M0 1000h800v800H0z"/><path fill="{O}" d="M800 1000h800v800H800z"/><path fill="#292D2F" d="M1600 1000h800v800h-800z"/>'
    o+=inner('logo-on-dark',330,330,1740)+inner('symbol-black',190,1200,440)+inner('logo-stacked-on-light',930,1170,540)
    for wd,x in((250,1690),(120,1990),(60,2160),(30,2260)):o+=inner('symbol-color-on-dark',x,1400-wd*.45,wd)
    cairosvg.svg2png(S(2400,1800,o).encode(),write_to='logo/YA_LOGO_OVERVIEW.png',output_width=2400)
