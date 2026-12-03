"""Sharp marginal-only reversal risk with exact finite certificates."""
from fractions import Fraction as F
from collections import defaultdict
from math import floor


def parse(probabilities, k):
    p=tuple(F(str(x)) for x in probabilities)
    if not p or type(k) is not int or not 1<=k<=len(p) or not all(0<=x<=1 for x in p):
        raise ValueError("need probabilities in [0,1] and 1 <= k <= number of tranches")
    return p


def upper(p, k):
    p=parse(p,k)
    total=sum(p)
    out=F(1)
    for j,x in enumerate(sorted(p,reverse=True)[:k]):
        out=min(out,total/(k-j))
        total-=x
    return out


def bounds(p,k):
    p=parse(p,k)
    return 1-upper(tuple(1-x for x in p),len(p)-k+1),upper(p,k)


def count_round(p):
    ends=[F(0)]
    for x in p:
        ends.append(ends[-1]+x)
    breaks=sorted({F(0),F(1)} | {x-floor(x) for x in ends})
    result=defaultdict(F)
    for lo,hi in zip(breaks,breaks[1:]):
        u=(lo+hi)/2
        bits=tuple(floor(b-u)-floor(a-u) for a,b in zip(ends,ends[1:]))
        result[bits]+=hi-lo
    return dict(result)


def witness(p,k,which="upper"):
    p=parse(p,k)
    if which=="lower":
        return {tuple(1-x for x in pattern):weight for pattern,weight in
                witness(tuple(1-x for x in p),len(p)-k+1).items()}
    if which!="upper":
        raise ValueError("choose upper or lower")
    q=upper(p,k)
    if q in (0,1):
        return count_round(p)
    a=tuple(min(x,q) for x in p)
    inside=count_round(tuple(x/q for x in a))
    outside=count_round(tuple((x-y)/(1-q) for x,y in zip(p,a)))
    return {**{bits:q*w for bits,w in inside.items()},
            **{bits:(1-q)*w for bits,w in outside.items()}}


def independent(p,k):
    p=parse(p,k)
    rows=[F(1)]
    for x in p:
        new=[F(0)]*(len(rows)+1)
        for i,w in enumerate(rows):
            new[i]+=w*(1-x)
            new[i+1]+=w*x
        rows=new
    return sum(rows[k:])


if __name__=="__main__":
    p=("0.02","0.04","0.08","0.12")
    for k in range(1,len(p)+1):
        l,u=bounds(p,k)
        print(f"P(S >= {k}): [{float(l):.4%}, {float(u):.4%}], independent {float(independent(p,k)):.4%}")
    print("Upper witness for two or more reversals:")
    for bits,w in sorted(witness(p,2).items()):
        print("".join(map(str,bits)),str(w))
