import re,sys
src=open('scn.py').read().split("LIME=(")[0].replace("name=sys.argv[1]","name='ig'").replace("sys.argv[2]) if len(sys.argv)>2","sys.argv[1]) if len(sys.argv)>1")
exec(src)
S.view_settings.view_transform='Standard';S.view_settings.look='None';S.cycles.samples=max(40,int(110*(q if q<1 else .75)));S.cycles.max_bounces=5
LIME=(.565,.896,.145);HC=.42;WY=7.0;AY=4.5
cam=Cam(3240,1350,55.2,HC,131/3240)
F=55.2/36*3240
def X(px,y): return (px-1620)*y/F
def Z(py,y): return HC+(806-py)*y/F
T=math.tan(math.radians(14))
def para(x0,x1,z0,z1,y,dep,m,bev=.004):
    s=lambda z:z*T
    v=[(x0+s(z0),y,z0),(x1+s(z0),y,z0),(x1+s(z1),y,z1),(x0+s(z1),y,z1)];v+=[(a,y+dep,c) for a,b,c in v]
    me=bpy.data.meshes.new('p');me.from_pydata(v,[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]);me.update()
    o=bpy.data.objects.new('p',me);S.collection.objects.link(o);me.materials.append(m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2
    return o
dark=concrete((.023,.0255,.028),.5,.12,.8,.25)
floor=concrete((.014,.015,.017),.3,.10,.35,.3,wet=1)
for n_ in floor.node_tree.nodes:
    if n_.type=='MAP_RANGE': n_.inputs[3].default_value=.13;n_.inputs[4].default_value=.30;n_.inputs[1].default_value=.3;n_.inputs[2].default_value=.7
box(0,8,-.05,40,24,.1,floor,0)
# wall built from leaning plates, alternating depth, with a gap for the light panel
PL,PR=X(880,WY),X(2010,WY)
x=PL-.03;i=0
while x>-6: w=.62 if i%3 else .3; para(x-w+.012,x,0,3,WY-(.05 if i%2 else 0),.3,dark);x-=w;i+=1
x=PR+.03;i=0
while x<6: w=.62 if i%3 else .3; para(x,x+w-.012,0,3,WY-(.05 if i%2 else 0),.3,dark);x+=w;i+=1
# light panel: lime, a touch deeper toward the top
m=bpy.data.materials.new('lp');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links
e=N.new('ShaderNodeEmission');g=N.new('ShaderNodeNewGeometry');sp=N.new('ShaderNodeSeparateXYZ');r=N.new('ShaderNodeMapRange')
L.new(g.outputs['Position'],sp.inputs[0]);L.new(sp.outputs[2],r.inputs[0]);r.inputs[1].default_value=0;r.inputs[2].default_value=1.6;r.inputs[3].default_value=1.04;r.inputs[4].default_value=.86
e.inputs[0].default_value=(*LIME,1);L.new(r.outputs[0],e.inputs[1]);L.new(e.outputs[0],N['Material Output'].inputs[0])
para(PL,PR,0,3,WY+.12,.05,m,0)
# hairline of light where wall meets floor, running through all three posts
box(0,WY-.075,.012,20,.012,.012,emit(LIME,1.7),0)
# lettering
fnt=bpy.data.fonts.load('/home/claude/work/ig/disp.ttf')
white=bpy.data.materials.new('wh');white.use_nodes=True;p=white.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(.90,.90,.86,1);p.inputs['Roughness'].default_value=.5;p.inputs['Emission Color'].default_value=(.91,.91,.86,1);p.inputs['Emission Strength'].default_value=.52
black=flat((.0016,.002,.0025),.9)
sc=None
def word(s,px,py,mat,y=WY-.10,ext=.022):
    global sc
    c=bpy.data.curves.new(s,'FONT');c.font=fnt;c.body=s;c.extrude=ext;c.bevel_depth=.0015;c.space_character=.965
    o=bpy.data.objects.new(s,c);S.collection.objects.link(o);o.rotation_euler=(math.pi/2,0,0);c.materials.append(mat);bpy.context.view_layer.update()
    if sc is None: sc=(800*y/F)/o.dimensions.x
    o.scale=(sc,sc,1);bb=o.bound_box;o.location=(X(px,y)-min(b[0] for b in bb)*sc,y,Z(py,y));bpy.context.view_layer.update()
    print(s,'px',px,px+o.dimensions.x*F/y)
R=(318,512,706)
word('HELLO',160,R[0],white)
for s,py in zip(('WE','ARE','YA.'),R): word(s,1420,py,black,WY-.02)
word("LET\u2019S",2300,R[1],white);word('RIDE.',2300,R[2],white)
# lights: hard key from upper left (long shadow into post 3), soft rims for the wall relief
def spot(loc,to,e,size,ang,col=(1,1,1)):
    d=bpy.data.lights.new('s','SPOT');d.energy=e;d.shadow_soft_size=size;d.spot_size=math.radians(ang);d.spot_blend=.9;d.color=col
    o=bpy.data.objects.new('s',d);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
spot((-4.2,2.6,2.7),(.9,5.6,0),820,.05,62,(1,.96,.9))
area((-5.2,5.9,2.6),(0,-62,0),(1.2,2.5),110,(.93,1,.85));area((5.4,5.9,2.6),(0,62,0),(1.2,2.5),120,(.93,1,.85))
world((.5,.6,.6),.10)
s=1270/ (cam.w*cam.f/(36*AY)*1.15) ;print('fit',s)
# front contact so the scooter sits centred over the middle post and crosses both seams
a,b,hm=contacts('blanc');k=cam.w*cam.f/(36*AY)*hm/1877
scooter('blanc',cam,X(1620-1910*k/2+a[0]*k,AY),AY)
S.render.image_settings.file_format='PNG';S.render.filepath='/home/claude/work/r/ig_bg.png'
bpy.ops.render.render(write_still=True);json.dump(place,open('r/ig.json','w'))
