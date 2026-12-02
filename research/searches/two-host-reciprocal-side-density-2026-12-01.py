"""Reciprocal native contact incidences for the 28 two-host metric pairs.

An actual positive-Q-density tiling induces nonnegative profile rates at each
root side and matching rates at both ends of each contact. All sides admit
at most two opposing tiles in this angle palette.
"""
import runpy
import sage.all
from sage.all import AA,QQ
from itertools import product, permutations
from collections import defaultdict, Counter
import z3,json
from pathlib import Path

def analyze(spec, detail=False):
    words, lengths, species, after = [],[],[],[]
    for t,group in enumerate(spec):
        base=len(words)
        for k,(a,pair) in enumerate(group):
            words.append(a)
            lengths.append(QQ(pair[0])+QQ(pair[1])*AA(3).sqrt())
            species.append(t)
            after.append(base+(k+1)%len(group))
    stars=[(3,3),(3,3,3,3),(4,4,4),(3,4,5)]
    fits=set(p for star in stars for p in permutations(star,2))
    cone=set(p for star in stars for p in permutations(star,3))|{(None,3,3),(3,3,None)}
    ends=[(i,x,y) for i in range(len(words)) for x,y in [(i,after[i]),(after[i],i)]]
    all_seen=defaultdict(list)
    counts=defaultdict(list)
    attr=defaultdict(list)
    splits=[]
    solver=z3.Solver()
    nvar=0

    def add(i,chain,leftcut,rightcut):
        nonlocal nvar
        root0,root1=i,after[i]
        if (leftcut and words[root0]!=3) or (rightcut and words[root1]!=3):return
        if not leftcut and (words[root0],words[chain[0][1]]) not in fits:return
        if not rightcut and (words[root1],words[chain[-1][2]]) not in fits:return
        if len(chain)==1:
            val=lengths[chain[0][0]]
            good=val>lengths[i] if leftcut or rightcut else val==lengths[i]
        else:
            required=sum(lengths[e] for cut,(e,_,_) in zip((leftcut,rightcut),chain) if not cut)
            maximum=sum(lengths[e] for e,_,_ in chain)
            good=required<lengths[i]<maximum if leftcut or rightcut else lengths[i]==maximum
        if not good:return
        rate=z3.Real('C'+str(nvar));nvar+=1
        solver.add(rate>=0);counts[i].append(rate)
        if len(chain)==2:splits.append(rate)
        attr[(i,0,None if leftcut else words[chain[0][1]])].append(rate)
        attr[(i,1,None if rightcut else words[chain[-1][2]])].append(rate)
        for k,(edge,x,y) in enumerate(chain):
            left=(root0 if not k else -1, -1 if leftcut and not k else x)
            right=(root1 if k==len(chain)-1 else -1, -1 if rightcut and k==len(chain)-1 else y)
            key=(i,edge,tuple(sorted((left,right))))
            all_seen[key].append(rate)
    for i in range(len(words)):
        for edge in ends:
            for a,b in product((False,True),repeat=2):
                add(i,(edge,),a,b)
            if words[edge[2]]!=3:continue
            for other in ends:
                if words[other[1]]!=3:continue
                for a,b in product((False,True),repeat=2):
                    add(i,(edge,other),a,b)
    nP,nQ=z3.Reals('p q')
    solver.add(nP>=0,nQ>0,nP+nQ==1)
    for i in range(len(words)):
        solver.add(sum(counts[i])==(nP,nQ)[species[i]])
    for (i,j,ends2),rates in tuple(all_seen.items()):
        inverse=(j,i,tuple(sorted((y,x) for x,y in ends2)))
        solver.add(sum(rates)==sum(all_seen.get(inverse,())))
    if solver.check()==z3.unsat:return ('side',nvar)
    for i,a in enumerate(words):
        prev=after.index(i)
        transitions=defaultdict(list)
        for x,y in product((3,4,5,None),repeat=2):
            if (x,a,y) not in cone:continue
            v=z3.Real(f't_{i}_{x}_{y}');solver.add(v>=0)
            transitions[0,x].append(v);transitions[1,y].append(v)
        for u in (3,4,5,None):
            solver.add(sum(transitions[0,u])==sum(attr[prev,1,u]),
                       sum(transitions[1,u])==sum(attr[i,0,u]))
    if solver.check()==z3.unsat:return ('corner',nvar)
    vals=z3.Reals('T R B M')
    solver.add(*(v>=0 for v in vals),sum(splits)==vals[0])
    for ang in (3,4,5):
        solver.add(sum((nP,nQ)[t] for t,v in zip(species,words) if v==ang)==sum(s.count(ang)*v for s,v in zip(stars,vals)))
    if solver.check()==z3.unsat:return ('stars',nvar)
    model=solver.model()
    return ('survives',nvar,str(model[nP]),str(model[nQ]))

def source_metrics():
    source=runpy.run_path(str(Path(__file__).with_name("two-host-incommensurate-pentagon.sage")),
                          init_globals=vars(sage.all).copy())
    models={}
    occurrences=[0,0]
    def collect(x, q_angles, p_lengths, q_lengths):
        rows=[]
        for word, ls in (((3,4,3,4,4),p_lengths),(q_angles,q_lengths)):
            rows.append(tuple((a,(str(v[0]),str(v[1]))) for a,v in zip(word,ls)))
        models[tuple(rows)]=str(x)
    for k in (0,1):
        stats=source["generate"](bool(k), collect_metric=collect)
        occurrences[k]=stats["five tiles"]
    assert occurrences==[56,56] and len(models)==28
    return models


def pentagon_omission(x):
    fam=runpy.run_path(str(Path(__file__).with_name("pentagrid_monohedral_family_filter.py")))["FAMILIES"]
    r=AA(3).sqrt()
    p=(3,4,3,4,4)
    ls=(r-x/2,x,1,1,r*x/2)
    for angles,lengths in fam.values():
        for offset,sign in product(range(5),(-1,1)):
            a=[p[(offset+sign*i)%5] for i in range(5)]
            sides=[ls[(offset+sign*i-(sign==-1))%5] for i in range(5)]
            if (all(5*sum(c*v for c,v in zip(row,a))==6*rhs for row,rhs in angles)
                    and all(sum(c*v for c,v in zip(row,sides))==0 for row in lengths)):
                return True
    return False


def main():
    models=source_metrics()
    assert not any(pentagon_omission(QQ(x)) for x in set(models.values()))
    results=[]
    for spec,x in sorted(models.items()):
        status,*_ = analyze(spec)
        results.append({"x":x,"metric":spec,"positive_Q_density_feasible":status=="survives"})
    assert sum(not row["positive_Q_density_feasible"] for row in results)==13
    print(json.dumps(results,indent=2))


if __name__=="__main__":
    main()
