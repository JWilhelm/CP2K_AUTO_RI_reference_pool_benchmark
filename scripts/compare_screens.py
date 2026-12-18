"""Compare the pool screens of Noctua (libint lmax 6) and Otus (libint lmax 7): pool per l limit, fallbacks, margins."""
import collections, sys
def read(f):
    d = collections.defaultdict(dict)
    for line in open(f):
        w = line.split()
        if len(w) == 8:
            d[w[0]][int(w[1])] = (int(w[2]), int(w[3]), int(w[4]), int(w[5]), float(w[6]), float(w[7]))
    return d
n, o = read(sys.argv[1]), read(sys.argv[2])
both = sorted(c for c in n if c in o)
print("cases with screens on both clusters:", len(both))
print("same l limit, different pool between clusters:",
      sorted({c for c in both for l in n[c] if l in o[c] and n[c][l][:4] != o[c][l][:4]}))
old_diff = [c for c in both if n[c][6][1] != o[c][7][1]]
print(f"old code, Noctua (l<=6) vs Otus (l<=7): pool differs in {len(old_diff)} of {len(both)}:", old_diff)
d56 = [c for c in both if n[c][5][1] != n[c][6][1]]
print(f"l<=5 (CP2K default libint) vs l<=6: pool differs in {len(d56)} of {len(both)}")
print("fallbacks at any l limit:", sorted({c for c in both for v in list(o[c].values()) + list(n[c].values()) if v[3] > 0}))
neg = sorted((v[5], c, l) for c in both for l, v in o[c].items())
print("smallest lambda_min/lambda_max over all tried levels (Otus):", neg[:5])
print("largest value below zero that did not trigger:", max((v[5] for c in both for v in o[c].values() if v[5] < 0), default=None))
