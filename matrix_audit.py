"""Phase 9. Independent full-matrix pressure audit, Python 3.10+, stdlib only."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from collections import defaultdict
import json

def check(x):
    if not x: raise ValueError("certificate rejected")

def graph(row,off):
    k=row["k"]
    edges=defaultdict(list)
    for bit in row["active_bits"]:
        if off and bit==3: continue
        q=bit>>k
        j=bit%(2**k)
        a=q>>(k-1)
        v=j%2
        par=sum(int(c) for c in bin(j//2)[2:])%2
        t=((2*q)^j)%(2**k)
        t=t^a^(par*v)
        edges[q].append((j,t,98 if a==v else 109))
    reach={0}
    while True:
        more={t for q in reach for _,t,_ in edges[q]}-reach
        if not more: break
        reach.update(more)
    return {q:edges[q] for q in reach}

def weight(m,s,upper):
    # Precompute successive roots r^(1/2^j), then multiply selected factors.
    check(s>0 and s.denominator.bit_count()==1)
    p=1<<256
    x=(m*p+199*upper)//200
    a=p
    for j in range(s.denominator.bit_length()-1,-1,-1):
        b=s.numerator>>j
        for _ in range(b if 1<<j==s.denominator else b%2):
            a=(a*x+(p-1)*upper)//p
        x=isqrt(x*p)+upper
    return Q(a,p)

def first_bad_pivot(g,s,upper):
    w={m:weight(m,s,upper) for m in (98,109)}
    # Exact Schur complements of I-M. Keep all reachable vertices,
    # even the root and separate copies with duplicate rows.
    rows={i:defaultdict(Q,{i:Q(1)}) for i in g}
    for q in g:
        for _,t,m in g[q]: rows[q][t]-=w[m]
    order=sorted(rows,key=lambda q:(q<18,q==38,q))
    for q in order:
        old=rows.pop(q)
        pivot=old.pop(q)
        if pivot<=0: return q
        for line in rows.values():
            a=line.pop(q,None)
            if a:
                for j,b in old.items(): line[j]-=a*b/pivot
    return None

def verify(r):
    t=Q(r['target'])
    k=r['k']
    bits=r['active_bits']
    check(len(bits)==r['active_count']==len(set(bits)) and all(0<=i<4**k for i in bits))
    check(r['switch_bit']==3 and r['off_dimension']==1)
    check(graph(r,True)=={0:[(0,0,98)]})
    g=graph(r,False)
    check((3,2,109) in g[0])
    # Two first returns at 2, carrying exactly Rz and Rx under the old rotations.
    for axis in (0,3):
        todo=[(2,False)]
        seen=set()
        found=False
        while todo:
            q,used=todo.pop()
            if (q,used) in seen: continue
            seen.add((q,used))
            for j,v,_ in g[q]:
                if j in (0,3) and (j!=axis or used): continue
                now=used or j==axis
                if v==2: found|=now
                else: todo.append((v,now))
        check(found)
    # All non-root reachable states can reach 2, from which they were reached.
    rev={2}
    while True:
        extra={q for q in g if any(v in rev for _,v,_ in g[q])}-rev
        if not extra: break
        rev.update(extra)
    check(rev==set(g) and not any(v==0 for q in g if q for _,v,_ in g[q]))
    lo,hi=map(Q,r['pressure'])
    check(0<lo<hi)
    check(first_bad_pivot(g,lo,0)!=None and first_bad_pivot(g,hi,1)==None)
    d=r['ambient']
    check(d in (2,3) and 1<=t<=d)
    a,b=[max(1,min(d,x)) for x in (lo,hi)]
    check([a,b]==list(map(Q,r['dimension'])))
    check(max(abs(a-t),abs(b-t))==Q(r['error_bound'])<=Q(r['tolerance']))
    return len(g)

if __name__=="__main__":
    for path in ['gates8.json','fine8.json']:
        for r in json.loads(Path(__file__).with_name(path).read_text()):
            print(r['target'], r['ambient'], verify(r), 'PASS')
    for bad in [dict(pressure=['1','2']),dict(active_bits=[0,3],active_count=2),
                dict(error_bound='0'),dict(switch_bit=4),dict(target='1')]:
        try: verify(dict(r,**bad))
        except ValueError: continue
        raise RuntimeError('control escaped')
    print('PASS 5 negative controls')
