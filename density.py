"""Construct sparse BFk gates and certify the dimension from the actual active bits.
Python 3.10+ standard library. Run with --help or --demo.
"""
from fractions import Fraction as F
from math import isqrt
from collections import Counter, defaultdict
import argparse
import json
from pathlib import Path

def check(test, msg):
    if not test:
        raise ValueError(msg)

def ceildiv(a,b):
    return -(-a//b)

def power(m,t,p):
    """Outward bounds for (m/200)^t on integer scale P=2^p, t dyadic."""
    check(t>=0 and t.denominator.bit_count()==1,'dyadic exponent required')
    P=1<<p
    lo,hi=m*P//200,ceildiv(m*P,200)
    a=b=P
    n=t.numerator
    for i in range(t.denominator.bit_length()-1,-1,-1):
        for _ in range(n>>i):
            a,b=a*lo//P,ceildiv(b*hi,P)
        n%=1<<i
        lo,hi=isqrt(lo*P),isqrt(hi*P)+1
    return a,b

def generate(t,n):
    # Round down to a dyadic exponent and then a dyadic base.
    check(1<=t<=3 and n>=3,'expected 1 <= target <= 3 and n >= 3')
    p=4*n+64
    Q=1<<(n+6)
    while True:
        lower,upper=power(98,F(int(t*Q),Q),p)
        base=(Q<<p)//upper
        if (base+2)*lower>=Q<<p:
            break
        p*=2
    check(2*Q<base<9*Q,'base')
    digits=[]
    rem=den=1
    for _ in range(n):
        den*=Q
        a,rem=divmod(rem*base,den)
        digits.append(a)
    # Root copies and spine are indexed by half the state number.
    k=2+(max(20,n+9)-1).bit_length()
    m=1<<k
    spine=[i for i in range(9,n+9) if i!=19][:n-1][::-1]
    bits=[0,3] # root self-loop and the only entrance to the programmed component
    def ordinary(i,w):
        q=2*i
        bits.append(m*q+2*(q^w))
    for depth,degree in enumerate(digits):
        for i in (range(1,9) if not depth else [spine[depth-1]]):
            for w in range(1,degree+1):
                ordinary(i,w)
            if depth<n-1:
                ordinary(i,spine[depth])
    bits.append(18*m+3)
    ordinary(19,1)
    return k,sorted(bits)

def read_gate(k,bits):
    """Decode by the BFk rule. No generator digits or spine indices as inputs."""
    m=1<<k
    check(len(bits)==len(set(bits)),'duplicate gate bit')
    edges=defaultdict(list)
    for bit in bits:
        check(0<=bit<m*m,'out of range')
        q,j=divmod(bit,m)
        b=q%(m//2)
        a=int(q>=m//2)
        u,v=divmod(j,2)
        t=2*(b^u)+(a^v^(v&(u.bit_count()%2)))
        edges[q].append((t,a^v,j))
    check(sorted(edges[0])==[(0,0,0),(2,1,3)],'root entrance')
    check(all(t!=0 for q in edges if q for t,w,j in edges[q]),'return to root')
    roots=set(range(2,18,2))
    # Collapse states with identical weighted outgoing rows.
    def row(q):
        return sorted((t,w) for t,w,_ in edges[q])
    check(all(row(q)==row(2) for q in roots),'unequal root rows')
    check((4,0,0) in edges[2] and (2,0,10) in edges[4],'missing Z rotation')
    # Enumerate returns to any root copy. Each path must end, no inner cycles.
    todo=[(2,0,0,frozenset(),0,0)]
    terms=Counter()
    axis=False
    while todo:
        q,n,h,seen,rx,rz=todo.pop()
        check(q not in seen and edges[q],'cycle or dead end')
        for t,w,j in edges[q]:
            x,z=rx+(j==3),rz+(j==0)
            if t in roots:
                terms[n+1,h+w]+=1
                if t==2 and x==1 and z==0:
                    axis=True
            else:
                todo.append((t,n+1,h+w,seen|{q},x,z))
    check(axis,'missing X rotation')
    return terms

def sign(terms,t,p):
    P=1<<p
    x,X=power(98,t,p)
    y,Y=power(109,t,p)
    a=b=0
    for (length,h),cnt in terms.items():
        shift=p*(length-1)
        a+=cnt*(x**(length-h)*y**h>>shift)
        b+=cnt*ceildiv(X**(length-h)*Y**h,1<<shift)
    return 1 if a>P else -1 if b<P else 0

def bracket(terms,n):
    lo,hi=F(0),F(4)
    p=4*n+64
    check(sign(terms,lo,p)==1 and sign(terms,hi,p)==-1,'initial pressure bracket')
    for _ in range(n+18):
        mid=(lo+hi)/2
        s=sign(terms,mid,p)
        if s==0:
            # Keep a certified surrounding interval even at an exact midpoint.
            a,b=(lo+mid)/2,(mid+hi)/2
            check(sign(terms,a,p)==1 and sign(terms,b,p)==-1,'increase precision')
            lo,hi=a,b
        elif s>0:
            lo=mid
        else:
            hi=mid
    return lo,hi

def certificate(target,eps,d):
    t=F(target)
    check(d in (2,3) and 1<=t<=d and eps>0,'target outside space or tolerance invalid')
    n=3
    while F(5,1<<n)>eps:
        n+=1
    k,bits=generate(t,n)
    terms=read_gate(k,bits)
    lo,hi=bracket(terms,n)
    a,b=(min(F(d),max(F(1),v)) for v in (lo,hi))
    error=max(abs(a-t),abs(b-t))
    check(error<=eps,'failed target')
    return dict(target=str(target),ambient=d,tolerance=str(eps),k=k,n=n,
                switch_bit=3,off_dimension=1,active_count=len(bits),active_bits=bits,pressure=[str(lo),str(hi)],
                dimension=[str(a),str(b)],error_bound=str(error))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target',nargs='?')
    parser.add_argument('--epsilon',default='1e-9')
    parser.add_argument('--ambient',type=int,default=3)
    parser.add_argument('--demo',action='store_true')
    parser.add_argument('--out',type=Path)
    args=parser.parse_args()
    if args.demo:
        cases=[(2,'1'),(2,'1.414213562373095'),(2,'1.618033988749895'),
               (2,'1.879395560650134'),(2,'2'),(3,'2'),(3,'2.5'),
               (3,'2.718281828459045'),(3,'2.999999999'),(3,'3')]
    else:
        if not args.target: parser.error('provide a decimal target or --demo')
        cases=[(args.ambient,args.target)]
    records=[certificate(t,F(args.epsilon),d) for d,t in cases]
    if args.out:
        args.out.write_text(json.dumps(records,indent=2)+'\n',encoding='utf8')
        for r in records:
            print(r['target'],r['k'],r['n'],r['active_count'],float(F(r['error_bound'])))
    else:
        print(json.dumps(records,indent=2))

if __name__=='__main__': main()
