"""Verify mixed-magnitude hexagon certificates with free positive lengths."""
from collections import defaultdict
from fractions import Fraction as F
import importlib.util
from itertools import permutations, product
import json
from pathlib import Path

import z3

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('resonant', HERE/'resonant-hexagon-corona-2026-12-01.py')
res = importlib.util.module_from_spec(spec)
spec.loader.exec_module(res)
STEP = res.STEP
VTX = ((0,0),(0,0),(-1,1),(-1,0),(-1,0),(0,-1))


def headings(w):
    h=(F(1),F(0)); out=[]
    for i in range(6):
        out.append(h)
        h=res.mul(h,(F(1,2),F(1,2)))
        q=w[(i+1)%6]
        for _ in range(abs(q)):h=res.mul(h,(F(397,403),F(-40 if q>0 else 40,403)))
    return out


def residual_status(w, blocked, timeout):
    s=z3.Solver();s.set(timeout=timeout)
    coords=[(x,y) for x,y in product(range(-2,3),repeat=2) if abs(x+y)<=2]
    vert=defaultdict(list);edges=defaultdict(list)
    arr=[res.ports(w[t],range(6*t,6*t+6),j) for t in range(2) for j in range(12)]
    lens=z3.Reals(' '.join(f'l{i}' for i in range(12)))
    for length in lens:
        s.add(length>=1)
    for t,word in enumerate(w):
        hs=headings(word)
        for k in range(2):
            s.add(sum(z3.RealVal(str(h[k]))*lens[6*t+i] for i,h in enumerate(hs))==0)
    for pairs in blocked:s.add(z3.Or([lens[i]!=lens[j] for i,j in pairs]))
    states={}
    for p in coords:
        x,y=p
        states[p]=opt=[z3.Bool(f's{x}_{y}_{i}') for i in range(24)]
        s.add(z3.PbEq([(b,1) for b in opt],1))
        for k,(dx,dy) in enumerate(VTX):
            key=(x+dx,y+dy),k%2
            hi=z3.Bool(f'h{x}_{y}_{k}')
            sign=z3.Bool(f'g{key}')
            high=[i for i in range(24) if abs(arr[i][k][1])==2]
            plus=[i for i in range(24) if arr[i][k][1] in (1,-2)]
            s.add(hi==z3.Or([opt[i] for i in high]),sign==z3.Or([opt[i] for i in plus]))
            vert[key].append(hi)
            qx,qy=STEP[k]
            ek=((x,y),k) if k<3 else ((x+qx,y+qy),k-3)
            edges[ek].append((p,k))
    for incidents in vert.values():
        assert len(incidents)<=3
        count=[(b,1) for b in incidents]
        s.add(z3.PbEq(count,1) if len(count)==3 else z3.PbLe(count,1))
    for number,inc in enumerate(edges.values()):
        if len(inc)<2:continue
        edge=z3.Real(f'm{number}')
        for p,k in inc:
            for i in range(24):s.add(z3.Implies(states[p][i],edge==lens[arr[i][k][0]]))
    s.add(states[0,0][12])  # Dihedral symmetry around a B-centered disk.
    return str(s.check())


def verify_periodic_map(w, tor):
    a,b,c,states = tor
    def state(x,y):
        return states[((x-b*(y//c))%a)*c + y%c]
    pairs = set()
    vertex_sums = defaultdict(int)
    for x,y in product(range(a),range(c)):
        i = state(x,y)
        t = i//12
        face = res.ports(w[t],range(6*t,6*t+6),i%12)
        for k,(dx,dy) in enumerate(VTX):
            u,v = x+dx,y+dy
            vertex_sums[(u-b*(v//c))%a,v%c,k%2] += face[k][1]
        for k,(dx,dy) in enumerate(STEP[:3]):
            j = state(x+dx,y+dy)
            other = res.ports(w[j//12],range(6*(j//12),6*(j//12)+6),j%12)
            left,right = face[k][0],other[k+3][0]
            if left!=right:
                pairs.add(tuple(sorted((left,right))))
    assert len(states)==a*c and len(vertex_sums)==2*a*c
    assert all(v==0 for v in vertex_sums.values())
    return pairs


def check_control(control):
    w = control['angles']
    lengths = list(map(F,control['lengths']))
    polys = [res.polygon(word,range(6*t,6*t+6),lengths) for t,word in enumerate(w)]
    chart = [(tuple(p),t,s) for p,t,s in control['patch']]
    placed = res.develop(polys,chart)
    report = res.verify_patch(polys,list(placed.values()),frame='sqrt3')
    assert report['tile_count']==37 and report['seed_depth']==3
    a,b,c = control['hnf']
    states = [12*t+s for p,t,s in control['torus']]
    pairs = verify_periodic_map(w,(a,b,c,states))
    assert all(lengths[i]==lengths[j] for i,j in pairs)
    def role(x,y):
        i=states[((x-b*(y//c))%a)*c+y%c]
        return i//12,i%12
    chart=[((x,y),*role(x,y)) for x in range(max(a,b)+2) for y in range(c+2)]
    lift=res.develop(polys,chart)
    vectors=[]
    for p in ((a,0),(b,c)):
        source=lift[0,0]['polygon']
        target=lift[p]['polygon']
        diff=res.sub(target[0],source[0])
        assert all(res.sub(q,p)==diff for p,q in zip(source,target))
        vectors.append(diff)
    def area(poly):
        return abs(sum(x*v-y*u for (x,y),(u,v) in zip(poly,poly[1:]+poly[:1])))/2
    (x,y),(u,v)=vectors
    assert abs(x*v-y*u)==sum(area(polys[i//12]) for i in states)>0
    return {'tile_count':37,'seed_depth':3,'period_vectors':[[str(x),str(y)] for x,y in vectors],
            'period_area_over_sqrt3':str(abs(x*v-y*u))}


def dihedral(words):
    return sorted({min(x[i:]+x[:i] for x in (w,w[::-1]) for i in range(6))
                   for w in permutations(words)})


def main():
    data=json.loads((HERE.parent/'certificates/mixed-magnitude-hexagon-coronas-2026-12-01.json').read_text())
    print(check_control(data['control']),flush=True)
    words=list(product(dihedral((-1,-1,-1,1,1,1)),dihedral((-2,-2,-1,1,2,2))))
    assert len(data['rows'])==len(words)==48
    for i,(w,row) in enumerate(zip(words,data['rows'])):
        blocks=[verify_periodic_map(w,tor) for tor in row['tori']]
        if row['status']=='unsat':
            status=residual_status(w,blocks,180000)
            assert status=='unsat',(i,status)
        else:
            assert row['status']=='unknown'
        print(i, row['status'], len(blocks), flush=True)


if __name__ == '__main__':
    main()
