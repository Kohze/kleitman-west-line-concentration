"""Finite checks for the boundary modulus and the prefix comparison."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import comb
from pathlib import Path
import csv, json

if not __debug__:
    raise SystemExit("Enable assertions")


def modulus(root):
    graphs={}
    with (root/"maxima_through_13.csv").open(encoding="ascii") as f:
        for w,j,x,e in list(csv.reader(f))[1:]:
            w,j,x,e=map(int,(w,j,x,e))
            if j<2:
                continue
            row=graphs.setdefault((w,j),[])
            assert len(row)==x
            row.append(e)
    pairs=equal=0
    for (w,j),v in graphs.items():
        U=comb(w-1,j-1)
        n=comb(w,j)
        D=j*(w-j)
        assert len(v)==n+1
        b=[D*x-2*a for x,a in enumerate(v)]
        for t in range(n+1):
            for s in range(t):
                z=t-s
                lo=(z//U)*(j-1)*(w-j)*U
                assert lo<=2*v[z]<=2*(v[t]-v[s])<=2*D*z-2*v[z]
                bound=(w-j)*z+(j-1)*(w-j)*(z%U)
                assert abs(b[t]-b[s])<=bound
                equal+=int(abs(b[t]-b[s])==bound)
                pairs+=1
    return dict(graphs=len(graphs),pairs=pairs,sharpRemainderEqualities=equal)


def score(k,r,Y):
    counts=Counter(x[:i]+x[i+1:] for x in Y for i in range(r))
    return sum(d*(d-1)//2 for d in counts.values())+(k-r+1)*sum(x[-2]<=k for x in Y)


def diagrams():
    checks=truncated=incidences=0
    for r in range(4,9):
        for j in range(2,r-1):
            A=r-j-1
            k=r+2
            c0=2*(k+1-r)+j*(k-A-j)
            prefixes=list(combinations_with_replacement(range(3),A))
            cells={}
            for v in prefixes:
                for z in range(3):
                    x=tuple(i+t+1 for i,t in enumerate(v))
                    y=k+1+z
                    cells[v,z]=[x+M+(y,) for M in combinations(range(x[-1]+1,y),j)]
            # Generate principal ideals and two branches in the product order.
            for u in prefixes:
                for z in range(3):
                    for mode in range(2):
                        H=[(v,l) for v,l in cells if
                           (l<=z and all(i<=a for i,a in zip(v,u))) or
                           (mode and sum(v)+l<=2)]
                        for omit in (0,1,2):
                            Y=[]
                            volume=est=0
                            for v,l in H:
                                if v in prefixes[:omit]:
                                    continue
                                Y.extend(cells[v,l])
                                vol=comb(k-A+l-v[-1],j)
                                volume+=vol
                                est+=((j+2)*(v[-1]+l)+2*sum(v[:-1]))*vol
                            assert volume==len(Y)
                            diff=est-(2*score(k,r,Y)-c0*volume)
                            if omit:
                                assert 0<=diff<=2*r*(A+2)*volume
                                truncated+=1
                            else:
                                assert diff==0
                                checks+=1
                            incidences+=volume
    return dict(whole=checks,discarded=truncated,exteriorWords=incidences)


if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]/"evidence"
    report=dict(modulus=modulus(root),diagrams=diagrams())
    dest=root/"line-comparisons.json"
    if dest.exists():
        assert json.loads(dest.read_bytes())==report
    else:
        dest.write_text(json.dumps(report,indent=2)+"\n",encoding="ascii")
    print(report)
