# Erdős #125 — sums of distinct powers of 3 and 4: exact census to 2^30

Finite partial result only. Erdős #125 asks whether A+B has positive
lower density, where A = {nonnegative integers with base-3 digits only
0,1} (sums of distinct powers of 3) and B = {base-4 digits only 0,1}
(sums of distinct powers of 4). The lower-density statement was
disproved by DeepMind work reported in *Science* in 2026; positive
upper density remains open in the sources located. This package is
not a solution and claims no prize; it is an exact finite census.

## Result (exact, `results.txt`)

|(A+B) ∩ [0,X]| for X = 10^k:
99 (10^2), 858 (10^3), 9268 (10^4), 86163 (10^5), 873592 (10^6),
8462770 (10^7), 86875369 (10^8), 843449017 (10^9).
Density at 10^9 is 0.8434490162; at 2^30 = 1073741824 it is
0.7855231103, because 10^9 lies inside a huge gap:

Record gaps between consecutive elements of A+B up to 2^30
(gap, after, next): (3, 61, 64), (37, 206, 243), (1082, 15302, 16384),
(7680, 51369, 59049), (404719, 3789585, 4194304),
(1582049, 12766858, 14348907),
(134697150, 939044674, 1073741824 = 4^15).
So there is no element of A+B in [939044675, 1073741823], a missing
run of length 134697149 — a concrete finite witness of the density
collapse near 4^15, consistent with lower density zero.

Note the variant in OEIS A327621 (powers > 1 only) has record gaps
39, 1084, 7682 in this range; including both 3^0 and 4^0 (the problem
version) reduces each by 2: 37, 1082, 7680.

## Method

`solver.c`: bitset subset-sum. Start with bit 0 set; for each power
3^i <= X and 4^j <= X (both copies of 1 included), S |= S << p,
truncated to [0,X]. Then scan bits for counts, record gaps and
completed missing runs. Run under `nice -n 10`; X = 2^30 takes
~15 s and 134 MB.

## Verification (adversarial)

`verify.py` is independent: (1) Python big-int bitset counts to 10^8
match all checkpoints; (2) direct pair enumeration of A+B to 200000
matches count at 10^5 and max gap (7680 after 51369); (3) the
powers->1 variant reproduces OEIS A327621's 7682 gap; (4) record-gap
endpoints checked by base-3 digit test / 4^15; (5) negative controls:
tampered count and omitting one copy of power 1 are both detected.
See `ADVERSARIAL.md`. Clean-copy `./run.sh` regenerates `results.txt`
and verifies.

## Novelty check (2026-12-25, dated search, not priority proof)

OEIS checked before computing: A327621 (sums of distinct powers of 3
and 4 greater than 1; b-file n=1..10000; record gaps incl. 7682) and
A367090 (nonrepresentable numbers; b-file n=1..20000), including
Links. Two 1-December-2026 Zenodo counting-bound claims located
(records 24701353, 24704535) and declared; no Erdős Problem a Day
submission for #125 located in the dated search. Strict "untouched"
does not hold: the problem was disproved in 2026 and counting bounds
were claimed in December 2026. Only the exact census to 2^30, the
checkpoint counts to 10^9, and the record-gap list above are claimed
as this package's finite contribution.
