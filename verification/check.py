from itertools import product
from math import isqrt
from random import Random

def prime(p):
    return p>1 and all(p%k for k in range(2,isqrt(p)+1))

def extend(n,w,k):
    if not k:
        yield w
        return
    for a in range(2*n):
        if w and a == (w[-1]^1):
            continue
        yield from extend(n,w+(a,),k-1)

def inv(w):
    return tuple(a^1 for a in reversed(w))

def multiply(u,v):
    # Literal free reduction, independent of the prefix/suffix verification.
    out=list(u)
    for a in v:
        if out and a==(out[-1]^1):
            out.pop()
        else:
            out.append(a)
    return tuple(out)

def test(n,r,seed):
    q=2*n-1
    p=next(p for p in range(4*q**r+1,8*q**r) if prime(p))
    W=[v for v in extend(n,(0,),r-1) if v[-1]==0]
    assert q**(r-3)<=len(W)<=q**(r-1)
    rng=Random(seed)
    for _ in range(100):
        cs=[rng.randrange(p) for i in range(r)]
        v_by_h={}
        for v in W:
            x=sum(c*(a+1) for c,a in zip(cs,v))%p
            if x: v_by_h[x]=v
        if 2*len(v_by_h)>=len(W): break
    else:
        raise AssertionError('diagnostic labels not found')
    E=[]
    for w in extend(n,(0,),r+2):
        E.append(w[1:])
        if len(E)==p: break
    assert len(E)==p
    D=[A+B+E[x*y%p] for (x,A),(y,B) in product(v_by_h.items(),repeat=2)]
    assert len(set(D))==len(v_by_h)**2
    assert all(len(w)==3*r+2 and multiply((),w)==w for w in D)
    seen=set()
    counts=set()
    for X in D:
        IX=inv(X)
        for Y in D:
            if X==Y: continue
            z=multiply(IX,Y)
            assert z and len(z)<=6*r+4 and z not in seen
            seen.add(z)
            counts.add((6*r+4-len(z))//2)
    print(f'F_{n}, r={r}: {len(D)} words; {len(seen)} distinct ordered differences; depths {sorted(counts)}')
    return len(seen),max(counts,default=0)>r

total=0
deep=False
for n,r in ((2,3),(2,4),(2,5),(3,4),(4,3)):
    k,d=test(n,r,3471+n*r)
    total+=k
    deep|=d
assert deep
print(f'{total:,} ordered differences checked in total')
