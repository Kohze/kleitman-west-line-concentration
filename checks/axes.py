"""Check the two saturation moves, including nonplanar low prefixes.
All tuples here are normalized. There is no optimality test."""
from collections import Counter
import json

if not __debug__:
    raise SystemExit("Enable assertions.")
stats=Counter()

def move(x,i,d):
    y=x[:i]+(x[i]+d,)+x[i+1:]
    if y[i]>=0 and all(a<=b for a,b in zip(y,y[1:-1])):
        return y

def neighbors(x,d):
    for i in range(len(x)):
        y=move(x,i,d)
        if y is not None:
            yield y

def down(F):
    return all(y in F for x in F for y in neighbors(x,-1))

def diagrams(A,limit):
    level={frozenset({(0,)*(A+1)})}
    for size in range(1,limit):
        nxt=set()
        for F in level:
            candidates={y for x in F for y in neighbors(x,1)}
            for y in candidates-F:
                if all(z in F for z in neighbors(y,-1)):
                    nxt.add(F|{y})
        level=nxt
        yield from sorted(level,key=lambda F:sorted(F))

def test(F):
    stats["diagrams"]+=1
    assert down(F)
    heights=Counter(x[:-1] for x in F)
    order=sorted(heights,key=lambda x:(-heights[x],x))
    w=[heights[p] for p in order]
    for m in range(2,min(len(w),6)):
        if w[m-1]==w[m]:continue
        lead=order[:m]
        short=sorted((x for x in F if x[:-1] not in lead),reverse=True)
        for d in (w[0],w[0]+1,w[0]+3):
            add=[p+(z,) for p in lead for z in range(heights[p],d)]
            t=min(len(short),len(add))
            if t==0:continue
            for strict in (False,True):
                if strict:
                    if t!=len(add) or w[m]-t<(w[m+1] if m+1<len(w) else 0):
                        continue
                    drop=[order[m]+(w[m]-1-i,) for i in range(t)]
                else:
                    drop=short[:t]
                G=(F-set(drop))|set(add[:t])
                assert len(G)==len(F) and len(G-F)==t
                assert down(G) and all(x[-1]<d for x in G)
                delta=sum(x[-1] for x in G)-sum(x[-1] for x in F)
                assert delta>=(w[m-1]-w[m]+1)*t
                if strict:
                    assert max(sum(x[:-1]) for x in drop+add[:t])<=m
                stats["last_line" if strict else "maximal_order"]+=1
                stats["nonplanar"]+=int(any(sum(x[:-2]) for x in F))
                stats["transferred"]+=t

if __name__=="__main__":
    for A in range(1,4):
        for F in diagrams(A,12):
            test(F)
    print(json.dumps(stats,sort_keys=True,indent=2))
