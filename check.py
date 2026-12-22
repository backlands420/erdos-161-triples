"""Standard library only. 1) balance of the five colourings; 2) the counting identity; 3) small-order obstructions."""
import json, random
from itertools import combinations as C
from math import comb
W={w['name']:(w['n'],{tuple(t) for t in w['red']}) for w in json.load(open('colourings.json'))}
def bal(n,H,m):
    M=comb(m,3); return min(min(c,M-c) for K in C(range(n),m) for c in [sum(t in H for t in C(K,3))])
prof={k:{m:bal(n,H,m) for m in range(4,n+1)} for k,(n,H) in W.items()}
for k in prof: print(k,W[k][0],prof[k])
best={n:{m:max(prof[k][m] for k in prof if W[k][0]==n) for m in range(4,n+1)} for n in (10,11)}
assert best[10]=={4:1,5:4,6:9,7:17,8:28,9:42,10:60}
assert best[11]=={4:1,5:3,6:8,7:16,8:26,9:41,10:59,11:82}
print('lower bounds: ok')
# identity, n=11: sum_K (2 dev_K)^2 = c3*165 + c2*P2 + c1*P1 + c0*P0  (all deviations doubled)
def coeff(n,m):
    f=lambda i: comb(n-6+i,m-6+i) if m-6+i>=0 else 0   # m-sets containing two triples that meet in i points
    c0=f(0); c1=f(1)-c0; c2=f(2)-2*c1-c0; c3=f(3)-3*c2-3*c1-c0
    return c3,c2,c1,c0
for m in (5,6,8):
    H={t for t in C(range(11),3) if random.random()<.5}; x=lambda t: 1 if t in H else -1
    lhs=sum(sum(map(x,C(K,3)))**2 for K in C(range(11),m))
    P2=sum(sum(x(tuple(sorted(p+(c,)))) for c in range(11) if c not in p)**2 for p in C(range(11),2))
    P1=sum(sum(x(t) for t in C(range(11),3) if i in t)**2 for i in range(11)); P0=sum(map(x,C(range(11),3)))**2
    c3,c2,c1,c0=coeff(11,m); assert lhs==c3*165+c2*P2+c1*P1+c0*P0
    # degrees of pairs (9), points (45) and total (165) are odd, so P2>=55, P1>=11, P0>=1
    print('m',m,(c3,c2,c1,c0),'least sum',c3*165+c2*55+c1*11+c0,'allowed if every |dev|<=1:',4*comb(11,m))
