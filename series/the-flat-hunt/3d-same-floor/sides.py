import sys,math,datetime
sys.path.insert(0,'/home/claude/repo/ig-kit'); import sun_facts as sf
N={'North':(0,1),'East':(1,0),'South':(0,-1),'West':(-1,0)}
def sun(m,d=datetime.date(2026,12,21)):
    a,z=sf.position('noida',d,int(m//60),m%60); a,z=math.radians(a),math.radians(z); return math.degrees(a),math.degrees(z)%360,(math.sin(z)*math.cos(a),math.cos(z)*math.cos(a),math.sin(a))
def hours(d,off=10):
    r={k:[] for k in N}
    for m in range(300,1200,5):
        al,az,v=sun(m,d)
        for k,n in N.items():
            if al>0 and v[0]*n[0]+v[1]*n[1]>=math.sin(math.radians(off)): r[k].append(m)
    return {k:(round(len(v)/12,2),f"{v[0]//60}:{v[0]%60:02d}-{v[-1]//60}:{v[-1]%60:02d}" if v else '-') for k,v in r.items()}
if __name__=='__main__':
    for d in (datetime.date(2026,12,21),datetime.date(2026,6,21)): print(d,hours(d),'no 10deg rule',{k:v[0] for k,v in hours(d,0).items()})
    for m in(500,540,720,800,900,960,1000): al,az,_=sun(m); print(m//60,m%60,round(al),round(az))
