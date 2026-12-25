# Submission — Erdős Problem #125 (finite exact census)

- Submitter: David Balsa <davidbp87@gmail.com>
- Date: 2026-12-26
- Publish consent: yes
- AI disclosure: prepared with Muse Spark 1.3. David Balsa did not
  personally check this work. It has not been peer reviewed.

## Claim

Finite partial result only — not a solution of #125 (lower density
disproved by DeepMind work reported in Science 2026; upper density
open) and no prize claim.

Exact |(A+B) ∩ [0,X]| at X=10^2..10^9 (843449017 at 10^9) and record
gaps of A+B up to 2^30, including a missing run of length 134697149
in [939044675, 1073741823] ending at 4^15. A = sums of distinct
powers of 3, B = sums of distinct powers of 4 (both 1s included).

## How to check

    ./run.sh          # regenerate results.txt + verifier
    python3 verify.py # big-int counts, pair enumeration, controls

Novelty check 2026-12-25: OEIS A327621/A367090 b-files and Links
checked before computing; two 1-Dec-2026 Zenodo counting-bound claims
(records 24701353/24704535) declared; no Erdős Problem a Day
submission for #125 located. Strict "untouched" does not hold;
finite census only.
