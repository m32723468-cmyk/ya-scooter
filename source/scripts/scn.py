import bpy,sys,math,random
from mathutils import Vector
import cv2,numpy as np
name=sys.argv[1]; q=float(sys.argv[2]) if len(sys.argv)>2 else 1
# crop offsets + wheel contact points (crop px)
import json
CR=json.load(open('crops.json'))
CT={'blanc':((415,1626),(1500,1636),1.15),'noir':((676,1642),(1340,1514),1.15),'kick':((1345,1683),(533,1591),1.02)}
def contacts(n):
    x0,y0=CR[n][:2];k=2576/1932
    a,b,h=CT[n];return (a[0]*k-x0,a[1]*k-y0),(b[0]*k-x0,b[1]*k-y0),h
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.device='CPU'
S.cycles.use_denoising=True;S.cycles.max_bounces=6;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True
def world(c,s): n=W.node_tree.nodes['Background'];n.inputs[0].default_value=(*c,1);n.inputs[1].default_value=s
def concrete(col,rough=.75,bump=.25,scale=1.2,var=.35,wet=0):
    m=bpy.data.materials.new('c');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;p=N['Principled BSDF']
    tc=N.new('ShaderNodeNewGeometry')
    n1=N.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=scale;n1.inputs['Detail'].default_value=10;n1.inputs['Roughness'].default_value=.62
    n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=90;n2.inputs['Detail'].default_value=4
    for n in(n1,n2):L.new(tc.outputs['Position'],n.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.3;e[1].position=.72
    e[0].color=(*[c*(1-var) for c in col],1);e[1].color=(*[min(1,c*(1+var*.5)) for c in col],1)
    L.new(n1.outputs[0],r.inputs[0]);L.new(r.outputs[0],p.inputs['Base Color'])
    b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.004;L.new(n2.outputs[0],b.inputs['Height']);L.new(b.outputs[0],p.inputs['Normal'])
    if wet:
        rr=N.new('ShaderNodeMapRange');rr.inputs[1].default_value=.42;rr.inputs[2].default_value=.6;rr.inputs[3].default_value=.06;rr.inputs[4].default_value=rough
        L.new(n1.outputs[0],rr.inputs[0]);L.new(rr.outputs[0],p.inputs['Roughness'])
    else:p.inputs['Roughness'].default_value=rough
    return m
def flat(col,rough=.6):
    m=bpy.data.materials.new('f');m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough;return m
def emit(col,s):
    m=bpy.data.materials.new('e');m.use_nodes=True;t=m.node_tree;e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=s;t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0]);return m
def box(x,y,z,sx,sy,sz,m,bev=.006,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=rot);o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2
    o.data.materials.append(m);return o
def slabs(x0,x1,y0,y1,s,m,g=.008,st=.5):
    j=0;y=y0
    while y<y1:
        x=x0-(st*s[0] if j%2 else 0)
        while x<x1: box(x+s[0]/2,y+s[1]/2,-.05-random.random()*.0025,s[0]-g,s[1]-g,.1,m,.003);x+=s[0]
        y+=s[1];j+=1
    box((x0+x1)/2,(y0+y1)/2,-.12,x1-x0+4,y1-y0+4,.05,flat((.02,.02,.02)),0)
def panels(x0,x1,z1,y,s,m,g=.012):
    x=x0
    while x<x1:
        z=0
        while z<z1: box(x+s[0]/2,y+.1,z+s[1]/2,s[0]-g,.2,s[1]-g,m,.004);z+=s[1]
        x+=s[0]
    box((x0+x1)/2,y+.25,z1/2,x1-x0,.05,z1,flat((.01,.01,.01)),0)
def sun(rot,s,ang=.6,col=(1,.9,.76)):
    bpy.ops.object.light_add(type='SUN',rotation=[math.radians(a) for a in rot]);l=bpy.context.object.data;l.energy=s;l.angle=math.radians(ang);l.color=col
def area(loc,rot,sz,e,col=(1,1,1)):
    bpy.ops.object.light_add(type='AREA',location=loc,rotation=[math.radians(a) for a in rot]);l=bpy.context.object.data;l.shape='RECTANGLE';l.size,l.size_y=sz;l.energy=e;l.color=col;return bpy.context.object
class Cam:
    def __init__(c,w,h,f,hc,shift=0,x=0):
        c.w,c.h,c.f,c.hc,c.sh,c.x=w,h,f,hc,shift,x
        d=bpy.data.cameras.new('c');d.sensor_width=36;d.sensor_fit='HORIZONTAL';d.lens=f;d.shift_y=shift
        o=bpy.data.objects.new('c',d);S.collection.objects.link(o);o.location=(x,0,hc);o.rotation_euler=(math.pi/2,0,0);S.camera=o
        S.render.resolution_x=int(w*q);S.render.resolution_y=int(h*q);S.render.resolution_percentage=100
    def ray(c,px,py):
        k=36/c.f;return Vector(((px/c.w-.5)*k,1,((.5-py/c.h)*c.h/c.w+c.sh)*k))
    def proj(c,P):
        k=36/c.f;d=P[1];return ((P[0]-c.x)/d/k+.5)*c.w,(.5-(((P[2]-c.hc)/d/k-c.sh)*c.w/c.h))*c.h
place=[]
def scooter(n,cam,ax,ay,flip=False,az=0):
    im=cv2.imread(f'c_{n}.png',-1);H,Wd=im.shape[:2]
    a,b,hm=contacts(n)
    if flip:a=(Wd-a[0],a[1]);b=(Wd-b[0],b[1])
    s=cam.w*cam.f/(36*ay)*hm/1877
    p=cam.proj((ax,ay,az));ox,oy=p[0]-a[0]*s,p[1]-a[1]*s
    C=Vector((cam.x,0,cam.hc));A=Vector((ax,ay,az));r=cam.ray(ox+b[0]*s,oy+b[1]*s);B=C+r*((az-cam.hc)/r.z)
    d=(B-A).normalized();nrm=Vector((d.y,-d.x,0))
    print(n,'A',A,'B',B,'wheelbase',(B-A).length)
    g=48;V=[];U=[]
    for j in range(g+1):
        for i in range(g+1):
            u,v=i/g,j/g;r=cam.ray(ox+u*Wd*s,oy+v*H*s);t=(A-C).dot(nrm)/r.dot(nrm);V.append(C+r*t);U.append((1-u if flip else u,1-v))
    F=[(j*(g+1)+i,j*(g+1)+i+1,(j+1)*(g+1)+i+1,(j+1)*(g+1)+i) for j in range(g) for i in range(g)]
    me=bpy.data.meshes.new(n);me.from_pydata(V,[],F);uv=me.uv_layers.new()
    for l in me.loops:uv.data[l.index].uv=U[l.vertex_index]
    o=bpy.data.objects.new(n,me);S.collection.objects.link(o)
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;tx=t.nodes.new('ShaderNodeTexImage');tx.image=bpy.data.images.load(f'/home/claude/work/c_{n}.png')
    P=t.nodes['Principled BSDF'];t.links.new(tx.outputs[0],P.inputs['Base Color']);t.links.new(tx.outputs[1],P.inputs['Alpha']);P.inputs['Roughness'].default_value=.6
    me.materials.append(m);o.visible_camera=False
    place.append((n,ox*q,oy*q,s*q,flip))
LIME=(.565,.896,.145)
def std(): S.view_settings.view_transform='Standard';S.view_settings.look='None'
def hide(o): o.visible_camera=False;o.visible_glossy=False;return o
random.seed(4)
gray=(.36,.34,.31)
if name=='wall':
    cam=Cam(2000,1250,42,.85,-.02);S.cycles.samples=90
    slabs(-5,5,1.2,6.2,(1.2,.6),concrete((.30,.285,.26),.8,.4));panels(-6,6,4.8,6.2,(2.4,1.2),concrete((.44,.42,.385),.8,.5,.9,.3))
    sun((56,0,38),5.5,.5);world((.62,.75,1),.42)
    for i in range(9): hide(box(.9+i*1.0,1.2,3.6,.42,.1,7.5,flat((.2,.2,.2)),0,(0,math.radians(-14),0)))
    scooter('noir',cam,-.62,3.3)
elif name=='tunnel':
    cam=Cam(2200,1240,30,.72,.03);S.cycles.samples=110
    slabs(-4,4,1,26,(2,2),concrete((.07,.075,.075),.5,.35,.8,.4,wet=1),.006,0)
    m=concrete((.17,.175,.175),.6,.5,.7,.4)
    for i in range(13):
        y=1+i*2
        box(-3.3,y+1,1.6,.3,1.985,3.4,m);box(3.3,y+1,1.6,.3,1.985,3.4,m);box(0,y+1,3.35,6.9,1.985,.3,m)
        # leaning ribs
        for sx in(-1,1): box(sx*3.0,y,1.6,.16,.22,3.6,m,.01,(0,math.radians(sx*8),0))
    for x in(-1.7,1.7): box(x,14,3.17,.1,24,.05,emit(LIME,16),0)
    box(0,27.2,1.6,9,.2,4,emit((.80,1,.45),2.6),0)
    area((0,2.2,3.0),(18,0,0),(3,1),60,(.95,1,.88));world((.05,.06,.06),.5)
    scooter('blanc',cam,-1.0,3.05)
elif name=='plinth':
    cam=Cam(1300,1700,62,1.0,-.04);S.cycles.samples=70;std()
    w=concrete((.80,.80,.765),.85,.15,1.2,.08)
    box(0,6.6,2,9,.2,9,flat(LIME,.85),0);box(0,4,-.05,9,8,.1,w,0)
    box(.35,4.6,.21,2.9,1.7,.42,w,.01);box(1.25,5.75,.85,1.1,.7,1.7,w,.01);box(-1.15,5.9,.45,.7,.7,.9,w,.01)
    sun((50,0,-42),2.7,.5,(1,.95,.88));world((.92,.96,1),.42)
    scooter('kick',cam,.50,4.2,az=.42)
elif name=='columns':
    cam=Cam(1300,1750,30,.8,.26);S.cycles.samples=90
    slabs(-5,5,1.5,17,(1.2,1.2),concrete((.33,.31,.285),.7,.4),.008,0);m=concrete((.5,.475,.435),.8,.5,.7,.3)
    for i in range(8):
        y=4.2+i*1.9
        box(1.75,y,3.2,.42,.62,6.4,m,.01);box(-2.6,y,3.2,.3,1.89,6.4,m,.01)
    box(-.3,10,6.5,5.4,17,.4,m,.01);box(0,19,3,12,.2,7,m,0)
    sun((52,0,72),7,.5);world((.6,.74,1),.5)
    scooter('noir',cam,-.62,3.7)
elif name=='studio':
    cam=Cam(1500,1500,62,.8,-.12);S.cycles.samples=60;std()
    L=flat(LIME,.7);box(0,4,-.05,14,9,.1,L,0);box(0,6.3,3,14,.2,8,L,0)
    # wedge block and dark arch
    box(1.35,5.9,1.9,1.1,.5,4.4,flat((.012,.014,.016),.5),.01,(0,math.radians(14),0))
    sun((48,0,-36),2.3,.5,(1,.97,.92));world((1,1,1),.42)
    scooter('blanc',cam,-.72,4.0)
elif name=='slit':
    cam=Cam(2000,1250,44,.75,-.04);S.cycles.samples=90
    slabs(-5,5,1.2,5.9,(1.2,1.2),concrete((.12,.125,.125),.6,.4,.9,.35,wet=1),.006,0);panels(-6,6,4.8,5.9,(2.4,1.2),concrete((.2,.205,.205),.75,.5,.9,.3))
    # slanted opening in an unseen blocker
    for x in(-5.55,5.15): hide(box(x+2.1,.2,4,9.2,.05,14,flat((.02,.02,.02)),0,(0,math.radians(-14),0)))
    sun((58,0,30),9,.35,(1,.93,.8));world((.5,.6,.65),.16)
    area((-3,2,3),(55,0,-50),(1,3),45,(.8,1,.6))
    scooter('kick',cam,.62,3.35)
S.cycles.samples=int(S.cycles.samples*(.5 if q<.5 else .7))
S.render.image_settings.file_format='PNG';S.render.filepath=f'/home/claude/work/r/{name}_bg.png'
bpy.ops.render.render(write_still=True)
json.dump(place,open(f'r/{name}.json','w'))
