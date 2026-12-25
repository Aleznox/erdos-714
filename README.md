# Erdős #714 — ex(18; K_{7,7}) = 132 (given cited m'(7)=18)

One small, fully re-checkable claim. ex(n;K_{r,r}) is the maximum number
of edges in an n-vertex graph with no (not necessarily induced) K_{r,r}.

Published context (24 Dec 2026, submission i2q9oj, VERIFIED):
ex(10;K_{3,3})=30, ex(12;K_{4,4})=49, ex(14;K_{5,5})=73, and
100 <= ex(16;K_{6,6}) <= 101. The r=6 case remains open; this package
does not settle it (see note below). Instead it extends the same
n=2r+4 table one step, to r=7.

## Claim

ex(18; K_{7,7}) = 132, conditional on the cited exact value
m'(7) = 18, i.e. ex(17; K_{7,7}) = 118 (submission 275juv, 23 Dec 2026;
its reviewer confirmed r <= 6 and did not rerun r=7, so we declare the
dependence explicitly). Unconditionally, ex(18;K_{7,7}) >= 132.

## Proof

Let H be the complement of G. G contains K_{7,7} iff two disjoint
7-sets have no H-edge between them.

Lower bound: the explicit H on vertices 0..17 with 21 edges
(3-17, 6-14, 14-17, 3-5, 2-9, 5-8, 2-8, 8-11, 1-11, 1-10, 10-16,
2-10, 6-9, 9-13, 1-14, 4-7, 7-13, 4-16, 7-11, 3-13, 4-17)
has no such pair, so its complement G has C(18,2)-21 = 132 edges and
is K_{7,7}-free. Every H-edge is critical: deleting any one creates
a K_{7,7} in G.

Upper bound (averaging, as in i2q9oj): if H on 18 vertices is valid
with m edges, each H-v is valid on 17 vertices, so e(H-v) >= m'(7)=18.
Summing, 16m >= 18*18 = 324, m >= 21 (since 324/16 = 20.25), hence
ex(18;K_{7,7}) <= 153-21 = 132.

## Verification

`python3 verify_erdos714.py` (standard library, seconds): checks all
disjoint 7+7 pairs directly from the definition, negative controls
(empty / single-edge H rejected), criticality of all 21 edges, and
the averaging arithmetic. Ends PASS/FAIL. The witness was found by
simulated annealing on H; how it was found is irrelevant to checking it.

## Scope / novelty

Finite case only; nothing about the asymptotic question in #714, and
ex(16;K_{6,6}) in {100,101} is not settled here. No value for
ex(18;K_{7,7}) was located on the problem page, in the December 2026
submissions, or in web search on 25 December 2026; no claim of
absolute bibliographic novelty. Exactness rests on cited m'(7)=18.

## Disclosure

Prepared with AI assistance (Mega, Muse Spark 1.3 by Meta), directed
and approved by Aleznox. MIT license.
