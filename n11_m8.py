"""No 2-colouring of the triples of 11 points has 27..29 red triples in every 8-set.
By the identity in RESEARCH.md (and swapping colours) the red count e, point degrees d_i, pair degrees l_ij are:
 e=82, all l in {4,5} except at most two pairs with l in {3,6}, d_i in {22,23}; or
 e=82, all l in {4,5}, one point with d in {21,24}, others {22,23}; or
 e=81, all l in {4,5}, all d in {22,23}.
For the complement {i,j,k} of an 8-set: red(8-set) = e - (d_i+d_j+d_k) + (l_ij+l_ik+l_jk) - x_ijk.
Each case is a SAT instance. usage: python n11_m8.py part parts [solver]"""
import sys, time
from itertools import combinations as C, permutations, product
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
n=11; PAIRS=list(C(range(n),2)); TR=list(C(range(n),3))
def cases():
    base=[(82,[23]*4+[22]*7),(82,[24]+[23]*2+[22]*8),(82,[21]+[23]*5+[22]*5),(81,[23]+[22]*10)]
    for e,d in base:
        assert sum(d)==3*e
        yield e,d,{}
    e,d=base[0]                        # up to two bad pairs; orbits under Sym(4) x Sym(7)
    def key(b):
        best=None
        pts=sorted({i for p in b for i in p}); A=[i for i in pts if i<4]; B=[i for i in pts if i>=4]
        for pa in permutations(range(len(A))):
            for pb in permutations(range(len(B))):
                m={v:pa[i] for i,v in enumerate(A)}; m.update({v:4+pb[i] for i,v in enumerate(B)})
                k=tuple(sorted((tuple(sorted((m[p[0]],m[p[1]]))),v) for p,v in b.items()))
                if best is None or k<best: best=k
        return best
    seen=set()
    for r in (1,2):
        for ps in C(PAIRS,r):
            for vs in product((3,6),repeat=r):
                k=key(dict(zip(ps,vs)))
                if k not in seen: seen.add(k); yield e,d,dict(k)
def solve(e,d,bad,name,split):
    X={t:i+1 for i,t in enumerate(TR)}; G={p:166+i for i,p in enumerate(PAIRS)}; top=220; cl=[]
    for i in range(n):                 # sum_j l_ij = 2 d_i
        fixed=sum(bad[p] for p in bad if i in p); v=[G[p] for p in PAIRS if i in p and p not in bad]
        k=2*d[i]-fixed-4*len(v)
        if not 0<=k<=len(v): return False
        c=CardEnc.equals(v,k,top_id=top,encoding=EncType.seqcounter); top=max(top,c.nv); cl+=c.clauses
    for p in PAIRS:
        v=[X[tuple(sorted(p+(c,)))] for c in range(n) if c not in p]
        if p in bad:
            k=bad[p]; cl+=[[-x for x in c] for c in C(v,k+1)]+[list(c) for c in C(v,10-k)]
        else:
            cl+=[[-x for x in c] for c in C(v,6)]+[list(c) for c in C(v,6)]
            cl+=[[-x for x in c]+[G[p]] for c in C(v,5)]+[list(c)+[-G[p]] for c in C(v,5)]
    for t in TR:
        P=list(C(t,2)); free=[p for p in P if p not in bad]
        for s in product((0,1),repeat=len(free)):
            lam=sum(bad[p] for p in P if p in bad)+sum(4+q for q in s)
            for x in (0,1):
                if not 27<=e-sum(d[i] for i in t)+lam-x<=29:
                    cl.append([(-G[p] if q else G[p]) for p,q in zip(free,s)]+[-X[t] if x else X[t]])
    # points with d=22 in no bad pair are interchangeable: order them by their l-pattern to points 0..3
    U=[i for i in range(n) if d[i]==22 and all(i not in p for p in bad) and i>=4]
    for a,b in zip(U,U[1:]):
        for u in product((0,1),repeat=4):
            for w in product((0,1),repeat=4):
                if u<w: cl.append([(-G[(h,a)] if u[h] else G[(h,a)]) for h in range(4)]+[(-G[(h,b)] if w[h] else G[(h,b)]) for h in range(4)])
    sp=[p for p in PAIRS if d[p[0]]!=22 and d[p[1]]!=22 and p not in bad][:split]
    S=Solver(name=name,bootstrap_with=cl); ok=False
    for s in product((0,1),repeat=len(sp)):
        if S.solve(assumptions=[G[p] if q else -G[p] for p,q in zip(sp,s)]): ok=True; break
    S.delete(); return ok
if __name__=='__main__':
    r,k=int(sys.argv[1]),int(sys.argv[2]); name=sys.argv[3] if len(sys.argv)>3 else 'cadical153'
    L=list(cases()); print('cases',len(L),flush=True)
    for i,(e,d,b) in enumerate(L):
        if i%k!=r: continue
        t=time.time(); print(i,e,d,b,'SAT' if solve(e,d,b,name,6) else 'UNSAT',round(time.time()-t,1),flush=True)
