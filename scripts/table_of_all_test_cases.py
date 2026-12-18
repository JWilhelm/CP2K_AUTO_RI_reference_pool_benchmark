"""Table of all test cases: functions in the AUTO_RI reference RI pool for every largest angular momentum l of the pool.

Input: the POOLSCREEN lines of Noctua 2 (libint built up to l = 6) and Otus (libint up to l = 7), one line per case and
l limit: case, l limit, pool level, pool functions, requested RI functions, fallbacks, smallest metric eigenvalue ratio
of the chosen pool and of all tried pools. The current CP2K master uses the l limit of the libint build; this pull
request always uses l <= 5.
usage: python3 table_of_all_test_cases.py screen_noctua.txt screen_otus.txt > ../table_of_all_test_cases.md
"""
import collections
import sys


def read(path):
    pools, missing = collections.defaultdict(dict), set()
    for line in open(path):
        w = line.split()
        if len(w) == 8:
            pools[w[0]][int(w[1])] = int(w[3])
        elif len(w) >= 2 and w[1] == "FAILED":
            missing.add(w[0])
    return pools, missing


noc, noc_missing = read(sys.argv[1])
otu, otu_missing = read(sys.argv[2])
cases = sorted(set(noc) | set(otu) | noc_missing | otu_missing)
done = [c for c in cases if c in noc and c in otu]
master_differs = [c for c in done if noc[c].get(6) != otu[c].get(7)]
pr_differs = [c for c in done if noc[c].get(5) != otu[c].get(5)]
default_vs_noctua = [c for c in done if noc[c].get(5) != noc[c].get(6)]
print("# Table of all test cases\n")
print(f"{len(done)} of {len(cases)} cases have finished on both clusters.\n")
print(f"- Current CP2K master, Noctua 2 build (libint l <= 6) against Otus build (libint l <= 7): different pool in "
      f"{len(master_differs)} of {len(done)} cases ({', '.join(master_differs)}).")
print(f"- Current CP2K master, default build (libint l <= 5) against Noctua 2 build (libint l <= 6): different pool in "
      f"{len(default_vs_noctua)} of {len(done)} cases.")
print(f"- This pull request (pool l <= 5), Noctua 2 against Otus: different pool in {len(pr_differs)} of {len(done)} cases.\n")
print("Functions in the reference RI pool. Columns l <= 4 ... 7: pool computed with that largest angular momentum "
      "(Noctua 2 / Otus); l <= 7 is only possible on Otus. The current CP2K master builds the pool of column "
      "\"l <= lmax of libint\"; this pull request always builds column l <= 5.\n")
print("| case | l <= 4 | l <= 5 (this pull request) | l <= 6 | l <= 7 | Noctua 2 = Otus with this pull request |")
print("|---|---|---|---|---|---|")
for c in cases:
    if c not in done:
        print(f"| {c} | not finished | | | | |")
        continue
    cols = []
    for l in (4, 5, 6):
        a, b = noc[c].get(l), otu[c].get(l)
        cols.append(f"{a}" if a == b else f"{a} / {b}")
    cols.append(f"{otu[c].get(7)}")
    same = "yes" if noc[c].get(5) == otu[c].get(5) else "NO"
    print(f"| {c} | " + " | ".join(cols) + f" | {same} |")
