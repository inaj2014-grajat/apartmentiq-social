import bpy,sys,math,random,os,time,argparse,json
sys.path.insert(0,'/home/claude/r3d/d'); sys.path.insert(0,'/home/claude/r3d'); import sides
A=argparse.ArgumentParser(); A.add_argument('--frames',default=''); A.add_argument('--pct',type=int,default=20); A.add_argument('--spp',type=int,default=6); A.add_argument('--out',default='a'); A=A.parse_args()
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; random.seed(4)
from critters import *
FPS=24; R=5.5; BD=2.6; FH=3.6; X=R+BD
cuts=dict(one=0,E=3.5,N=8.6,W=12.2,S=15.2,top=20.0,end=24.2)
def shot(t): return [k for k,v in cuts.items() if t>=v-1e-6][-1]
cl=lambda u:max(0.,min(1.,u)); ease=lambda u:cl(u)**2*(3-2*cl(u)); seg=lambda t,a,b:cl((t-a)/(b-a)); es=lambda t,a,b:ease(seg(t,a,b))
def clock(t):
    s=shot(t)
    if s=='one': return 560
    if s=='E': return 500+es(t,3.5,6.4)*(738-500)
    if s=='N': return 755
    if s=='W': return 765
    if s=='S': return 785+es(t,17.0,19.9)*(1016-785)
    return 790
M={}; G={}
def mat(n,c,r=.8,em=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r
    if em: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=em
    M[n]=m
for a in [('wall',(.84,.80,.72)),('slab',(.90,.88,.84)),('tile',(.74,.64,.50)),('frame',(.13,.15,.17),.5),('glass',(.10,.19,.26),.08),('rail',(.20,.23,.26),.4),('terra',(.62,.22,.10)),('leaf',(.08,.27,.07)),('leaf2',(.16,.38,.10)),('cush',(.03,.30,.36)),('mat',(.45,.12,.10)),('wood',(.42,.23,.10)),('cut',(.07,.12,.18)),('floorp',(.80,.74,.64)),('white',(.92,.92,.9)),('cl1',(.78,.14,.12)),('cl2',(.12,.36,.60)),('cl3',(.88,.62,.10)),('c1',(.42,.50,.60)),('c2',(.52,.59,.67)),('land',(.24,.36,.20)),('curt',(.80,.74,.62)),('curtN',(.56,.66,.74)),('brick',(.58,.27,.16))]: mat(*a)
def box(x0,x1,y0,y1,z0,z1,m,g='main',k=0):              # k quarter turns: 0 south, 1 east, 2 north, 3 west
    V_,F_=G.setdefault((g,m),([],[])); n=len(V_)
    for x in(x0,x1):
        for y in(y0,y1):
            for z in(z0,z1):
                a,b=x,y
                for _ in range(k): a,b=-b,a
                V_.append((a,b,z))
    F_+=[tuple(n+i for i in f) for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
def slice_(z,g,detail=False):
    box(-R,R,-R,R,z-.3,z+FH-.3,'wall',g)
    for k in range(4):
        box(-R,R,-X,-R,z-.3,z,'slab',g,k); box(-R+.12,R-.12,-X+.12,-R,z,z+.02,'tile',g,k)
        for s in(-1,1): box(min(s*R,s*(R-.14)),max(s*R,s*(R-.14)),-X,-R,z,z+FH-.3,'brick',g,k)
        for a,b in((-4.2,-.1),(.1,4.2)):
            box(a,b,-R-.06,-R+.05,z+.05,z+2.75,'frame',g,k); w=(b-a)/2
            for j in(0,1): box(a+j*w+.1,a+(j+1)*w-.06,-R-.09,-R,z+.16,z+2.64,('curtN' if k==2 and detail else 'curt' if (detail and (j+(a>0))%2==0) or random.random()<.35 else 'glass'),g,k)
        box(-R,R,-X+.02,-X+.10,z+.92,z+1.0,'rail',g,k); n=6
        for j in range(n+1): x=-R+.1+(2*R-.2)*j/n; box(x-.03,x+.03,-X+.03,-X+.09,z,z+.95,'rail',g,k)
        for q in(.30,.58): box(-R,R,-X+.05,-X+.072,z+q,z+q+.022,'rail',g,k)
for i in range(1,7): slice_(-i*FH,'main')
slice_(0,'main',True)
for i in range(1,6): slice_(i*FH,'lift')
box(-R,R,-R,R,6*FH-.3,6*FH-.1,'slab','lift'); box(-2,2,-2,2,6*FH-.2,6*FH+1.6,'wall','lift')
for k in range(4): box(-R,R,-X,-R+.01,6*FH-.3,6*FH-.12,'slab','lift',k)
for k in range(4): box(-R,R,-X,-R,FH-.3,FH-.02,'slab','ghost',k)                                     # the slab above: unseen, still casts its real shadow
# the cut face: a floor plan
zt=FH-.3; box(-R+.2,R-.2,-R+.2,R-.2,zt,zt+.02,'floorp'); 
for a in((-R,R,-R,-R+.28),(-R,R,R-.28,R),(-R,-R+.28,-R,R),(R-.28,R,-R,R)): box(*a,zt,zt+.10,'cut')
for k in range(4): box(1.5,R,-1.62,-1.5,zt,zt+.08,'cut','main',k)
for a in((-1.6,1.6,-1.6,-1.42),(-1.6,1.6,1.42,1.6),(-1.6,-1.42,-1.6,1.6),(1.42,1.6,-1.6,1.6)): box(*a,zt,zt+.10,'cut')
def pot(x,y,k,s=1.):
    box(x-.26*s,x+.26*s,y-.26*s,y+.26*s,.02,.5*s,'terra','main',k)
    for j in range(5):
        a=j*1.26; px,py=x+.2*s*math.cos(a),y+.2*s*math.sin(a); q=(px,py)
        for _ in range(k): q=(-q[1],q[0])
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.3*s,location=(*q,(.75+.14*(j%3))*s)); o=bpy.context.object; o.data.materials.append(M['leaf' if j%2 else 'leaf2']); [setattr(p,'use_smooth',True) for p in o.data.polygons]
for k,L in enumerate([[(-4.8,-6.1),(4.85,-6.0)],[(-4.8,-6.1),(4.75,-6.2)],[(-4.85,-6.1)],[(4.8,-6.1),(4.2,-5.95)]]): [pot(x,y,k,random.uniform(.85,1.15)) for x,y in L]
for i in range(1,5):                                       # people live here
    for k in range(4):
        for _ in range(3):
            x=random.uniform(-4.6,4.6); z=-i*FH; c=random.choice(['cl1','cl2','cl3','leaf','leaf2','white'])
            if c in('leaf','leaf2'): box(x-.2,x+.2,-6.2,-5.8,z,z+.45,'terra','main',k); box(x-.35,x+.35,-6.3,-5.7,z+.45,z+1.2,c,'main',k)
            else: box(x-.35,x+.35,-X+.0,-X+.13,z+.35,z+1.03,c,'main',k)
def rnd(x,y,z,r,h,m,k,b=.1):
    q=(x,y)
    for _ in range(k): q=(-q[1],q[0])
    bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=r,depth=h,location=(*q,z+h/2)); o=bpy.context.object; o.data.materials.append(M[m]); w=o.modifiers.new('b','BEVEL'); w.width=b; w.segments=4; [setattr(p,'use_smooth',True) for p in o.data.polygons]
rnd(.2,-6.95,.02,1.15,.20,'cush',1); rnd(.3,-6.95,.02,1.15,.20,'cl3',0)                             # beds east and south
box(-1.9,1.5,-7.75,-6.0,.02,.07,'mat','main',2); box(-1.75,1.35,-7.6,-6.15,.07,.08,'cl3','main',2); box(-1.6,1.2,-7.45,-6.3,.08,.09,'mat','main',2)
for x in(2.2,4.6): box(x-.04,x+.04,-6.3,-6.22,0,1.9,'rail','main',3)                                   # washing on the west side
box(2.2,4.6,-6.28,-6.24,1.86,1.9,'rail','main',3)
for j,c in enumerate(('cl1','white','cl2')): box(2.4+j*.75,2.95+j*.75,-6.29,-6.23,1.0,1.88,c,'main',3)
box(2.6,3.9,-6.6,-5.9,.55,.68,'wood'); [box(a,a+.1,b,b+.1,0,.55,'wood') for a in(2.65,3.75) for b in(-6.55,-6.05)]; box(3.0,3.25,-6.35,-6.1,.68,.95,'white')
box(-300,300,-300,300,-6.3*FH-1,-6.3*FH,'land')
for j in range(120):
    a=random.uniform(0,6.283); d=random.uniform(55,190); x,y=d*math.cos(a),d*math.sin(a); w=random.uniform(6,12); h=random.uniform(8,28); z=-6.3*FH; c=random.choice(['c1','c2']); box(x-w/2,x+w/2,y-w/2,y+w/2,z,z+h,c)
    for f in range(1,int(h//3.2)): box(x-w/2-.06,x+w/2+.06,y-w/2-.06,y+w/2+.06,z+f*3.2,z+f*3.2+.9,'c2' if c=='c1' else 'c1')
OB={}
for (g,m),(V_,F_) in G.items():
    me=bpy.data.meshes.new(m); me.from_pydata(V_,[],F_); me.materials.append(M[m]); o=bpy.data.objects.new(g+m,me); S.collection.objects.link(o); OB.setdefault(g,[]).append(o)
for o in OB['ghost']: o.visible_camera=False; o.visible_diffuse=False; o.visible_glossy=False
FONT=bpy.data.fonts.load('/home/claude/repo/ig-kit/fonts/Inter-ExtraBold.otf')
for s,x,y in(('N',0,3.5),('S',0,-3.5),('E',3.5,0),('W',-3.5,0)):
    c=bpy.data.curves.new(s,'FONT'); c.body=s; c.size=2.5; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=.02; c.font=FONT
    o=bpy.data.objects.new(s,c); o.data.materials.append(M['cut']); o.location=(x,y,zt+.04); S.collection.objects.link(o)
cat=Critter((.90,.36,.06)); dog=Critter((.018,.018,.021),True,1.12)
# ---- acting. Each side has its own frame: u runs along the balcony to the viewer's right, v is out towards the viewer.
SIDE=dict(S=((1,0),(0,-1)),E=((0,1),(1,0)),N=((-1,0),(0,1)),W=((0,-1),(-1,0)))
def at(s,u,v,z=0): a,b=SIDE[s]; return V((a[0]*u+b[0]*(R+v),a[1]*u+b[1]*(R+v),z+.03))
def yaw(s,d=0): a=SIDE[s][0]; return math.atan2(a[1],a[0])+d     # 0 = facing the viewer's right
def mix(p,q,u): return lerp(P[p] if isinstance(p,str) else p,P[q] if isinstance(q,str) else q,u)
def lag(p,w,dz=0):                                              # the tail trails the body
    q=dict(p); q['tail']=[[a,b+w*(i+1)**1.4*.09,c+dz*(i+1)*.05] for i,(a,b,c) in enumerate(p['tail'])]; return q
def jump(t,t0,t1,a,b,h): u=seg(t,t0,t1); return a.lerp(b,u)+V((0,0,h*4*u*(1-u))),u
def breathe(p,t): q=dict(p); k=.018*math.sin(t*2.6); q['hip']=[p['hip'][0],p['hip'][1],p['hip'][2]+k]; return q
def enter(t,s,t0,u0,u1):                                        # leap in from the left, land, settle
    if t<t0+.5:
        pos,u=jump(t,t0-.12,t0+.5,at(s,u0,1.35),at(s,u1,1.35),1.5); return pos,yaw(s),lag(mix('leap','land',ease((u-.55)/.45)),0,-1.5*u),.45*(1-2*u),1
    k=t-t0-.5; sq=1-.20*math.exp(-k*9)*math.cos(k*22); w=1.5*math.exp(-k*2.6)*math.sin(k*9)
    return at(s,u1+.10*ease(k/.4),1.35),yaw(s),lag(mix('land','stand',ease(k/.42)),w),0,sq
def leave(t,s,t0,t1,u0,u1,h=1.6):                               # t0 wind-up, t1 take-off
    if t<t1:
        w=ease((t-t0)/(t1-t0-.12)); wig=.05*math.sin(t*38)*seg(t,t0+.2,t1-.1)
        p=dict(mix('stand','crouch',w)); p['hip']=[p['hip'][0]-.1*w,p['hip'][1]+wig,p['hip'][2]]; return at(s,u0-.22*w,1.35),yaw(s),lag(p,wig*14),0,1
    pos,u=jump(t,t1,t1+.52,at(s,u0-.22,1.35),at(s,u1,1.35),h); return pos,yaw(s),mix('crouch','leap',ease(u/.28)),.55*(1-2*u),1
def look(p,y,h=0): q=dict(p); q['hy']=y; q['hp']=p['hp']+h; return q
def C(a): cat.pose(a[2],a[0],a[1],a[3],a[4])
def act(t):
    s=shot(t)
    if s=='one': cat.pose(breathe(P['curl'],t),at('E',.2,1.4,.2),yaw('E',math.pi*1.0),0); 
    elif s=='E':
        bed=at('E',.2,1.4,.2); y0=yaw('E',-math.pi*.75)
        if t<6.35: cat.pose(breathe(P['curl'],t),bed,y0)
        elif t<7.45:
            u=es(t,6.35,6.95); p=mix('curl','sit',u); p['eye']=1. if t>6.5 else 0.; p=look(p,(-.2-.9*es(t,7.0,7.3))*u+1.5*(1-u)*0,-.35*es(t,6.8,7.1)); cat.pose(lag(p,.5*math.sin(t*5)*u),bed,y0)
        else:
            u=es(t,7.45,7.75)
            if t<7.75: p=mix('sit','stand',u); cat.pose(p,bed.lerp(at('E',.6,1.35),u),y0+((yaw('E')-y0+math.pi)%(2*math.pi)-math.pi)*u)
            else: C(leave(t,'E',7.75,8.12,.6,9.5))
    elif s=='N':
        if t<11.15: 
            a=list(enter(t,'N',8.6,-9.5,-3.45)); a[2]=look(a[2],-.75*es(t,9.5,9.8),.1*es(t,9.5,9.8)); C(a)
        else: C(leave(t,'N',11.15,11.62,-3.35,9.5,2.7))
    elif s=='W':
        if t<14.25:
            a=list(enter(t,'W',12.2,-9.5,-.9)); a[2]=look(a[2],(-.9*es(t,13.0,13.25)+.5*es(t,13.7,13.95)),-.4*es(t,13.0,13.3)+.3*es(t,13.9,14.1)); C(a)
        else: C(leave(t,'W',14.25,14.68,-.8,9.5))
    elif s=='S':
        bed=at('S',.3,1.4,.2); y0=yaw('S',-math.pi*.75)
        if t<16.25: C(enter(t,'S',15.2,-9.5,-.1))
        else:
            u=es(t,16.25,16.75); w=es(t,16.85,17.5); p=mix(mix('stand','sit',u),'curl',w); p['eye']=1. if t<17.35 else 0.; p=look(p,p['hy'])
            q=at('S',0,1.35).lerp(bed,u); cat.pose(breathe(lag(p,.5*(1-w)*math.sin(t*7)),t),q,yaw('S')+(-math.pi*.75)*ease(seg(t,16.25,17.1)))
    else: cat.pose(P['curl'],at('S',.3,1.4,.2),yaw('S',-math.pi*.75))
    u=es(t,9.55,9.9) if s=='N' else 0; d=lerp(DOGS,DOG,u); d['eye']=1. if u>.4 else 0.
    if s=='N': d=look(d,2.35*u if False else (math.pi*.62)*u*.0+1.05*u); th=abs(math.sin((t-9.9)*9))*(9.9<t<11.0); d['tail']=[[a,b,c+th*i*.16] for i,(a,b,c) in enumerate(d['tail'])]
    dy=.25*es(t,11.6,11.8) if s=='N' else 0; d=dict(d); d['head']=[d['head'][0],d['head'][1],d['head'][2]-dy]
    dog.pose(breathe(d,t*.7),at('N',.1,1.25,.08),yaw('N',math.pi*1.12))
cd=bpy.data.cameras.new('c'); cd.dof.use_dof=True; cd.dof.aperture_fstop=.22; cd.lens=50; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; co=bpy.data.objects.new('c',cd); S.collection.objects.link(co); S.camera=co
def cam(p,q): co.location=p; co.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler()
def orb(tg,az,el,d): a,e=math.radians(az),math.radians(el); return V(tg)+V((d*math.cos(e)*math.cos(a),d*math.cos(e)*math.sin(a),d*math.sin(e)))
def camera(t):
    s=shot(t); cd.dof.use_dof=s in SIDE
    if s=='one': tg=(0,0,.5-2.5*0); cam(orb(tg,-52,21,74-8*es(t,0,1.8)),tg)
    elif s in SIDE:
        a=SIDE[s][1]; az=math.degrees(math.atan2(a[1],a[0])); tg=at(s,dict(E=.15,N=-1.05,W=-.45,S=.15)[s],1.2,1.75); cam(orb(tg,az+9,19,19.2 if s=='N' else 16.8),tg); cd.dof.focus_distance=19 if s=='N' else 16.5
    else: cam(V((0,-.01,100)),V((0,0,0)))
l=bpy.data.lights.new('s','SUN'); l.angle=math.radians(.6); so=bpy.data.objects.new('s',l); S.collection.objects.link(so); so.rotation_mode='QUATERNION'
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']
nt=w.node_tree; b2=nt.nodes.new('ShaderNodeBackground'); tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); cr=nt.nodes.new('ShaderNodeValToRGB'); lp=nt.nodes.new('ShaderNodeLightPath'); mx=nt.nodes.new('ShaderNodeMixShader')
nt.links.new(tc.outputs['Generated'],sx.inputs[0]); nt.links.new(sx.outputs[2],cr.inputs[0]); nt.links.new(cr.outputs[0],b2.inputs[0]); nt.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); nt.links.new(bg.outputs[0],mx.inputs[1]); nt.links.new(b2.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes['World Output'].inputs[0])
cr.color_ramp.elements[0].position=0.; cr.color_ramp.elements[1].position=.30
def light(t):
    al,az,d=sides.sun(clock(t)); k=cl((al+.5)/20); so.rotation_quaternion=V(d).to_track_quat('Z','Y'); l.energy=4.4*k**.5; l.color=(1,.60+.30*k,.32+.48*k); bg.inputs[0].default_value=(.40,.54,.80,1); bg.inputs[1].default_value=.32+.20*k; cr.color_ramp.elements[0].color=(.95-.35*k,.52+.26*k,.28+.62*k,1); cr.color_ramp.elements[1].color=(.10+.02*k,.20+.10*k,.42+.20*k,1)
S.render.engine='CYCLES'; c=S.cycles; c.samples=A.spp; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_quality='FAST'; c.denoising_prefilter='FAST'; c.use_adaptive_sampling=False; c.max_bounces=3; c.diffuse_bounces=2; c.glossy_bounces=1; S.render.film_transparent=False; S.render.use_persistent_data=True
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.render.resolution_x=1080; S.render.resolution_y=1920; S.render.resolution_percentage=A.pct; S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=95
def setup(t):
    z=0 if t>3.5 else -.35*math.sin(math.pi*seg(t,.1,.5))*1+30*es(t,.45,1.75)
    for o in OB['lift']: o.location.z=z; o.hide_render=t>=1.8
    act(t); camera(t); light(t)
def frames():
    F=[]
    def r(a,b,st): F.extend(range(round(a*24),round(b*24),st))
    r(0,1.84,1); r(3.5,6.34,2); r(6.34,8.6,1); r(8.6,9.95,1); r(9.96,11.1,2); r(11.12,12.2,1); r(12.2,13.4,1); r(13.42,14.2,2); r(14.25,15.2,1); r(15.2,17.5,1); r(17.5,20,2); r(20.5,20.51,1)
    return sorted(set(F+[round(20.5*24)]))
if __name__=='__main__':
    os.makedirs(A.out,exist_ok=True); L=[int(x) for x in A.frames.split(',')] if A.frames else frames(); print('N',len(L),flush=True); POS={}
    for f in L:
        p=f'/home/claude/r3d/d/{A.out}/{f:04d}.jpg'
        if os.path.exists(p): continue
        setup(f/24); bpy.context.view_layer.update()
        from bpy_extras.object_utils import world_to_camera_view as wc
        def scr(o,z): q=wc(S,co,o.head.matrix_world@V((0,0,z))); return [round(q.x*1080),round((1-q.y)*1920)]
        POS[f]=[scr(cat,.55),scr(dog,.5)]; json.dump(POS,open(f'/home/claude/r3d/d/pos_{A.out}.json','w')); S.render.filepath=p; q=time.time(); bpy.ops.render.render(write_still=True); print('F',f,round(time.time()-q,1),flush=True)
