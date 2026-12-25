from nlogo import svg,g,VB,B,L,O,MW,ML,SW
W='file:///home/claude/work/'
def lg(w,l,k,width,st=''):return svg(w,l,k,extra=f'width="{width}" style="display:block;{st}"')
import os
from PIL import Image
os.makedirs('dj',exist_ok=True)
def asset(f):
    o='dj/'+f.replace('/','_')
    im=Image.open(f)
    if f.startswith('c_'):
        im.thumbnail((1500,1350));im.save(o);return o
    if im.mode=='RGBA' and im.getextrema()[3][0]<255:return f
    o=o[:-3]+'jpg';im=im.convert('RGB');im.thumbnail((1900,1900));im.save(o,quality=90,subsampling=0);return o
img=lambda f,st='',c='':f'<img class="{c}" src="{W}{asset(f)}" style="{st}">'
S=[]
def sl(cls,h):S.append(f'<section class="{cls}">{h}</section>')
br=lambda f,w:f'<div class="br" style="width:{w}px"><div><i></i><i></i><i></i></div>{img(f)}</div>'
ph=lambda f,w=330:f'<div class="phn" style="width:{w}px">{img(f)}</div>'
# 1
sl('k',f'''<div class="panel"></div>{img('c_blanc.png','position:absolute;right:120px;bottom:70px;height:900px')}
<div style="position:absolute;left:110px;top:270px">{lg(O,L,'mwt',800)}</div>
<div style="position:absolute;left:110px;bottom:96px;font-size:30px;line-height:1.4"><b>Identité de marque et site web</b><br>Présentation, décembre 2026</div>''')
# 2
sl('o',f'''<h2 style="max-width:1500px">Votre marque est prête à prendre la route</h2>
<div class="three" style="position:absolute;left:110px;right:110px;bottom:90px;height:610px">
<div class="c k"><div class="v">{lg(O,L,'m',350)}</div><h3>Un logo</h3><p>Un signe à vous, vif et facile à reconnaître, du scooter à la photo de profil.</p></div>
<div class="c g"><div class="v">{img('dk/hero.png','width:350px')}</div><h3>Un site web complet</h3><p>Une vitrine digne d’une marque internationale, pensée aussi pour le téléphone.</p></div>
<div class="c l"><div class="v">{img('ig/master.png','width:400px')}</div><h3>Et un cadeau de notre part</h3><p>Le lancement de votre page Instagram, offert. À découvrir à la fin.</p></div></div>''')
# 3
sl('k',f'''{img('r/columns.png','position:absolute;right:0;top:0;height:1080px;width:800px;object-fit:cover;object-position:50% 75%')}
<h2 style="max-width:900px">On choisit une marque avant de choisir un scooter</h2>
<div class="pts" style="position:absolute;left:110px;bottom:100px;width:860px">
<div><h3>Être reconnu</h3><p>Un seul style partout. On voit vos couleurs, on pense à vous.</p></div>
<div><h3>Inspirer confiance</h3><p>Une image soignée rassure avant même le premier message.</p></div>
<div><h3>Donner envie</h3><p>On ne montre pas seulement un produit. On montre la liberté qui va avec.</p></div></div>''')
# 4
sl('k',f'<div style="position:absolute;inset:0;display:grid;place-content:center">{lg(O,L,"mwt",1240)}</div>')
# 5
sl('k',f'''<h2>Un logo qui avance déjà</h2>
<div style="position:absolute;left:400px;top:290px">{lg(O,L,'m',1120)}</div>
<svg style="position:absolute;inset:0" width="1920" height="1080" fill="none" stroke="#F5F5F0" stroke-width="2.5"><path d="M455 590V765M960 645V765M1465 440V765"/><g fill="#F5F5F0" stroke="none"><circle cx="455" cy="590" r="7"/><circle cx="960" cy="645" r="7"/><circle cx="1465" cy="440" r="7"/></g></svg>
<div class="an" style="left:250px"><h3>La vitesse</h3><p>Trois traits derrière le Y. Le logo bouge, même à l’arrêt.</p></div>
<div class="an" style="left:755px"><h3>Vos initiales</h3><p>Y et A penchés vers l’avant, massifs et lisibles de loin.</p></div>
<div class="an" style="left:1260px"><h3>La trajectoire</h3><p>Une courbe comme un virage bien pris. Elle termine le A.</p></div>''')
# 6
sl('gridl',f'''<div class="k">{lg(O,L,'mw',620)}</div><div class="l">{lg(B,B,'mw',620)}</div><div class="o">{lg(B,B,'m',470)}</div>
<div class="g" style="gap:56px">{img('nl/files/png/ya-profil-noir.png','width:270px;border-radius:50%')}{img('nl/files/png/ya-profil-lime.png','width:270px;border-radius:50%')}</div>
<p class="cap o">Sur fond noir, lime, clair ou en photo de profil : votre logo reste net partout.</p>''')
# 7
sl('col',f'''<div class="l" style="width:38%"><h2>Electric Lime</h2><p>#C6F36A<br>L’énergie. On vous repère dans un fil d’actualité comme dans la rue.</p></div>
<div class="k" style="width:24%"><h3>Matte Black</h3><p>#101214<br>Le sérieux et le haut de gamme.</p></div><div class="g" style="width:12%"><h3>Dark Grey</h3><p>#292D2F</p></div>
<div class="o" style="width:26%"><h3>Off-White</h3><p>#F5F5F0<br>L’espace pour respirer.</p></div>
<div class="ty"><span>Archivo</span><p>Une seule famille de lettres pour le site et les publications. Large et puissante pour les titres, simple pour les textes.</p></div>''')
# 8
sl('gridl two',f'''<div style="position:relative;background:url({W}{asset('r/plinth.png')}) 50% 0/100% auto"><span style="position:absolute;left:150px;top:76px">{lg(B,B,'mw',660)}</span></div>
<div style="position:relative;background:url({W}{asset('r/slit_tall.png')}) 50% 0/100% auto"><span style="position:absolute;left:150px;top:100px">{lg(O,L,'mw',660)}</span></div>
<p class="cap o">En vitrine, sur un mur ou en affiche : il tient sa place à côté de vos scooters.</p>''')
# 9
sl('g',f'''<h2 style="width:600px;font-size:76px">Votre showroom, ouvert jour et nuit</h2><p style="width:500px;margin-top:34px">Dès la première seconde, un scooter roule jusqu’au centre de l’écran. Le visiteur choisit un modèle, et tout l’écran change de couleur.</p>
<p class="small" style="position:absolute;left:110px;bottom:92px;width:480px">Noms des modèles, textes et chiffres provisoires, à remplacer par les vôtres.</p>
<div style="position:absolute;left:760px;top:130px">{br('dk/hero.png',1240)}</div><div style="position:absolute;left:690px;bottom:80px">{br('dk/hero3.png',560)}</div>''')
# 10
sl('o',f'''<h2 style="max-width:1500px">Un site qui fait vivre vos scooters</h2>
<div class="three" style="position:absolute;left:110px;right:110px;top:380px;gap:32px">
<div>{img('dk/about.png')}<h3>Des images qui marquent</h3><p>De grandes scènes, comme dans une campagne automobile.</p></div>
<div>{img('dk/why4.png')}<h3>Le détail qui convainc</h3><p>La photo zoome sur l’écran, le plateau ou le frein pendant qu’on lit.</p></div>
<div>{img('dk/gallery.png')}<h3>Une galerie à explorer</h3><p>On fait défiler, on agrandit, puis on ouvre la fiche du scooter.</p></div></div>''')
# 11
sl('l',f'''<h2 style="width:640px">Aussi fort dans la poche</h2><p style="width:520px;margin-top:34px">Vos clients vous découvriront souvent depuis leur téléphone, juste après Instagram. Le site a été dessiné pour ce moment : grandes images, menu simple, et WhatsApp en un geste.</p>
<div style="position:absolute;right:90px;top:120px;display:flex;gap:36px;align-items:flex-start">{ph('dk/m_hero.png')}<div style="margin-top:110px">{ph('dk/m_about.png')}</div><div style="margin-top:220px">{ph('dk/m_why.png')}</div></div>''')
# 12
sl('k',f'''<h2 style="max-width:1400px">Du premier regard au message WhatsApp</h2>
<div class="road">{''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in (('Il découvre','Une image forte et votre slogan.'),('Il choisit','Trois scooters, comparés d’un coup d’œil.'),('Il se projette','La ville, le design, la liberté.'),('Il vous écrit','Un bouton, et la conversation commence.')))}</div>
<div class="im">{img('dk/hero2.png')}{img('dk/hero3.png')}{img('dk/story.png')}</div>{img('c_blanc.png','position:absolute;right:120px;bottom:70px;height:400px')}<div class="ln"></div>''')
# 13
sl('k',f'''{img('ig/master.png','position:absolute;left:0;bottom:0;width:1920px')}
<div style="position:absolute;left:110px;right:110px;top:76px;display:flex;justify-content:space-between;align-items:center"><h2 style="font-size:88px">Et voici votre cadeau</h2><p style="width:560px">Une grande image de lancement pour votre page Instagram. Offerte par notre équipe.</p></div>''')
# 14
tiles=''.join(f'<i style="background-image:url({W}ig/out/YA_POST_0{i}_GRID.png)"></i>' for i in(1,2,3))
sl('o',f'''<div class="half l"></div><div class="ig"><div class="hd">ya.scooter</div><div class="pr">{img('nl/files/png/ya-profil-noir.png','width:118px;border-radius:50%')}<div><b>YA.SCOOTER</b><br>Your city. Your ride. Your freedom.</div></div><div class="gr">{tiles}{'<i></i>'*6}</div></div>
<div style="position:absolute;left:960px;top:90px;width:860px"><h2 style="font-size:88px">Trois publications, une seule image</h2><p style="margin:30px 0 40px;width:700px">Le visiteur arrive sur votre profil et voit une affiche, pas une suite de photos. C’est la première impression que beaucoup de pages n’ont pas.</p>
<div class="trio">{''.join(img(f'ig/out/YA_POST_0{i}.png') for i in(1,2,3))}</div><p style="margin-top:30px;width:760px">Chaque publication reste belle seule. Les fichiers sont prêts à poster.</p></div>''')
# 15
li=lambda *a:'<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
sl('o',f'''<h2>Tout ce que vous recevez</h2><div class="three" style="position:absolute;left:110px;right:110px;bottom:100px;height:620px">
<div class="c k"><h3>Le logo</h3>{li('Version complète, avec et sans slogan','Symbole seul et nom seul','Couleur, noir et blanc','Photos de profil','Fichiers vectoriels pour l’impression')}</div>
<div class="c g"><h3>Le site web</h3>{li('Accueil animé avec vos trois scooters','Fiches produits et galerie','Univers de marque','Ordinateur, tablette et téléphone','Boutons WhatsApp et Instagram')}</div>
<div class="c l"><h3>Le cadeau Instagram</h3>{li('L’affiche panoramique','Trois publications prêtes à poster','L’ordre de publication expliqué')}<b class="off">Offert</b></div></div>''')
# 16
sl('l',f'''<h2 style="font-size:158px;line-height:.9;white-space:nowrap">On démarre ?</h2>
<div class="three" style="position:absolute;left:110px;width:1130px;bottom:110px;gap:44px"><div class="t"><h3>1. Vous validez</h3><p>Répondez simplement à ce message, avec vos remarques.</p></div><div class="t"><h3>2. Vous nous envoyez vos infos</h3><p>Modèles, prix, chiffres réels, téléphone et adresse.</p></div><div class="t"><h3>3. On met en ligne</h3><p>Votre site ouvre, et votre Instagram l’annonce.</p></div></div>
{img('c_noir.png','position:absolute;right:120px;bottom:80px;height:760px')}<div style="position:absolute;right:110px;top:84px">{lg(B,B,'mw',330)}</div>''')
css=f'''@font-face{{font-family:A;src:url({W}site/assets/archivo.woff2);font-weight:100 900;font-stretch:62% 125%}}
@page{{size:1920px 1080px;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font:400 29px/1.42 A;color:{B};-webkit-print-color-adjust:exact}}
section{{position:relative;width:1920px;height:1080px;overflow:hidden;padding:100px 110px;break-after:page;break-inside:avoid}}
.k{{background:{B};color:{O}}}.l{{background:{L};color:{B}}}.o{{background:{O};color:{B}}}.g{{background:#292D2F;color:{O}}}
h2{{font-size:100px;line-height:.98;font-weight:820;font-stretch:125%;letter-spacing:-.035em;text-wrap:balance}}h3{{font-size:38px;line-height:1.12;font-weight:750;font-stretch:112%;letter-spacing:-.015em}}
.small{{font-size:22px;color:#c9cdc8}}img{{display:block}}
.panel{{position:absolute;inset:0;background:{L};clip-path:polygon(1269px 0,100% 0,100% 100%,1000px 100%)}}
.three{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}}.three>div:not(.c):not(.t) img{{width:100%;margin-bottom:28px}}.three h3{{margin-bottom:12px}}
.c{{padding:44px;display:flex;flex-direction:column;position:relative}}.v{{flex:1;display:flex;align-items:center}}
.pts{{display:grid;gap:30px}}.pts div{{border-top:2px solid #4a5053;padding-top:22px;display:grid;grid-template-columns:320px 1fr;gap:20px}}
.an{{position:absolute;top:790px;width:410px;text-align:center}}.an h3{{margin-bottom:10px}}
.gridl{{padding:0;display:grid;grid-template:1fr 1fr 96px/1.15fr 1fr}}.gridl>div{{display:flex;align-items:center;justify-content:center}}.cap{{grid-column:1/-1;display:flex;align-items:center;padding:0 60px}}
.two{{grid-template:1fr 96px/1fr 1fr!important}}.im{{position:absolute;left:110px;bottom:110px;display:flex;gap:36px}}.im img{{width:398px}}
.col{{padding:0;display:flex}}.col>div:not(.ty){{padding:90px 44px;height:700px}}.col h3,.col h2{{margin-bottom:22px}}.col .l{{padding-left:110px!important}}
.ty{{position:absolute;left:0;right:0;bottom:0;height:380px;background:#fff;display:flex;align-items:center;gap:80px;padding:0 110px}}.ty span{{font-size:230px;font-weight:850;font-stretch:125%;letter-spacing:-.05em;line-height:1}}
.tag{{position:absolute;right:0;bottom:0;background:{L};color:{B};font-size:34px;font-weight:650;padding:36px 110px 36px 90px;max-width:1010px;clip-path:polygon(38px 0,100% 0,100% 100%,0 100%)}}
.br{{background:#101214;padding:0 0 0;box-shadow:0 30px 60px #0008}}.br>div{{height:34px;display:flex;gap:9px;align-items:center;padding-left:16px}}.br i{{width:11px;height:11px;border-radius:50%;background:#5a6063}}.br img{{width:100%}}
.phn{{border:11px solid {B};border-radius:46px;overflow:hidden;background:{B};box-shadow:0 26px 50px #10121444}}.phn img{{width:100%}}
.road{{position:absolute;left:110px;right:110px;top:380px;display:grid;grid-template-columns:repeat(4,1fr);gap:36px}}.road div{{border-top:8px solid {L};padding-top:26px}}.road h3{{font-size:44px;margin-bottom:12px}}.ln{{position:absolute;left:0;right:0;bottom:66px;height:6px;background:{L}}}
.half{{position:absolute;inset:0;clip-path:polygon(0 0,960px 0,691px 100%,0 100%)}}
.ig{{position:absolute;left:190px;top:80px;width:500px;height:920px;background:#fff;border:13px solid {B};border-radius:58px;overflow:hidden;box-shadow:0 34px 60px #10121444;font-size:20px}}.hd{{text-align:center;font-weight:700;padding:30px 0 8px}}.pr{{display:flex;gap:20px;align-items:center;padding:20px 24px 28px;line-height:1.35}}.gr{{display:grid;grid-template-columns:repeat(3,1fr);gap:2px}}.gr i{{aspect-ratio:3/4;background:#ecedea center/cover}}
.trio{{display:flex;gap:20px}}.trio img{{width:240px}}
ul{{list-style:none;padding:0;margin-top:30px;display:grid;gap:17px}}li{{padding-left:28px;position:relative;line-height:1.3}}li::before{{content:"";position:absolute;left:2px;top:8px;width:8px;height:21px;background:currentColor;transform:skewX(-14deg)}}.k li::before,.g li::before{{background:{L}}}
.off{{position:absolute;left:44px;bottom:38px;font-size:84px;font-weight:850;font-stretch:125%;letter-spacing:-.04em;line-height:1}}'''
open('deck.html','w').write(f'<!doctype html><html lang="fr"><meta charset="utf-8"><title>YA.SCOOTER : identité de marque et site web</title><style>{css}</style>{"".join(S)}</html>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);pg=b.new_page(viewport={'width':1920,'height':1080});pg.goto(W+'deck.html');pg.wait_for_timeout(2500);pg.pdf(path='YA_SCOOTER_Presentation.pdf',width='1920px',height='1080px',print_background=True)
