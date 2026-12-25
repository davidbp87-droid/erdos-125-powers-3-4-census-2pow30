# Adversarial checks — #125

- Second implementation: Python big-int bitset (`verify.py`) vs C
  word-level bitset (`solver.c`); counts agree at every checkpoint
  10^2..10^8.
- Third method: direct enumeration of pairs (a,b) in A x B to 200000;
  count at 10^5 and max gap agree.
- OEIS cross-check: powers->1 variant gives max gap 7682 to 10^5,
  matching A327621's recorded 7682; problem version gives 7680.
- Negative controls: (a) tampered count 98 at X=100 is rejected;
  (b) omitting one of the two copies of power 1 changes the count at
  1000 (detected) — guards the 3^0 = 4^0 = 1 subtlety.
- Endpoint audit: 939044674 has an A+B representation (base-3 digit
  test over B shifts); 1073741824 = 4^15 in B. The gap interior is
  certified only by the two bitset implementations.
- Clean-copy: `./run.sh` in a fresh copy regenerates results.txt
  identically and verify.py passes.
