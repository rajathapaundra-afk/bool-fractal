"""Independent replay of sparse gates, without reading generator digits or polynomials."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from collections import defaultdict
import sys,json

def require(test):
    if not test: raise ValueError('certificate failed')

def weight(m,t,p,up):
    # Exponent recursion from the least significant decimal-free binary digit.
    S=1<<p
    def mul(a,b): return (a*b+up*(S-1))//S
    x=(S*m+199*up)//200
    def rec(t):
        if not t: return S
        if t>=1: return mul(x,rec(t-1))
        a=rec(2*t)*S
        return isqrt(a-1)+1 if up else isqrt(a)
    require(t>0 and t.denominator.bit_count()==1)
    return F(rec(t),S)

def graph(k,bits):
    edges=defaultdict(dict)
    for bit in bits:
        require(0<=bit<4**k)
        q,j=divmod(bit,2**k)
        a,*b=map(int,format(q,'0%db'%k))
        *u,v=map(int,format(j,'0%db'%k))
        target=0
        for l,r in zip(b,u):
            target=target*2+int(l!=r)
        target=target*2+(a+v+sum(u)*v)%2
        require(j not in edges[q])
        edges[q][j]=(target,98 if a==v else 109)
    return edges

def reachable(g,start):
    nodes={start}
    todo=[start]
    while todo:
        for t,_ in g[todo.pop()].values():
            if t not in nodes:
                nodes.add(t)
                todo.append(t)
    return nodes

def verify(r):
    k=r['k']
    bits=r['active_bits']
    require(len(bits)==r['active_count'] and r['switch_bit']==3 and r['off_dimension']==1)
    off=graph(k,[b for b in bits if b!=3])
    require(reachable(off,0)=={0} and off[0]=={0:(0,98)})
    g=graph(k,bits)
    require(g[0]=={0:(0,98),3:(2,109)})
    nodes=reachable(g,2)
    require(0 not in nodes and all(2 in reachable(g,q) for q in nodes))
    # A first return with one Rz, and another with just one Rx.
    require(g[2][0][0]==4 and g[4][10][0]==2)
    todo=[(2,0)]
    seen=set()
    axis=False
    while todo:
        q,x=todo.pop()
        if (q,x) in seen: continue
        seen.add((q,x))
        for j,(t,_) in g[q].items():
            if not j or (x and j==3): continue
            y=x+int(j==3)
            if t==2: axis |= y==1
            else: todo.append((t,y))
    require(axis)
    lo,hi=map(F,r['pressure'])
    require(0<lo<hi)
    for up,t in enumerate((lo,hi)):
        w={m:weight(m,t,192+2*t.denominator.bit_length(),up) for m in (98,109)}
        # Positive test vector. Fill unknown rows backwards along the DAG.
        h={q:F(1) for q in nodes if q<=16}
        def row(q): return sum(w[m]*h[z] for z,m in g[q].values())
        while len(h)<len(nodes):
            new={q:row(q) for q in nodes-h.keys() if all(z in h for z,m in g[q].values())}
            require(bool(new))
            h.update(new)
        require(min(h.values())>0)
        slack=[(h[q]-row(q))*(1 if up else -1) for q in nodes]
        require(min(slack)>=0 and max(slack)>0)
    d=r['ambient']
    require(d in (2,3))
    a,b=[min(F(d),max(F(1),v)) for v in (lo,hi)]
    require([a,b]==list(map(F,r['dimension'])))
    t=F(r['target'])
    require(1<=t<=d and max(abs(a-t),abs(b-t))==F(r['error_bound'])<=F(r['tolerance']))

if __name__=='__main__':
    for path in sys.argv[1:] or ['gates8.json','fine8.json']:
        rows=json.loads(Path(path).read_text(encoding='utf8'))
        require(bool(rows))
        for r in rows: verify(r)
        print('PASS',path,len(rows))
