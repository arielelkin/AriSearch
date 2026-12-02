"""Verify the lengths, angles and forced square lattice of the critical macrotiles."""
from pathlib import Path
import runpy

source = runpy.run_path(str(Path(__file__).with_name("voronoi-regularized-mixed-macros-2026-12-01.py")))
geom = source["D"]
sub, dot, cross = (geom[k] for k in ("sub", "dot", "cross"))
root3 = geom["r3"]
m = 15-5*root3


def features(poly):
    vectors = [sub(b,a) for a,b in geom["edges"](poly)]
    h = [geom["heading"](d) for d in vectors]
    angles = [(h[i-1]+6-v)%12 for i,v in enumerate(h)]
    lengths = [dot(v,v) for v in vectors]
    assert all(geom["sign"](s-m*m)>=0 for s in lengths)
    for i,angle in enumerate(angles):
        if angle==4:
            assert (lengths[i-1]==m*m)+(lengths[i]==m*m)==1
        if lengths[i]==m*m:
            assert angles[i]!=3 and angles[(i+1)%len(poly)]!=3
    return angles,lengths


if __name__=="__main__":
    (H,_),(T,_) = source["generators"]()
    h,hs = features(H)
    t,ts = features(T)
    assert h==[4]*6 and hs.count(m*m)==3
    assert sorted(t)==[3]*4+[4]*4+[8]*4 and ts.count(m*m)==4
    i=next(i for i,s in enumerate(ts) if s==m*m)
    assert {t[i],t[(i+1)%len(t)]}=={4,8}
    assert all((t[k],t[(k+1)%len(t)])==(t[i],t[(i+1)%len(t)])
               for k,s in enumerate(ts) if s==m*m)
    center=tuple(sum(v[j] for v in T)/len(T) for j in (0,1))
    u=tuple(T[i][j]+T[(i+1)%len(T)][j]-2*center[j] for j in (0,1))
    offsets={sub(v,center) for v in T}
    assert {(-y,x) for x,y in offsets}==offsets
    area=sum(cross(a,b) for a,b in geom["edges"](T))/2
    assert area==900 and dot(u,u)==1800-450*root3
    assert geom["sign"](dot(u,u)-area)>0 and geom["sign"](2*area-dot(u,u))>0
    print("Both short-side palettes verified. T area 900, forced lattice covolume 1800 - 450 sqrt(3).")
