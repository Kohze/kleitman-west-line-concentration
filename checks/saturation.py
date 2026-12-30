"""Finite audit of the saturation step. Python 3.10+."""
from collections import Counter
from math import comb
import json

if not __debug__:raise SystemExit("Enable assertions")

def partitions(n,cap):
    if not n:
        yield ()
    for w in range(min(n,cap),0,-1):
        for tail in partitions(n-w,w):
            yield (w,)+tail

def check(w,d,m,stats):
    q=sum(w)
    D=sum(w[m:])
    j=m-1
    t=min(D,m*d-sum(w[:m]))
    Q=sum(comb(x,2) for x in w)
    P=sum(i*x for i,x in enumerate(w))
    # A two-coordinate diagram with sorted heights. Prefix arithmetic
    # applies in all dimensions, whereas the P bound here uses this plane.
    assert 2*Q<=q*(d-1)
    assert P<=m*q+D*D
    lengths=list(w[:m])
    todo=t
    for i,x in enumerate(lengths):
        extra=min(todo,d-x)
        lengths[i]+=extra
        todo-=extra
    assert todo==0
    lengths.extend([1]*(D-t))
    assert sorted(lengths,reverse=True)==lengths and sum(lengths)==q
    deltaQ=sum(comb(x,2) for x in lengths)-Q
    deltaP=sum(i*x for i,x in enumerate(lengths))-P
    assert deltaQ>=w[m-1]*t-comb(D,2)
    assert (q-m*d)==(D-t) or t==D
    assert 2*deltaQ<=(j+2)*(deltaP+deltaQ)-j*abs(deltaQ-deltaP)+(2*j+2)*abs(deltaP)
    axis=comb(q,2)-P
    assert (j+2)*(axis-Q)-j*abs(-axis-Q)==2*(axis-m*Q)
    assert q*(q-m*d)<=2*(axis-m*Q)+2*P
    stats["packings"]+=1
    stats["no_room"]+=int(t==0)
    stats["positive_overflow"]+=int(t<D)
    stats["strictly_partial"]+=int(0<t<D)
    stats["positive_gain"]+=int(deltaQ>0)

if __name__=="__main__":
    stats=Counter()
    for q in range(4,26):
        for w in partitions(q,q):
            if len(w)<=3:continue
            for m in range(3,min(len(w),8)):
                for d in (w[0],w[0]+1,w[0]+3):
                    check(w,d,m,stats)
    print(json.dumps(stats,sort_keys=True,indent=2))
