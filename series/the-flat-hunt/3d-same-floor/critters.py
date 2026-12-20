"""Dhoop and Chhaya as smooth toy characters, rebuilt from a pose on every frame. x forward, y left, z up."""
import bpy,math
from mathutils import Vector as V,Matrix
def lerp(a,b,u):
    if isinstance(a,dict): return {k:lerp(a[k],b[k],u) for k in a}
    if isinstance(a,(list,tuple)): return [lerp(x,y,u) for x,y in zip(a,b)]
    return a+(b-a)*u
# units: cat is about 1.9 long. feet: FL FR BL BR
P={}
P['stand']=dict(hip=[-.55,0,.82],sh=[.45,0,.86],head=[.98,0,1.28],hy=0.,hp=0.,feet=[[.5,.2,.08],[.5,-.2,.08],[-.55,.22,.08],[-.55,-.22,.08]],tail=[[-.95,0,1.0],[-1.25,0,1.35],[-1.3,0,1.8],[-1.1,0,2.1]],eye=1.)
P['crouch']=dict(hip=[-.6,0,.50],sh=[.38,0,.40],head=[.92,0,.62],hy=0.,hp=.12,feet=[[.62,.24,.08],[.62,-.24,.08],[-.38,.3,.08],[-.38,-.3,.08]],tail=[[-1.05,.05,.40],[-1.5,.15,.30],[-1.9,0,.34],[-2.2,-.2,.5]],eye=1.)
P['leap']=dict(hip=[-.6,0,.75],sh=[.55,0,1.1],head=[1.12,0,1.42],hy=0.,hp=-.15,feet=[[1.35,.18,1.05],[1.28,-.18,.95],[-1.35,.2,.35],[-1.28,-.2,.28]],tail=[[-1.05,0,.72],[-1.5,0,.66],[-1.95,0,.75],[-2.3,0,.95]],eye=1.)
P['land']=dict(hip=[-.5,0,1.0],sh=[.45,0,.55],head=[.95,0,.72],hy=0.,hp=.2,feet=[[.72,.22,.08],[.72,-.22,.08],[-.35,.24,.2],[-.35,-.24,.2]],tail=[[-.8,0,1.35],[-.95,0,1.8],[-.8,0,2.2],[-.5,0,2.4]],eye=1.)
P['sit']=dict(hip=[-.35,0,.42],sh=[.12,0,.95],head=[.35,0,1.52],hy=0.,hp=0.,feet=[[.35,.17,.08],[.35,-.17,.08],[.02,.40,.08],[.02,-.40,.08]],tail=[[-.75,.1,.16],[-.85,.5,.14],[-.45,.85,.14],[.0,.85,.16]],eye=1.)
P['curl']=dict(hip=[-.42,-.12,.36],sh=[.42,-.05,.34],head=[.62,.42,.36],hy=1.5,hp=.15,feet=[[.35,.35,.12],[.15,.40,.12],[-.15,.38,.12],[-.3,.30,.12]],tail=[[-.85,.15,.22],[-.80,.60,.18],[-.35,.86,.17],[.12,.90,.18]],eye=0.)
class Critter:
    def __init__(s,col,dog=False,scale=1.):
        s.dog=dog; s.k=scale; s.root=bpy.data.objects.new('r',None); bpy.context.scene.collection.objects.link(s.root)
        def mat(n,c,r=.75,em=0):
            m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Sheen Weight'].default_value=.25 if r>.6 else 0; return m
        s.fur=mat('fur',col); s.light=mat('light',(.86,.66,.45) if not dog else (.05,.05,.055)); s.dark=mat('dark',(.015,.012,.012),.15); s.white=mat('w',(.95,.95,.93),.2); s.pink=mat('p',(.75,.25,.22) if not dog else (.02,.02,.02),.4); s.iris=mat('i',(.25,.55,.12) if not dog else (.22,.09,.03),.15)
        if not dog:                                           # ginger stripes
            nt=s.fur.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); w=nt.nodes.new('ShaderNodeTexWave'); w.bands_direction='X'; w.inputs['Scale'].default_value=1.15; w.inputs['Distortion'].default_value=2.2; w.inputs['Detail'].default_value=1
            cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.36; cr.color_ramp.elements[1].position=.52; cr.color_ramp.elements[0].color=(.50,.12,.015,1); cr.color_ramp.elements[1].color=(*col,1)
            nt.links.new(tc.outputs['Object'],w.inputs['Vector']); nt.links.new(w.outputs['Color'],cr.inputs['Fac']); nt.links.new(cr.outputs['Color'],b.inputs['Base Color'])
        s.body=s._obj(s.fur); r=s.body.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=.045; r.use_smooth_shade=True; q=s.body.modifiers.new('s','SMOOTH'); q.iterations=7; q.factor=.6
        s.head=bpy.data.objects.new('h',None); bpy.context.scene.collection.objects.link(s.head); s.head.parent=s.root
        s._face()
    def _obj(s,m,par=None):
        o=bpy.data.objects.new('o',bpy.data.meshes.new('o')); o.data.materials.append(m); bpy.context.scene.collection.objects.link(o); o.parent=par or s.root; return o
    def _ball(s,m,loc,sc,par,rot=(0,0,0)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=14,radius=1); o=bpy.context.object; o.data.materials.append(m); o.parent=par; o.location=loc; o.scale=sc; o.rotation_euler=rot
        for p in o.data.polygons: p.use_smooth=True
        return o
    def _face(s):
        h=s.head; B=s._ball
        if not s.dog:
            B(s.fur,(0,0,0),(.40,.43,.38),h); B(s.light,(.27,.10,-.12),(.17,.14,.12),h); B(s.light,(.27,-.10,-.12),(.17,.14,.12),h); B(s.light,(.25,0,-.2),(.14,.12,.09),h); B(s.pink,(.435,0,-.045),(.035,.05,.032),h)
            for y in(1,-1):
                for m,sc,dx in((s.fur,1,0),(s.pink,.68,.045)):
                    bpy.ops.mesh.primitive_cone_add(vertices=20,radius1=.17*sc,radius2=.025,depth=.34*sc); o=bpy.context.object; o.data.materials.append(m); o.parent=h; o.location=(-.02+dx,y*.25,.37-.03*(sc<1)); o.rotation_euler=(-y*.32,.0,0); o.scale=(.55,1,1)
                    for p in o.data.polygons: p.use_smooth=True
        else:
            B(s.fur,(0,0,0),(.42,.40,.38),h); B(s.fur,(.34,0,-.10),(.30,.21,.19),h); B(s.dark,(.62,0,-.02),(.07,.10,.065),h)
            for y in(1,-1): B(s.light,(-.06,y*.40,-.06),(.16,.07,.31),h,(y*.18,.1,0))
        s.eyes=[];s.lids=[]
        for y in(1,-1):
            x=.335 if not s.dog else .33; yy=.165*y; z=.07 if not s.dog else .10
            e=[B(s.white if s.dog else s.iris,(x,yy,z),(.075,.092,.105),h),B(s.dark,(x+.045,yy,z),(.045,.048 if not s.dog else .065,.083),h),B(s.white,(x+.083,yy+.02,z+.035),(.014,.02,.022),h)]
            s.eyes+=e
            c=bpy.data.curves.new('lid','CURVE'); c.dimensions='3D'; c.bevel_depth=.014; sp=c.splines.new('POLY'); sp.points.add(8)
            for i in range(9): a=math.pi*i/8; sp.points[i].co=(x+.085-.03*abs(math.cos(a)),yy+.085*math.cos(a),z-.02-.045*math.sin(a),1)
            o=bpy.data.objects.new('lid',c); c.materials.append(s.dark); bpy.context.scene.collection.objects.link(o); o.parent=h; s.lids.append(o)
        s.ch=[c for c in h.children]
    def pose(s,p,loc,yaw,pitch=0,squash=1.):
        s.root.matrix_world=Matrix.Translation(loc)@Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(-pitch,4,'Y')@Matrix.Diagonal((s.k/math.sqrt(squash),s.k/math.sqrt(squash),s.k*squash,1))
        S=[]
        def cap(a,ra,b,rb,n=5):
            a,b=V(a),V(b)
            for i in range(n+1): u=i/n; S.append((a.lerp(b,u),ra+(rb-ra)*u))
        hip,sh,hd=V(p['hip']),V(p['sh']),V(p['head']); w=1.12 if s.dog else 1
        cap(hip,.36*w,hip.lerp(sh,.5)+V((0,0,-.02)),.355*w,4); cap(hip.lerp(sh,.5)+V((0,0,-.02)),.355*w,sh,.33*w,4); cap(sh,.27*w,hd.lerp(sh,.25)-V((0,0,.05)),.23*w,4)
        for i,f in enumerate(p['feet']):
            f=V(f); y=.17*(1 if i%2==0 else -1); top=(sh if i<2 else hip)+V((0,y,-.08)); kn=(top+f)/2+V((-.06 if i<2 else .10,0,.02)); cap(top,.21 if i<2 else .26,kn,.15,4); cap(kn,.15,f,.105,4); S.append((f+V((.09,0,-.005)),.11))
        T=[hip+V((-.2,0,.08))]+[V(x) for x in p['tail']]; n=18
        for i in range(n+1):
            u=i/n*(len(T)-1); j=min(int(u),len(T)-2); q=u-j; P0=T[max(0,j-1)];P1=T[j];P2=T[j+1];P3=T[min(len(T)-1,j+2)]
            S.append((.5*((2*P1)+(P2-P0)*q+(2*P0-5*P1+4*P2-P3)*q*q+(3*P1-P0-3*P2+P3)*q**3),.115-.035*i/n))
        s._mesh(S); s.head.location=hd; s.head.rotation_euler=(0,p['hp'],p['hy']); op=p['eye']
        for o in s.eyes: o.hide_render=op<.35
        for o in s.lids: o.hide_render=op>=.35
    _ico=None
    def _mesh(s,S):
        if Critter._ico is None:
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1); o=bpy.context.object; Critter._ico=([tuple(v.co) for v in o.data.vertices],[tuple(q.vertices) for q in o.data.polygons]); bpy.data.objects.remove(o)
        vi,fi=Critter._ico; vs=[];fs=[]
        for c,r in S: n=len(vs); vs+=[(c.x+x*r,c.y+y*r,c.z+z*r) for x,y,z in vi]; fs+=[tuple(n+i for i in f) for f in fi]
        me=s.body.data; me.clear_geometry(); me.from_pydata(vs,[],fs); me.update()
DOG=dict(hip=[-.75,0,.42],sh=[.45,0,.50],head=[1.0,0,1.0],hy=0.,hp=0.,feet=[[1.15,.25,.12],[1.15,-.25,.12],[-.35,.48,.12],[-.35,-.48,.12]],tail=[[-1.2,0,.3],[-1.55,.1,.2],[-1.9,.2,.18],[-2.2,.3,.2]],eye=1.)
DOGS=dict(DOG,head=[1.12,.0,.42],hp=.05,eye=0.)
