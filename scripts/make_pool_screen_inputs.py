"""Pool-screen inputs of the 0082 benchmark: the GW input of every case with one SCF step and a 2x2x2 (2D: 2x2x1)
k-mesh. The reference RI pool and the RI metric used for it do not depend on the SCF density or on the k-mesh."""
import re, sys, pathlib
src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
for line in open(sys.argv[3]):
    name, rel = line.split()
    text = (src / rel).read_text()
    text = re.sub(r"(?im)^(\s*)MAX_SCF\s+\d+", r"\1MAX_SCF 1\n\1IGNORE_CONVERGENCE_FAILURE T", text, count=1)
    text = re.sub(r"(?im)^(\s*SCHEME\s+MONKHORST-PACK)\s+(\d+)\s+(\d+)\s+(\d+)",
                  lambda m: m.group(1) + "".join(" " + ("2" if int(n) > 1 else "1") for n in m.group(2, 3, 4)), text)
    text = re.sub(r"(?im)^\s*SCF_GUESS\s+RESTART\s*$", "      SCF_GUESS ATOMIC", text)
    # inputs of cp2k/cp2k#6775 have &AUTO_RI and &RI_RS inside &GW; the current code reads them in &DFT
    m = re.search(r"(?ms)^\s*&AUTO_RI\s*\n(.*?)^\s*&END AUTO_RI\s*\n", text)
    if m and re.search(r"(?ms)&GW\s*\n\s*&AUTO_RI", text):
        text = text.replace(m.group(0), "")
        text = re.sub(r"(?ms)^\s*&RI_RS\s*\n.*?^\s*&END RI_RS\s*\n", "", text)
        block = ("    &RI_RS\n      &AUTO_RI\n" + "".join("        " + l.strip() + "\n" for l in m.group(1).splitlines() if l.strip())
                 + "      &END AUTO_RI\n      &GRID_OPTIMIZATION\n      &END GRID_OPTIMIZATION\n    &END RI_RS\n")
        text = re.sub(r"(?m)^(\s*&END DFT)", lambda e: block + e.group(1), text, count=1)
    d = dst / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "gw.inp").write_text(text)
