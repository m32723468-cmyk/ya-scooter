from PIL import Image
import os,base64
from playwright.sync_api import sync_playwright
os.makedirs('ig/out',exist_ok=True);O='ig/out/'
m=Image.open('ig/master.png').convert('RGB');assert m.size==(3240,1350)
m.save(O+'YA_PANORAMA.png')
for i in range(3):
    m.crop((1080*i,0,1080*(i+1),1350)).save(O+f'YA_POST_0{i+1}.png')
    x=[67,1080,2093][i];m.crop((x,0,x+1080,1350)).save(O+f'YA_POST_0{i+1}_GRID.png')
j=Image.new('RGB',(3240,1350));[j.paste(Image.open(O+f'YA_POST_0{i+1}.png'),(1080*i,0)) for i in range(3)]
print('exact slices rejoin:',j.tobytes()==m.tobytes())
def tile(n):
    a=Image.open(O+n+'.png').crop((34,0,1046,1350));return a
g=Image.new('RGB',(3036,1350));[g.paste(tile(f'YA_POST_0{i+1}_GRID'),(1012*i,0)) for i in range(3)]
print('grid-ready thumbnails rejoin:',all(tile(f'YA_POST_0{i+1}_GRID').tobytes()==m.crop((101+1013*i,0,101+1013*i+1012,1350)).tobytes() for i in range(3)))
u=lambda n:'file:///home/claude/work/ig/out/'+n+'.png'
row=lambda s:'<div class="g">'+''.join(f'<i style="background-image:url({u(f"YA_POST_0{i}{s}")})"></i>' for i in(1,2,3))+'</div>'
fake='<div class="g e">'+'<i></i>'*6+'</div>'
html=f'''<style>
@font-face{{font-family:D;src:url(file:///home/claude/work/ig/disp.ttf)}}@font-face{{font-family:T;src:url(file:///home/claude/work/site/assets/archivo.woff2);font-weight:100 900;font-stretch:62% 125%}}
*{{box-sizing:border-box}}body{{margin:0;width:2400px;height:1700px;background:#C6F36A;color:#101214;font:400 26px/1.4 T;position:relative;overflow:hidden}}
body::before{{content:"";position:absolute;inset:0;background:#F5F5F0;clip-path:polygon(1090px 0,100% 0,100% 100%,667px 100%)}}
.ph{{position:absolute;left:150px;top:95px;width:740px;height:1510px;background:#fff;border-radius:84px;border:16px solid #101214;overflow:hidden;box-shadow:0 50px 90px #10121455;font-size:25px}}
.bar{{height:96px;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:28px;padding-top:22px}}
.top{{display:flex;gap:34px;align-items:center;padding:22px 34px 18px}}.av{{width:150px;height:150px;border-radius:50%;overflow:hidden;background:#101214;color:#C6F36A;font:52px D;display:grid;place-content:center;letter-spacing:-3px}}
.st b{{display:block;font-size:30px}}.bio{{padding:0 34px 24px;line-height:1.36}}.bio b{{display:block}}.bt{{display:flex;gap:12px;padding:0 34px 28px}}.bt span{{flex:1;background:#ecedea;border-radius:14px;padding:12px;text-align:center;font-weight:650}}
.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:3px}}.g i{{aspect-ratio:3/4;background:#eeefec center/cover}}.e{{margin-top:3px}}
.r{{position:absolute;left:1130px;width:1130px}}h2{{font:44px/1.1 D;letter-spacing:-1.5px;margin:0 0 8px}}p{{margin:0 0 22px;max-width:900px}}
</style><div class="ph"><div class="bar">ya.scooter</div><div class="top"><div class="av"><img src="file:///home/claude/work/nl/files/png/ya-profil-noir.png" width="150"></div><div class="st"><b>3</b>posts</div></div><div class="bio"><b>YA.SCOOTER</b>Hello, we are YA.<br>Your city. Your ride. Your freedom.</div><div class="bt"><span>Follow</span><span>Message</span></div>{row("_GRID")}{fake}</div>
<div class="r" style="top:170px"><h2>Grid-ready set</h2><p>Files ending in _GRID. The 3:4 thumbnails meet cleanly.</p>{row("_GRID")}</div>
<div class="r" style="top:930px"><h2>Exact thirds</h2><p>YA_POST_01 to 03. The profile trims 34 px from each side, so the picture skips a little at each seam.</p><div style="width:1130px;margin-left:0">{row("")}</div></div>'''
open('ig/p.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);pg=b.new_page(viewport={'width':2400,'height':1700});pg.goto('file:///home/claude/work/ig/p.html');pg.wait_for_timeout(1200);pg.screenshot(path=O+'YA_PROFILE_PREVIEW.png')
