#!/usr/bin/env python3
"""Independent verification for Erdős #125 package.
1) Python big-int bitset (different implementation) counts to 10^8.
2) Direct pair enumeration A+B to 200000: counts, max gap, missing numbers.
3) OEIS-variant check: powers >1 only (A327621) record gaps 39/1084/7682 pattern
   vs problem version (including both 1s) gaps 37/1082/7680.
4) Negative controls: tampered count and omitted duplicate 1 must be detected.
"""
import itertools

def powers(base, X, include_one=True):
    p = 1 if include_one else base
    out = []
    while p <= X:
        out.append(p)
        if p > X // base: break
        p *= base
    return out

def bitset_count(X, include_one=True):
    S = 1
    mask = (1 << (X + 1)) - 1
    for p in powers(3, X, include_one) + powers(4, X, include_one):
        S = (S | (S << p)) & mask
    return S

def main():
    # 1) big-int counts
    S = bitset_count(100_000_000)
    expected = {100:99, 1000:858, 10000:9268, 100000:86163,
                1000000:873592, 10000000:8462770, 100000000:86875369}
    for x, c in expected.items():
        got = (S & ((1 << (x + 1)) - 1)).bit_count()
        assert got == c, (x, got, c)
    print("big-int bitset counts to 1e8 OK")
    # negative control: tampered count
    assert (S & ((1 << 101) - 1)).bit_count() != 98
    # negative control: omitting duplicate 1 (only one copy of power 1) changes set
    S1 = 1
    mask = (1 << 1001) - 1
    ps = powers(3, 1000) + powers(4, 1000)
    ps.remove(1)  # drop one of the two 1s
    for p in ps:
        S1 = (S1 | (S1 << p)) & mask
    assert S1.bit_count() != 858, S1.bit_count()
    print("negative controls OK (tamper / omitted duplicate 1 detected)")
    # 2) pair enumeration to 200000
    X = 200000
    A = [sum(c) for r in range(len(powers(3, X)) + 1)
         for c in itertools.combinations(powers(3, X), r)]
    B = [sum(c) for r in range(len(powers(4, X)) + 1)
         for c in itertools.combinations(powers(4, X), r)]
    sums = sorted({a + b for a in A for b in B if a + b <= X})
    assert len([s for s in sums if s <= 100000]) == 86163
    gaps = [(sums[i+1] - sums[i], sums[i], sums[i+1]) for i in range(len(sums) - 1)]
    assert max(g[0] for g in gaps) == 7680 and (7680, 51369, 59049) in gaps, max(gaps)
    missing = [x for x in range(101) if x not in set(sums)]
    print("pair enumeration to 200000 OK; missing <=100:", missing)
    # 3) variant powers>1 (OEIS A327621): record gaps differ by 2
    Sv = bitset_count(100000, include_one=False)
    elems = [x for x in range(100001) if (Sv >> x) & 1]
    vgaps = [(elems[i+1] - elems[i], elems[i]) for i in range(len(elems) - 1)]
    assert max(vgaps)[0] == 7682, max(vgaps)
    print("A327621 variant max gap to 1e5 = 7682 OK (problem version 7680)")
    # 4) endpoint representations for the big record gap
    def in_A(n):
        while n:
            if n % 3 == 2: return False
            n //= 3
        return True
    Bbig = [sum(c) for r in range(len(powers(4, 939044674)) + 1)
            for c in itertools.combinations(powers(4, 939044674), r)]
    assert any(in_A(939044674 - b) for b in Bbig if b <= 939044674)
    assert 1073741824 == 4**15
    print("record-gap endpoints OK: 939044674 in A+B, 1073741824 = 4^15")
    print("ALL CHECKS PASS")

if __name__ == "__main__":
    main()
