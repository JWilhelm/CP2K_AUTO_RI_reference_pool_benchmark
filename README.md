# Reference RI pool of AUTO_RI and the libint build

In the current CP2K master the reference RI pool of AUTO_RI, and with it the optimised RI basis and the G₀W₀ gap, depends on the largest angular momentum l libint was built with. With `auto_ri_pool_fixed_max_l.patch` (pool l fixed to 5, CP2K's libint default) the pool is the same on every build.

## Results

All-electron zinc-blende ZnO, G₀W₀@PBE, k-mesh `11x11x11`, current CP2K master: 860 pool functions, 2.352 eV on Noctua 2; 917, 2.363 eV on Otus.

Same system, k-mesh `6x6x6`, pool l limited with the environment variable `AUTO_RI_POOL_LMAX` of the diagnostic patch (first three rows: Otus, l ≤ 5, 6, 7; last two rows: l ≤ 5, which is what the patch does):

| | functions in reference RI pool | G₀W₀ gap (eV) |
|---|---|---|
| current CP2K master, libint l ≤ 5 (default build) | 925 | 2.395 |
| current CP2K master, libint l ≤ 6 (Noctua 2 build) | 860 | 2.392 |
| current CP2K master, libint l ≤ 7 (Otus build) | 917 | 2.405 |
| with the patch, Noctua 2 | 925 | 2.394 |
| with the patch, Otus | 925 | 2.395 |

The gap shows no trend with l. The last two rows differ by 1 meV (other number of MPI ranks).

Pool screen (pool l ≤ 4, 5, 6, on Otus also 7; 1 SCF step, k-mesh `2x2x2`), 292 cases fixed before any run: 100 GW100 molecules and 100 GTH crystals of [CP2K_RI_RS_GW_MPI_split_benchmark](https://github.com/JWilhelm/CP2K_RI_RS_GW_MPI_split_benchmark), 63 crystal inputs of [CP2K_AUTO_RI_reference_RI_basis_benchmark](https://github.com/JWilhelm/CP2K_AUTO_RI_reference_RI_basis_benchmark), 29 all-electron crystals. 200 of 292 cases finished; table updated when the rest finishes.

- Current CP2K master, Noctua 2 vs Otus build: different pool in 3 of 200 (ZnO all-electron, As₂, Ag₂).
- Default build (l ≤ 5) vs Noctua 2 build: different pool in 14 of 200 (13 GW100 molecules, ZnO all-electron).
- With the patch: identical pool in all 200.
- Not the cause: the test for an indefinite Coulomb metric never fired (λ_min/λ_max ≥ −2.2·10⁻¹⁶, threshold −10⁻¹⁰).

ZnSe all-electron `6x6x6`, pool l ≤ 5 / 6 / 7: 613 / 678 / 678 functions, G₀W₀ gap 2.383 eV in all three.

To be added: ZnO `11x11x11` with the patch; G₀W₀ of the 13 GW100 molecules per l limit.

## How the runs were made

CP2K of pull request cp2k/cp2k#7027 (all-electron GW, based on the current CP2K master of 17 Dec 2026), whose AUTO_RI pool code is identical to the current CP2K master, plus the diagnostic patch (pool screen with `AUTO_RI_POOL_SCREEN`, l limit with `AUTO_RI_POOL_LMAX`), on Noctua 2 (libint l ≤ 6) and Otus (libint l ≤ 7) at PC2 Paderborn. The regtests of GW, RI-RS, RPA and RT-BSE were run with the current CP2K master of 18 Dec 2026 plus the patch.

## Folders

- `auto_ri_pool_fixed_max_l.patch`: the change of the pull request (keyword `AUTO_RI%REFERENCE_POOL_LMAX`, default 5; -1 = largest l of libint, the behaviour of the current CP2K master).
- `zno_ae_11x11x11_g0w0_current_master/{nc,ot}/`: original input and outputs (nc = Noctua 2, ot = Otus).
- `zno_ae_6x6x6_g0w0/{nc,ot}/zno_ae_k6_l{5,6,7}/`: inputs and outputs of the table.
- `inputs/<case>/gw.inp`: all 292 inputs; names `gw100_NN_<molecule>`, crystal names, `p6775_<crystal>_<basis>_p<RI_AO_RATIO>`, `ae0067_<basis>_<crystal>`, `ae0080_ZnO_AE`, `ae0080_ZnSe_AE`.
- `basis_and_potential_files/`: for the all-electron inputs.
- `pool_screen/screen_noctua.txt`, `screen_otus.txt`: case, l limit, pool level, pool functions, requested RI functions, fallbacks, smallest eigenvalue ratio of the chosen and of all tried pools.
- `pool_screen/diagnostic_code/pool_screen_diagnostic.patch`: temporary code (not in the pull request): `AUTO_RI_POOL_SCREEN` loops over the l limits, `AUTO_RI_POOL_LMAX` sets one l limit.
- `scripts/`: `make_pool_screen_inputs.py`, `table_of_all_test_cases.py`, `compare_screens.py`.
- `table_of_all_test_cases.md`: generated.
