# Erdős #161, t = 3: exact threshold functions for 7 to 11 points

Status: PARTIAL (finite values only; the question about the jump at alpha = 0 for triples is not addressed). Signed: backlands420.

F(n, alpha) = least m such that the triples of n points can be 2-coloured so that every X with |X| >= m has at least alpha·C(|X|,3) triples of each colour. Here 0 < alpha < 1/2; m = n+1 is allowed (vacuous).

## Result
For 7 <= n <= 10 the function does not depend on n, except for the vacuous end:

| alpha | (0, 1/4] | (1/4, 2/5] | (2/5, 9/20] | (9/20, 17/35] | (17/35, 1/2) |
|---|---|---|---|---|---|
| F(n, alpha), 7 <= n <= 10 | 4 | 5 | 6 | 7 | 8 |

For n = 11:

| alpha up to | 1/4 | 3/10 | 2/5 | 16/35 | 13/28 | 41/84 | 59/120 | 82/165 | below 1/2 |
|---|---|---|---|---|---|---|---|---|---|
| F(11, alpha) | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |

(each value holds from the previous bound, excluded, to the one shown, included).

## Reduction
m <= 3 is impossible, since one triple has one colour. Let a(n,m) be the largest a for which some colouring has at least a triples of each colour in every m-set. If every m-set has colour density at least alpha, so has every larger set, by averaging. Hence F(n, alpha) = min{m : a(n,m) >= alpha·C(m,3)}, and a(n,m)/C(m,3) is nondecreasing in m and nonincreasing in n.

| m | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|
| a(n,m), max(m,7) <= n <= 10 | 1 | 4 | 9 | 17 | 28 | 42 | 60 | |
| a(11,m) | 1 | 3 | 8 | 16 | 26 | 41 | 59 | 82 |

## Existence
`colourings.json` has five colourings (red triples). A and B (10 points) give the first row, also for n = 7, 8, 9 by restriction. C, D, E (11 points) give the second. `check.py` counts every m-set.

## Impossibility, 7 to 10 points
It is enough to take n = 7. Write e, d_i, l_ij for the numbers of red triples in all, through i, through i and j.
- m = 4, a = 2: every 4-set would have exactly 2 red. The 4-set/triple inclusion matrix on 7 points is invertible (Gottlieb), so every triple would have weight 1/2.
- m = 5, a = 5: e - d_i - d_j + l_ij = 5 for all i, j. Summing over j gives 3e - 3d_i = 30, so d is constant, 3e = 7d and d = 15/2.
- m = 6, a = 10: e - d_i = 10, so d is constant and again d = 15/2.
- m = 7: 35 is odd. For m = 8, 9, 10 the value is C(m,3)/2.

## Impossibility, 11 points
Give red +1 and blue -1. Let S_K, P_ij, P_i, P be the sums over the triples inside K, through i and j, through i, and all. Counting m-sets that contain two given triples gives

  sum over |K| = m of S_K^2 = c3·165 + c2·sum P_ij^2 + c1·sum P_i^2 + c0·P^2,

with (c3,c2,c1,c0) = (10,5,1,0) for m = 5, (10,10,5,1) for m = 6, (1,5,10,10) for m = 8. The sums P_ij, P_i, P have 9, 45 and 165 terms, all odd, so each square is at least 1.
- m = 5, a = 4 would need |S_K| <= 2, so a left side of at most 4·462 = 1848. The right side is at least 1650 + 275 + 11 = 1936.
- m = 6, a = 9: again at most 1848, against at least 1650 + 550 + 55 + 1 = 2256.
- m = 8, a = 27: at most 4·165 = 660, against at least 560. The slack of 100 leaves few cases. Up to swapping colours: e = 82 with all l_ij in {4,5} but at most two in {3,6} and all d_i in {22,23}; e = 82 with one d_i in {21,24}, other d_i in {22,23} and all l_ij in {4,5}; e = 81 with d_i in {22,23} and l_ij in {4,5}. Up to relabelling these are 51 cases, all UNSAT with both glucose4 and cadical153 (`n11_m8.py`). This step is computer-assisted, without DRAT certificates.
- m = 7, a = 17 would give density 17/35 for 8-sets, more than 26/56.
- m = 9, a = 42: e - d_i - d_j + l_ij = 42. Summing over j, 7e - 7d_i = 420, d is constant, e = 11d/3, and 8d/3 = 60 gives d = 45/2.
- m = 10, a = 60: e - d_i = 60, the same contradiction. m = 11: 165 is odd.
- m = 4, a = 2 is excluded by n = 7.

## What was known (checked 22 December 2026)
- The working report erdosproblemaday.com/report/161 (26 July 2026) has the exact function for n = t + 2, that is n = 5 when t = 3.
- Mubayi (arXiv:2611.33108) and the Lean repositories imperialsailren-netizen/erdos-161-lean and patators-commits/erdos-161-nikiforov-unconditional treat orders of growth. A text search of both repositories, and of the two vibemathing repositories for #161, showed no finite values.
- We found no table for t = 3 in GitHub, Zenodo, DataCite, OEIS or a web search. A search miss is not proof of novelty. The m = 4 row is the classical condition behind R(4,4;3) = 13.

## Verification
- `check.py` recounts every m-set of the five colourings and tests the identity on random colourings.
- A separate Claude instance, given only the definition and general method hints (no values, no code), computed all 35 numbers a(n,m), 7 <= n <= 11, 4 <= m <= n, with its own programs. It found the same values. For a(11,8) = 26 it used a different route: enumeration of the pair-degree patterns with glucose, and a single symmetry-broken instance with cadical.
- a(11,8) = 26 is the only value whose upper bound depends on a solver.

## Tools
Claude Opus 5.6 found the arguments and wrote and ran the programs. No human proof check is claimed.
