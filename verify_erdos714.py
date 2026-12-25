#!/usr/bin/env python3
"""Verify ex(18;K_{7,7}) >= 132 witness (complement H with 21 edges).

G = complement of H on 18 vertices has 153-21 = 132 edges.
G contains K_{7,7} iff two disjoint 7-sets have no H-edge between them.
We check all such pairs directly, plus controls.
Exactness (=132) additionally uses averaging + cited m'(7)=18
(ex(17;K_{7,7})=118, submission 275juv): if H' on 18 vertices were
valid with m edges, deleting each vertex gives 17-vertex valid graphs
with >=18 edges, so 16m >= 18*18, m >= 21 (20.25), ex <= 132.
That cited input is NOT re-proved here.
"""
import itertools, sys

H = [(3,17),(6,14),(14,17),(3,5),(2,9),(5,8),(2,8),(8,11),(1,11),(1,10),
     (10,16),(2,10),(6,9),(9,13),(1,14),(4,7),(7,13),(4,16),(7,11),(3,13),(4,17)]
N, R = 18, 7

def bad_pairs(edges):
    adj=[set() for _ in range(N)]
    for a,b in edges: adj[a].add(b); adj[b].add(a)
    bad=0
    for A in itertools.combinations(range(N),R):
        ext=set().union(*[adj[a] for a in A])-set(A)
        rest=[v for v in range(N) if v not in A and v not in ext]
        if len(rest)>=R:
            bad+=len(list(itertools.combinations(rest,R)))
    return bad

def main():
    assert len(H)==21 and len(set(H))==21
    assert all(0<=a<b<N for a,b in H)
    g_edges=N*(N-1)//2-len(H)
    print(f"H edges={len(H)}  G edges={g_edges}")
    assert g_edges==132
    bad=bad_pairs(H)
    print(f"disjoint 7+7 pairs with no H-edge between: {bad}")
    assert bad==0, "witness contains K_{7,7} in complement"
    # negative controls: empty H and single-edge H must be rejected
    assert bad_pairs([])>0
    assert bad_pairs([(0,1)])>0
    # sensitivity: report how many H-edges are critical
    crit=sum(1 for i in range(len(H)) if bad_pairs(H[:i]+H[i+1:])>0)
    print(f"critical H-edges (removal creates K7,7): {crit}/{len(H)}")
    # averaging arithmetic
    import math
    assert math.ceil(18*18/16)==21
    print("averaging: m >= ceil(18*18/16) = 21 given cited m'(7)=18, so ex <= 132")
    print("PASS: ex(18;K_{7,7}) >= 132 unconditionally; =132 given cited m'(7)=18")
    return 0

if __name__=="__main__":
    sys.exit(main())
