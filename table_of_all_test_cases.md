# Table of all test cases

200 of 292 cases have finished on both clusters.

- Current CP2K master, Noctua 2 build (libint l <= 6) against Otus build (libint l <= 7): different pool in 3 of 200 cases (ae0080_ZnO_AE, gw100_15_As2, gw100_98_Ag2).
- Current CP2K master, default build (libint l <= 5) against Noctua 2 build (libint l <= 6): different pool in 14 of 200 cases.
- This pull request (pool l <= 5), Noctua 2 against Otus: different pool in 0 of 200 cases.

Functions in the reference RI pool. Columns l <= 4 ... 7: pool computed with that largest angular momentum (Noctua 2 / Otus); l <= 7 is only possible on Otus. The current CP2K master builds the pool of column "l <= lmax of libint"; this pull request always builds column l <= 5.

| case | l <= 4 | l <= 5 (this pull request) | l <= 6 | l <= 7 | Noctua 2 = Otus with this pull request |
|---|---|---|---|---|---|
| ae0067_DZVP_AlAs | not finished | | | | |
| ae0067_DZVP_AlN | not finished | | | | |
| ae0067_DZVP_AlSb | not finished | | | | |
| ae0067_DZVP_CdSe | not finished | | | | |
| ae0067_DZVP_CdTe | not finished | | | | |
| ae0067_DZVP_NaCl | not finished | | | | |
| ae0067_DZVP_ZnO | not finished | | | | |
| ae0067_DZVP_ZnSe | not finished | | | | |
| ae0067_DZVP_ZnTe | not finished | | | | |
| ae0067_SZV_AlAs | not finished | | | | |
| ae0067_SZV_AlN | not finished | | | | |
| ae0067_SZV_AlSb | not finished | | | | |
| ae0067_SZV_CdSe | not finished | | | | |
| ae0067_SZV_CdTe | not finished | | | | |
| ae0067_SZV_NaCl | not finished | | | | |
| ae0067_SZV_ZnO | not finished | | | | |
| ae0067_SZV_ZnSe | not finished | | | | |
| ae0067_SZV_ZnTe | not finished | | | | |
| ae0067_TZVP_AlAs | not finished | | | | |
| ae0067_TZVP_AlN | not finished | | | | |
| ae0067_TZVP_AlSb | not finished | | | | |
| ae0067_TZVP_CdSe | not finished | | | | |
| ae0067_TZVP_CdTe | not finished | | | | |
| ae0067_TZVP_NaCl | not finished | | | | |
| ae0067_TZVP_ZnO | not finished | | | | |
| ae0067_TZVP_ZnSe | not finished | | | | |
| ae0067_TZVP_ZnTe | not finished | | | | |
| ae0080_ZnO_AE | 926 | 925 | 860 | 917 | yes |
| ae0080_ZnSe_AE | not finished | | | | |
| cryst_AgBr_Fm-3m | 252 | 285 | 285 | 285 | yes |
| cryst_AgCl_Fm-3m | 252 | 285 | 285 | 285 | yes |
| cryst_AlAs_F-43m | 120 | 120 | 120 | 120 | yes |
| cryst_AlSb_F-43m | 129 | 140 | 140 | 140 | yes |
| cryst_BN_P63mc | 354 | 354 | 354 | 354 | yes |
| cryst_BPO4_I-4 | 516 | 516 | 516 | 516 | yes |
| cryst_BSb_F-43m | 136 | 136 | 136 | 136 | yes |
| cryst_BaBiO3_Pm-3m | not finished | | | | |
| cryst_BaF2_Fm-3m | 322 | 322 | 322 | 322 | yes |
| cryst_BaHfO3_Pm-3m | 546 | 568 | 568 | 568 | yes |
| cryst_BaO_P4_nmm | 362 | 362 | 362 | 362 | yes |
| cryst_BaSnO3_Pm-3m | 439 | 439 | 439 | 439 | yes |
| cryst_BaTiO3_P4mm | 571 | 604 | 604 | 604 | yes |
| cryst_BaTiO3_R3m | 571 | 604 | 604 | 604 | yes |
| cryst_BeCl2_Ibam | 392 | 392 | 392 | 392 | yes |
| cryst_BeF2_P6222 | 834 | 834 | 834 | 834 | yes |
| cryst_BeS_F-43m | 119 | 119 | 119 | 119 | yes |
| cryst_BeSe_F-43m | 103 | 103 | 103 | 103 | yes |
| cryst_BeSe_P63_mmc | 206 | 206 | 206 | 206 | yes |
| cryst_BeTe_P63mc | 206 | 206 | 206 | 206 | yes |
| cryst_Bi2O3_Pm | 475 | 475 | 475 | 475 | yes |
| cryst_BiClO_P4_nmm | 534 | 534 | 534 | 534 | yes |
| cryst_CaHO2_P-3m1 | 401 | 401 | 401 | 401 | yes |
| cryst_CaI2_P-3m1 | 349 | 349 | 349 | 349 | yes |
| cryst_CaS_Fm-3m | 222 | 222 | 222 | 222 | yes |
| cryst_CaSe_F-43m | 206 | 206 | 206 | 206 | yes |
| cryst_CaSiO3_Imma | 1000 | 1000 | 1000 | 1000 | yes |
| cryst_CaSiO3_P4_mbm | 1000 | 1000 | 1000 | 1000 | yes |
| cryst_CaSiO3_Pm-3m | 500 | 500 | 500 | 500 | yes |
| cryst_CaTe_Fm-3m | 206 | 206 | 206 | 206 | yes |
| cryst_CdCl2_R-3m | 379 | 401 | 401 | 401 | yes |
| cryst_CdI2_P-3m1 | 429 | 451 | 451 | 451 | yes |
| cryst_CdSe_F-43m | 286 | 308 | 308 | 308 | yes |
| cryst_Cs3Sb_Fm-3m | 385 | 385 | 385 | 385 | yes |
| cryst_CsBr_Fm-3m | 188 | 188 | 188 | 188 | yes |
| cryst_CsF_Fm-3m | 229 | 229 | 229 | 229 | yes |
| cryst_CsF_Pm-3m | 229 | 229 | 229 | 229 | yes |
| cryst_CsI_Pm-3m | 213 | 213 | 213 | 213 | yes |
| cryst_CuBr_F-43m | 277 | 321 | 321 | 321 | yes |
| cryst_Ga2S3_Cc | 1462 | 1594 | 1594 | 1594 | yes |
| cryst_GaN_P63_mmc | 686 | 752 | 752 | 752 | yes |
| cryst_GaN_P63mc | 686 | 752 | 752 | 752 | yes |
| cryst_GaS_P63_mmc | 1308 | 1440 | 1440 | 1440 | yes |
| cryst_GeC_F-43m | 156 | 156 | 156 | 156 | yes |
| cryst_HfO2_Fm-3m | 365 | 387 | 387 | 387 | yes |
| cryst_HfZnN2_P3m1 | 584 | 683 | 683 | 683 | yes |
| cryst_In2HgTe4_I-4 | 869 | 979 | 979 | 979 | yes |
| cryst_InN_F-43m | 318 | 362 | 362 | 362 | yes |
| cryst_InSb_F-43m | 277 | 321 | 321 | 321 | yes |
| cryst_KCl_Pm-3m | 222 | 222 | 222 | 222 | yes |
| cryst_KI_Fm-3m | 247 | 247 | 247 | 247 | yes |
| cryst_KI_Pm-3m | 247 | 247 | 247 | 247 | yes |
| cryst_KYO2_R-3m | 560 | 582 | 582 | 582 | yes |
| cryst_KZnF3_Pm-3m | 722 | 799 | 799 | 799 | yes |
| cryst_Li2HfN2_P-3m1 | 445 | 467 | 467 | 467 | yes |
| cryst_Li3P_P63_mmc | 356 | 356 | 356 | 356 | yes |
| cryst_LiCl_P63_mc | 238 | 238 | 238 | 238 | yes |
| cryst_LiHO_Aem2 | 340 | 340 | 340 | 340 | yes |
| cryst_LiNbO3_R-3c | 1104 | 1170 | 1170 | 1170 | yes |
| cryst_MgF2_P42_mnm | 726 | 726 | 726 | 726 | yes |
| cryst_MgI2_P-3m1 | 331 | 331 | 331 | 331 | yes |
| cryst_MgO_P-6m2 | 222 | 222 | 222 | 222 | yes |
| cryst_MgO_P63mc | 444 | 444 | 444 | 444 | yes |
| cryst_MgSe_F-43m | 188 | 188 | 188 | 188 | yes |
| cryst_MgSe_Fm-3m | 188 | 188 | 188 | 188 | yes |
| cryst_MoS2_R3m | 354 | 387 | 387 | 387 | yes |
| cryst_Na2CN2_C2_m | 526 | 526 | 526 | 526 | yes |
| cryst_Na2Te_Fm-3m | 315 | 315 | 315 | 315 | yes |
| cryst_NaBrO2_P4_mmm | 394 | 394 | 394 | 394 | yes |
| cryst_NaBr_Fm-3m | 204 | 204 | 204 | 204 | yes |
| cryst_NaHO_P21 | 510 | 510 | 510 | 510 | yes |
| cryst_NaH_Fm-3m | 160 | 160 | 160 | 160 | yes |
| cryst_NaN3_C2_m | 406 | 406 | 406 | 406 | yes |
| cryst_NaN3_R-3m | 406 | 406 | 406 | 406 | yes |
| cryst_NaScO2_R-3m | 542 | 575 | 575 | 575 | yes |
| cryst_NaTaO3_Pm-3m | 569 | 624 | 624 | 624 | yes |
| cryst_PbTiO3_Pm-3m | 555 | 588 | 588 | 588 | yes |
| cryst_PbZrO3_Pm-3m | 605 | 638 | 638 | 638 | yes |
| cryst_Rb3Sb_Fm-3m | 466 | 466 | 466 | 466 | yes |
| cryst_Rb3Sb_P63_mmc | 932 | 932 | 932 | 932 | yes |
| cryst_RbBr_Pm-3m | 215 | 215 | 215 | 215 | yes |
| cryst_RbCaF3_Pm-3m | 637 | 637 | 637 | 637 | yes |
| cryst_RbF_Fm-3m | 256 | 256 | 256 | 256 | yes |
| cryst_RbF_Pm-3m | 256 | 256 | 256 | 256 | yes |
| cryst_RuS2_Pa-3 | 1416 | 1504 | 1504 | 1504 | yes |
| cryst_Si3N4_P63_m | 1164 | 1164 | 1164 | 1164 | yes |
| cryst_SiGe_F-43m | 140 | 140 | 140 | 140 | yes |
| cryst_SnS2_P-3m1 | 222 | 222 | 222 | 222 | yes |
| cryst_SrHfO3_Pm-3m | 598 | 620 | 620 | 620 | yes |
| cryst_SrTe_Pm-3m | 199 | 199 | 199 | 199 | yes |
| cryst_SrTiO3_Pm-3m | 623 | 656 | 656 | 656 | yes |
| cryst_TaAgO3_R3c | 1234 | 1410 | 1410 | 1410 | yes |
| cryst_TlBr_Cmcm | 554 | 620 | 620 | 620 | yes |
| cryst_WS2_R3m | 311 | 366 | 366 | 366 | yes |
| cryst_YN_F-43m | 318 | 340 | 340 | 340 | yes |
| cryst_ZnI2_R-3m | 427 | 504 | 504 | 504 | yes |
| cryst_ZnO_F-43m | 318 | 395 | 395 | 395 | yes |
| cryst_ZnTe_F-43m | 284 | 361 | 361 | 361 | yes |
| cryst_ZrBrN_Pmmn | 840 | 906 | 906 | 906 | yes |
| cryst_ZrS2_P-3m1 | 404 | 437 | 437 | 437 | yes |
| gw100_01_He | 69 | 69 | 69 | 69 | yes |
| gw100_02_Ne | 172 | 162 | 162 | 162 | yes |
| gw100_03_Ar | 138 | 153 | 134 | 134 | yes |
| gw100_04_Kr | 138 | 153 | 134 | 134 | yes |
| gw100_05_Xe | 136 | 135 | 135 | 135 | yes |
| gw100_06_H2 | 110 | 110 | 110 | 110 | yes |
| gw100_07_Li2 | 138 | 138 | 138 | 138 | yes |
| gw100_08_Na2 | 254 | 254 | 254 | 254 | yes |
| gw100_09_Na4 | 508 | 508 | 508 | 508 | yes |
| gw100_100_CuCN | 508 | 552 | 604 | 604 | yes |
| gw100_10_Na6 | 762 | 762 | 762 | 762 | yes |
| gw100_11_K2 | 322 | 432 | 432 | 432 | yes |
| gw100_12_Rb2 | 308 | 396 | 396 | 396 | yes |
| gw100_13_N2 | 308 | 308 | 308 | 308 | yes |
| gw100_14_P2 | 326 | 288 | 366 | 366 | yes |
| gw100_15_As2 | 326 | 288 | 366 | 310 | yes |
| gw100_16_F2 | 308 | 308 | 308 | 308 | yes |
| gw100_17_Cl2 | 290 | 288 | 288 | 288 | yes |
| gw100_18_Br2 | 304 | 342 | 330 | 330 | yes |
| gw100_19_I2 | 272 | 270 | 270 | 270 | yes |
| gw100_20_CH4 | 374 | 418 | 418 | 418 | yes |
| gw100_21_C2H6 | 512 | 512 | 512 | 512 | yes |
| gw100_22_C3H8 | 734 | 734 | 734 | 734 | yes |
| gw100_23_C4H10 | 956 | 956 | 956 | 956 | yes |
| gw100_24_C2H4 | 444 | 444 | 444 | 444 | yes |
| gw100_25_C2H2 | 376 | 376 | 376 | 376 | yes |
| gw100_26_C4 | 616 | 616 | 616 | 616 | yes |
| gw100_27_C3H6 | 666 | 666 | 666 | 666 | yes |
| gw100_28_C6H6 | 1128 | 1128 | 1128 | 1128 | yes |
| gw100_29_C8H8 | 1504 | 1504 | 1504 | 1504 | yes |
| gw100_30_C5H6 | 974 | 974 | 974 | 974 | yes |
| gw100_31_C2H3F | 564 | 564 | 564 | 564 | yes |
| gw100_32_C2H3Cl | 521 | 521 | 521 | 521 | yes |
| gw100_33_C2H3Br | 566 | 536 | 536 | 536 | yes |
| gw100_34_C2H3I | 575 | 545 | 545 | 545 | yes |
| gw100_35_CF4 | 770 | 770 | 770 | 770 | yes |
| gw100_36_CCl4 | 777 | 774 | 774 | 774 | yes |
| gw100_37_CBr4 | 705 | 658 | 658 | 658 | yes |
| gw100_38_CI4 | 741 | 694 | 694 | 694 | yes |
| gw100_39_SiH4 | 331 | 364 | 364 | 364 | yes |
| gw100_40_GeH4 | 306 | 328 | 354 | 354 | yes |
| gw100_41_Si2H6 | 552 | 618 | 618 | 618 | yes |
| gw100_42_Si5H12 | 1215 | 1380 | 1380 | 1380 | yes |
| gw100_43_LiH | 160 | 160 | 160 | 160 | yes |
| gw100_44_KH | 195 | 250 | 250 | 250 | yes |
| gw100_45_BH3 | 260 | 282 | 282 | 282 | yes |
| gw100_46_B2H6 | 520 | 564 | 564 | 564 | yes |
| gw100_47_NH3 | 256 | 256 | 256 | 256 | yes |
| gw100_48_HN3 | 496 | 496 | 496 | 496 | yes |
| gw100_49_PH3 | 323 | 264 | 264 | 264 | yes |
| gw100_50_AsH3 | 323 | 264 | 290 | 290 | yes |
| gw100_51_SH2 | 212 | 245 | 245 | 245 | yes |
| gw100_52_HF | 188 | 188 | 188 | 188 | yes |
| gw100_53_HCl | 193 | 199 | 199 | 199 | yes |
| gw100_54_LiF | 223 | 223 | 223 | 223 | yes |
| gw100_55_MgF2 | 435 | 435 | 435 | 435 | yes |
| gw100_56_TiF4 | 816 | 849 | 888 | 888 | yes |
| gw100_57_AlF3 | 539 | 539 | 539 | 539 | yes |
| gw100_58_BF | 326 | 315 | 315 | 315 | yes |
| gw100_59_SF4 | 718 | 718 | 718 | 718 | yes |
| gw100_60_BrK | 347 | 342 | 342 | 342 | yes |
| gw100_61_GaCl | 420 | 377 | 383 | 383 | yes |
| gw100_62_NaCl | 238 | 238 | 238 | 238 | yes |
| gw100_63_MgCl2 | 349 | 349 | 349 | 349 | yes |
| gw100_64_AlI3 | 630 | 684 | 621 | 621 | yes |
| gw100_65_BN | 326 | 315 | 315 | 315 | yes |
| gw100_66_NCH | 342 | 342 | 342 | 342 | yes |
| gw100_67_PN | 308 | 297 | 297 | 297 | yes |
| gw100_68_N2H4 | 444 | 444 | 444 | 444 | yes |
| gw100_69_H2CO | 376 | 376 | 376 | 376 | yes |
| gw100_70_CH3OH | 444 | 444 | 444 | 444 | yes |
| gw100_71_C2H5OH | 666 | 666 | 666 | 666 | yes |
| gw100_72_C2H4O | 598 | 598 | 598 | 598 | yes |
| gw100_73_C4H10O4 | 1110 | 1110 | 1110 | 1110 | yes |
| gw100_74_HCOOH | 530 | 530 | 530 | 530 | yes |
| gw100_75_H2O2 | 376 | 376 | 376 | 376 | yes |
| gw100_76_H2O | 222 | 222 | 222 | 222 | yes |
| gw100_77_CO2 | 462 | 462 | 462 | 462 | yes |
| gw100_78_CS2 | 469 | 468 | 468 | 468 | yes |
| gw100_79_OCS | 410 | 410 | 410 | 410 | yes |
| gw100_80_OCSe | 505 | 407 | 407 | 407 | yes |
| gw100_81_CO | 308 | 308 | 308 | 308 | yes |
| gw100_82_O3 | 462 | 462 | 462 | 462 | yes |
| gw100_83_SO2 | 410 | 410 | 410 | 410 | yes |
| gw100_84_BeO | 224 | 224 | 224 | 224 | yes |
| gw100_85_MgO | 281 | 281 | 281 | 281 | yes |
| gw100_86_C7H8 | 1350 | 1350 | 1350 | 1350 | yes |
| gw100_87_C8H10 | 1572 | 1572 | 1572 | 1572 | yes |
| gw100_88_C6F6 | 1848 | 1848 | 1848 | 1848 | yes |
| gw100_89_C6H5OH | 1282 | 1282 | 1282 | 1282 | yes |
| gw100_90_C6H5NH2 | 1316 | 1316 | 1316 | 1316 | yes |
| gw100_91_C5H5N | 1094 | 1094 | 1094 | 1094 | yes |
| gw100_92_guanine | 1864 | 1864 | 1864 | 1864 | yes |
| gw100_93_adenine | 1710 | 1710 | 1710 | 1710 | yes |
| gw100_94_cytosine | 1402 | 1402 | 1402 | 1402 | yes |
| gw100_95_thymine | 1590 | 1590 | 1590 | 1590 | yes |
| gw100_96_uracil | 1368 | 1368 | 1368 | 1368 | yes |
| gw100_97_urea | 752 | 752 | 752 | 752 | yes |
| gw100_98_Ag2 | 450 | 516 | 594 | 506 | yes |
| gw100_99_Cu2 | 550 | 488 | 592 | 592 | yes |
| p6775_2D_MoS2_aug-SZ2_k16_p3 | not finished | | | | |
| p6775_2D_MoS2_aug-SZ2_k16_p4 | not finished | | | | |
| p6775_2D_MoS2_aug-SZ2_k16_p5 | not finished | | | | |
| p6775_2D_MoS2_aug-TZ2_k16_p3 | not finished | | | | |
| p6775_2D_MoS2_aug-TZ2_k16_p4 | not finished | | | | |
| p6775_2D_MoS2_aug-TZ2_k16_p5 | not finished | | | | |
| p6775_2D_MoSe2_aug-SZ2_k16_p3 | not finished | | | | |
| p6775_2D_MoSe2_aug-SZ2_k16_p4 | not finished | | | | |
| p6775_2D_MoSe2_aug-SZ2_k16_p5 | not finished | | | | |
| p6775_2D_MoSe2_aug-TZ2_k16_p3 | not finished | | | | |
| p6775_2D_MoSe2_aug-TZ2_k16_p4 | not finished | | | | |
| p6775_2D_MoSe2_aug-TZ2_k16_p5 | not finished | | | | |
| p6775_2D_WS2_aug-SZ2_k16_p3 | not finished | | | | |
| p6775_2D_WS2_aug-SZ2_k16_p4 | not finished | | | | |
| p6775_2D_WS2_aug-SZ2_k16_p5 | not finished | | | | |
| p6775_2D_WS2_aug-TZ2_k16_p3 | not finished | | | | |
| p6775_2D_WS2_aug-TZ2_k16_p4 | not finished | | | | |
| p6775_2D_WS2_aug-TZ2_k16_p5 | not finished | | | | |
| p6775_2D_WSe2_aug-SZ2_k16_p3 | not finished | | | | |
| p6775_2D_WSe2_aug-SZ2_k16_p4 | not finished | | | | |
| p6775_2D_WSe2_aug-SZ2_k16_p5 | not finished | | | | |
| p6775_2D_WSe2_aug-TZ2_k16_p3 | not finished | | | | |
| p6775_2D_WSe2_aug-TZ2_k16_p4 | not finished | | | | |
| p6775_2D_WSe2_aug-TZ2_k16_p5 | not finished | | | | |
| p6775_AlP_aug-SZ2_p3 | not finished | | | | |
| p6775_AlP_aug-SZ2_p4 | not finished | | | | |
| p6775_AlP_aug-SZ2_p5 | not finished | | | | |
| p6775_AlP_aug-TZ2_p3 | not finished | | | | |
| p6775_AlP_aug-TZ2_p4 | not finished | | | | |
| p6775_AlP_aug-TZ2_p5 | not finished | | | | |
| p6775_BAs_aug-SZ2_p3 | not finished | | | | |
| p6775_BAs_aug-SZ2_p4 | not finished | | | | |
| p6775_BAs_aug-SZ2_p5 | not finished | | | | |
| p6775_BAs_aug-TZ2_p3 | not finished | | | | |
| p6775_BAs_aug-TZ2_p4 | not finished | | | | |
| p6775_BAs_aug-TZ2_p5 | not finished | | | | |
| p6775_CdTe_GTH_q20_q6_aug-SZ2_p3 | not finished | | | | |
| p6775_CdTe_GTH_q20_q6_aug-SZ2_p4 | not finished | | | | |
| p6775_CdTe_GTH_q20_q6_aug-SZ2_p5 | not finished | | | | |
| p6775_CdTe_GTH_q20_q6_aug-TZ2_p3 | not finished | | | | |
| p6775_CdTe_GTH_q20_q6_aug-TZ2_p4 | not finished | | | | |
| p6775_CdTe_GTH_q20_q6_aug-TZ2_p5 | not finished | | | | |
| p6775_GaAs_GTH_q21_q5_aug-SZ2_p3 | not finished | | | | |
| p6775_GaAs_GTH_q21_q5_aug-SZ2_p4 | not finished | | | | |
| p6775_GaAs_GTH_q21_q5_aug-SZ2_p5 | not finished | | | | |
| p6775_Ge_aug-SZ2_p3 | not finished | | | | |
| p6775_Ge_aug-SZ2_p4 | not finished | | | | |
| p6775_Ge_aug-SZ2_p5 | not finished | | | | |
| p6775_Ge_aug-TZ2_p3 | not finished | | | | |
| p6775_Ge_aug-TZ2_p4 | not finished | | | | |
| p6775_Ge_aug-TZ2_p5 | not finished | | | | |
| p6775_LiCl_aug-SZ2_p3 | not finished | | | | |
| p6775_LiCl_aug-SZ2_p4 | not finished | | | | |
| p6775_LiCl_aug-SZ2_p5 | not finished | | | | |
| p6775_LiCl_aug-TZ2_p3 | not finished | | | | |
| p6775_LiCl_aug-TZ2_p4 | not finished | | | | |
| p6775_LiCl_aug-TZ2_p5 | not finished | | | | |
| p6775_Si_aug-SZ2_p3 | not finished | | | | |
| p6775_Si_aug-SZ2_p4 | not finished | | | | |
| p6775_Si_aug-SZ2_p5 | not finished | | | | |
| p6775_Si_aug-TZ2_p3 | not finished | | | | |
| p6775_Si_aug-TZ2_p4 | not finished | | | | |
| p6775_Si_aug-TZ2_p5 | not finished | | | | |
