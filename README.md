# Kairos Out-of-Sample Proof & OpenTimestamps Witness Repository

This public append-only repository publishes **both** the unblinded out-of-sample decision ledger (`public_oos/`) **and** the real-time blinded anti-equivocation commitment chain (`witness_chain.jsonl`) for stream `KAIROS-SEAL-STREAM-20261203-A`.

## Independent Zero-Trust Verification (Clone & Run)

```bash
git clone https://github.com/OV3RK177/kairos-ots-witness.git
cd kairos-ots-witness
python3 verify_public_oos.py --ots-info --check-bitcoin-api
python3 verify_public_witness.py
```

## Published Artifacts

- Pre-registered winner lock (Day-4 addendum): [`public_oos/PREREGISTRATION_LOCK.json`](public_oos/PREREGISTRATION_LOCK.json)
- Frozen trial code & policy digests (`15/15` files): [`public_oos/SHA256SUMS.frozen`](public_oos/SHA256SUMS.frozen)
- Unblinded Merkle root chain & Bitcoin block hashes: [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)
- Bitcoin block confirmation log: [`public_oos/btc_confirmations.jsonl`](public_oos/btc_confirmations.jsonl)
- Hourly out-of-sample 22-arm decisions + Merkle inclusion proofs: [`public_oos/decisions/hourly_decisions.jsonl`](public_oos/decisions/hourly_decisions.jsonl)
- Intra-hour 30s risk watchdog decisions + Merkle inclusion proofs: [`public_oos/decisions/risk_decisions.jsonl`](public_oos/decisions/risk_decisions.jsonl)
- OpenTimestamps `.root` + `.root.ots` proofs & exact Merkle leaf TSVs: [`public_oos/ots/`](public_oos/ots) and [`public_oos/leaves/`](public_oos/leaves)
- Blinded anti-equivocation chain (`seq = 1..N`): [`witness_chain.jsonl`](witness_chain.jsonl) & [`WITNESS_SPEC.json`](WITNESS_SPEC.json)

---

# Kairos v6.1.1 Public Out-of-Sample Decision Leaderboard

> Frozen out-of-sample live shadow trial (`$1,000` starting equity per arm). Code, policy, pre-registered winner lock, hourly decision records, risk stops, unblinded SHA-256 Merkle roots, OpenTimestamps `.root.ots` proofs, and Bitcoin block header hashes are sealed automatically on every hourly tick and confirmation.

## 1. Pre-Registration & Code Freeze Proof

| Field | Value |
|---|---|
| Trial ID | `kairos-race-pace-shadow-20261203-v6.1.1-live-risk` |
| Witness Stream | `KAIROS-SEAL-STREAM-20261203-A` |
| Trial Start (UTC) | `2026-12-04T04:38:14+00:00` |
| 60-Day Gate (UTC) | `2027-02-02T00:00:00+00:00` |
| Pre-Selected Headline Arms | `kairos_real_v6_base` + `kairos_real_v6_stress` |
| Excluded Controls | All remaining 20 arms (`eligible_for_headline_promotion: false`) |
| Frozen Files (`15/15` SHA-256) | `SHA256SUMS.frozen` = `c1b473494b3d1791991383f797cba311fd616be018e366f6a7225ce54760487e` |
| Seals & Decisions Anchored | `385` Merkle seals (`384` BTC-confirmed), `471` hourly decisions, `19` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=384`) | Merkle `9912db96821d0b7896bb8e80d2ef0ffa577514bac625a3ffed8ebd4adbafea8c` -> BTC Block [981434](https://mempool.space/block/00000000000000000001c6dbceadafd63bfa1c29b6598de251e59b0ec1dd493c) (`00000000000000000001c6dbceadafd63bfa1c29b6598de251e59b0ec1dd493c`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `471` (`2026-12-24T14:23:25+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1221.34 | +22.13% | 14.49% | 1.000 | 255.59 | 1221.34 | 0.00 | 7.78 | 21.73 | 0 | 339 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1213.69 | +21.37% | 13.77% | 1.000 | 1162.59 | 1158.86 | 54.83 | 8.05 | 21.54 | 0 | 277 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1208.38 | +20.84% | 13.54% | 1.000 | 1143.77 | 1154.17 | 54.22 | 14.56 | 20.46 | 0 | 226 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1105.08 | +10.51% | 15.48% | 0.218 | 690.99 | 1105.08 | 0.00 | 4.37 | 11.20 | 0 | 339 | FALSE |
| 5 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1096.68 | +9.67% | 7.45% | 1.000 | 18402.08 | 0.00 | 1096.68 | 11.80 | 17.07 | 0 | 0 | FALSE |
| 6 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1090.71 | +9.07% | 12.68% | 1.000 | 1126.71 | 1035.88 | 54.83 | 4.20 | 18.74 | 0 | 346 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1084.34 | +8.43% | 16.26% | 0.242 | 1657.78 | 929.00 | 155.33 | 6.21 | 12.79 | 0 | 276 | FALSE |
| 8 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1079.62 | +7.96% | 13.38% | 0.304 | 1612.05 | 924.80 | 154.81 | 4.99 | 10.40 | 0 | 321 | FALSE |
| 9 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1078.23 | +7.82% | 16.51% | 0.218 | 1524.74 | 924.69 | 153.54 | 13.54 | 12.50 | 0 | 382 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1020.18 | +2.02% | 19.17% | 1.000 | 338.61 | 1020.18 | 0.00 | 20.86 | 16.97 | 0 | 257 | FALSE |
| 11 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1015.52 | +1.55% | 18.84% | 1.000 | 0.00 | 1015.52 | 0.00 | 8.45 | 11.52 | 0 | 0 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1013.29 | +1.33% | 17.13% | 1.000 | 1096.41 | 958.45 | 54.83 | 10.28 | 16.12 | 2 | 367 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1009.86 | +0.99% | 18.83% | 1.000 | 353.67 | 1009.86 | 0.00 | 12.25 | 15.70 | 0 | 217 | FALSE |
| 14 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 997.24 | -0.28% | 1.54% | 1.000 | 348.43 | 997.24 | 0.00 | 3.95 | 4.57 | 0 | 197 | FALSE |
| 15 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 982.63 | -1.74% | 19.44% | 1.000 | 326.48 | 982.63 | 0.00 | 21.70 | 15.08 | 0 | 252 | FALSE |
| 16 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 972.88 | -2.71% | 14.68% | 1.000 | 2504.87 | 972.88 | 0.00 | 35.51 | 10.44 | 0 | 92 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 954.21 | -4.58% | 25.34% | 1.000 | 305.63 | 954.21 | 0.00 | 10.56 | 14.71 | 0 | 265 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 877.70 | -12.23% | 31.67% | 1.000 | 284.17 | 877.70 | 0.00 | 9.46 | 11.94 | 0 | 286 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 849.08 | -15.09% | 26.06% | 1.000 | 275.34 | 849.08 | 0.00 | 7.63 | 11.51 | 0 | 269 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 768.41 | -23.16% | 26.67% | 1.000 | 0.00 | 768.41 | 0.00 | 12.81 | 5.01 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 753.18 | -24.68% | 27.14% | 1.000 | 0.00 | 753.18 | 0.00 | 5.25 | 6.12 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 361 | `2026-12-23T07:07:04Z` | 447 | `e5bc7327af76e1f57a7b904ca4f71ae778629cbe957e863e63b4da890cf76743` | 2.77 / 0.306 | [981285](https://mempool.space/block/00000000000000000000bcebb01b8de21d69ce02e6d6a65f90608143a95e223d) | `00000000000000000000bcebb01b8de21d69ce02e6d6a65f90608143a95e223d` |
| 362 | `2026-12-23T09:07:13Z` | 448 | `04109909cb7ad774d9648930a72157c3515ea02f40846561c6aeeca3a4b50f55` | 2.479 / 0.303 | [981298](https://mempool.space/block/000000000000000000007dd510d7f706ffce3eb02afa7a57a19a3b3204e8e8fd) | `000000000000000000007dd510d7f706ffce3eb02afa7a57a19a3b3204e8e8fd` |
| 363 | `2026-12-23T10:07:15Z` | 449 | `ecc04703fff297c2ec8a545028c16e1bcadf5940cfcec69592fc6941b0500b97` | 1.554 / 0.253 | [981302](https://mempool.space/block/000000000000000000016e8eae0e17984b11c82a15344daaf7af98ab6ba54f5f) | `000000000000000000016e8eae0e17984b11c82a15344daaf7af98ab6ba54f5f` |
| 364 | `2026-12-23T11:07:02Z` | 450 | `bcedcc28ada0a7aae679d34959cd6cd4c433ea504ee1e08190b125cbf0d5de18` | 0.799 / 0.074 | [981310](https://mempool.space/block/00000000000000000001fe1082397c799ddb6e8ba04a8bb286c18b8d3b74e639) | `00000000000000000001fe1082397c799ddb6e8ba04a8bb286c18b8d3b74e639` |
| 365 | `2026-12-23T12:06:51Z` | 451 | `53aca4c316c4291b4e25ffd29d8f4849586ab76b5ee41990425e4d57e94e3cee` | 1.14 / 0.356 | [981310](https://mempool.space/block/00000000000000000001fe1082397c799ddb6e8ba04a8bb286c18b8d3b74e639) | `00000000000000000001fe1082397c799ddb6e8ba04a8bb286c18b8d3b74e639` |
| 366 | `2026-12-23T13:07:08Z` | 452 | `3bb430fff8ae50548f3b2d8d4a5aaa6f039270b13495efada93c17474e0e1d78` | 1.577 / 0.151 | [981310](https://mempool.space/block/00000000000000000001fe1082397c799ddb6e8ba04a8bb286c18b8d3b74e639) | `00000000000000000001fe1082397c799ddb6e8ba04a8bb286c18b8d3b74e639` |
| 367 | `2026-12-23T14:06:52Z` | 453 | `d8947febcf84df9054756e6bae55b0111777dff38451d81357051c99d0d4c3b7` | 1.116 / 0.101 | [981317](https://mempool.space/block/00000000000000000000f6f691593b5877f0e4f1554dcc3bc6882e725949902d) | `00000000000000000000f6f691593b5877f0e4f1554dcc3bc6882e725949902d` |
| 368 | `2026-12-23T15:06:50Z` | 454 | `b27d8efed99638c273328f0193809f7db4d5e547b5a76e35a8093189b81d7f80` | 2.682 / 0.169 | [981319](https://mempool.space/block/00000000000000000001b5de86ee668b9dc823a7b276027e63519d1802d0a839) | `00000000000000000001b5de86ee668b9dc823a7b276027e63519d1802d0a839` |
| 369 | `2026-12-23T16:07:13Z` | 455 | `1b1ee281100d4875ca0596306df833741c1eb77e52148a39e44f29a9040f23e9` | 6.423 / 0.405 | [981328](https://mempool.space/block/000000000000000000020cbc66e0e8b4ec492fb218f36ca295158941686a24c5) | `000000000000000000020cbc66e0e8b4ec492fb218f36ca295158941686a24c5` |
| 370 | `2026-12-23T17:10:11Z` | 456 | `2116c9f7afaecf425d53a548943945b154dd152b4c5c2edb893102bb49693e94` | 3.183 / 0.061 | [981332](https://mempool.space/block/0000000000000000000002a5beb1e48824d5019623462edd12c3b82c582758c0) | `0000000000000000000002a5beb1e48824d5019623462edd12c3b82c582758c0` |
| 371 | `2026-12-23T18:07:13Z` | 457 | `86266bca108e2b621075e1fa8ec686fc00894a76e839bae8b0cb5a159e302fce` | 1.904 / 0.214 | [981335](https://mempool.space/block/0000000000000000000096fd238d7a0794640e866957b4e81d4cfe1d4815f73a) | `0000000000000000000096fd238d7a0794640e866957b4e81d4cfe1d4815f73a` |
| 372 | `2026-12-23T20:13:32Z` | 458 | `76f7b62d2d6078e42795b062a980b2144b20a373253bd749489f26a44bddaf0c` | 1.475 / 0.118 | [981347](https://mempool.space/block/000000000000000000002980d30acf2d0a652c6a4c08beb91af93e588d8cf6a9) | `000000000000000000002980d30acf2d0a652c6a4c08beb91af93e588d8cf6a9` |
| 373 | `2026-12-23T21:06:48Z` | 459 | `ef31e9cf0e97aabed417d8410b9be1d7938240a41de0c853431fd21b093be078` | 9.52 / 0.03 | [981347](https://mempool.space/block/000000000000000000002980d30acf2d0a652c6a4c08beb91af93e588d8cf6a9) | `000000000000000000002980d30acf2d0a652c6a4c08beb91af93e588d8cf6a9` |
| 374 | `2026-12-23T22:07:07Z` | 460 | `7f11b6d9cfbd6509de6f19e0f9d8e52142b85ecec32824a96f41d0b86019f421` | 2.115 / 0.0 | [981356](https://mempool.space/block/00000000000000000000793c868d9fd19e3238974b77a7f8f566e5e1dd4cef29) | `00000000000000000000793c868d9fd19e3238974b77a7f8f566e5e1dd4cef29` |
| 375 | `2026-12-24T04:49:03Z` | 461 | `01aa4164926ac656b134bcb79a6de3a6dd2f47c468f1ff97a5896f8553153e78` | 0.94 / 0.003 | [981394](https://mempool.space/block/00000000000000000001f2cb93f06db41198bf63f5c566388cdc0786e625f829) | `00000000000000000001f2cb93f06db41198bf63f5c566388cdc0786e625f829` |
| 376 | `2026-12-24T05:06:51Z` | 462 | `3764f5c3a852dfd3fd9d02e39466f2f285b9dd6f839e4e7b87c248a6d70684e1` | 0.445 / 0.029 | [981399](https://mempool.space/block/00000000000000000000f86b9b48905180063a81e8cdd04df0793c4750b5c969) | `00000000000000000000f86b9b48905180063a81e8cdd04df0793c4750b5c969` |
| 377 | `2026-12-24T06:07:11Z` | 463 | `b76bdedbb7009a494e5e85bdeb4cb52ce29dc03ae480291704b6127af61163dc` | 1.417 / 0.253 | [981402](https://mempool.space/block/00000000000000000001edd72438ee37c59ad50ca2d163c2fc45f0c5a1660dcb) | `00000000000000000001edd72438ee37c59ad50ca2d163c2fc45f0c5a1660dcb` |
| 378 | `2026-12-24T07:10:17Z` | 464 | `d95aecf453cecb8734f2ced6a15d2ee13f4fe31cf32a953063dd9e90390eaa7a` | 0.778 / 0.212 | [981411](https://mempool.space/block/0000000000000000000027af7ff49f12684d41121b8140d2b21c75507b762729) | `0000000000000000000027af7ff49f12684d41121b8140d2b21c75507b762729` |
| 379 | `2026-12-24T08:07:01Z` | 465 | `6143b676ec2bb730e412a3dcc882a4fd1fb6f7753344298dd2bb7a9e29a83c10` | 3.517 / 0.202 | [981414](https://mempool.space/block/000000000000000000010d83871a036f765c1f74564e204b2b8681856b1c0bcf) | `000000000000000000010d83871a036f765c1f74564e204b2b8681856b1c0bcf` |
| 380 | `2026-12-24T09:10:30Z` | 466 | `14ee1eb03aa733f29a856069a1aabccbc852b0ecb701d0a8ea0482b7af5c72ac` | 3.705 / 0.392 | [981420](https://mempool.space/block/000000000000000000011110e47416039bd7ca857a4447375bd3fe1df3274b86) | `000000000000000000011110e47416039bd7ca857a4447375bd3fe1df3274b86` |
| 381 | `2026-12-24T10:07:15Z` | 467 | `11424a3fc24266edc74766f708ba2c7e2853981596d35a6fe8531cb0d8b73095` | 3.04 / 0.089 | [981427](https://mempool.space/block/00000000000000000001e49cf245b8d0bb3218e2ebed6de595fbc3e9c728b466) | `00000000000000000001e49cf245b8d0bb3218e2ebed6de595fbc3e9c728b466` |
| 382 | `2026-12-24T11:07:09Z` | 468 | `3e4f244c4c7cdd9824b3d251892a5a886e84be37d4c182b1283ac466c741f705` | 1.401 / 0.195 | [981434](https://mempool.space/block/00000000000000000001c6dbceadafd63bfa1c29b6598de251e59b0ec1dd493c) | `00000000000000000001c6dbceadafd63bfa1c29b6598de251e59b0ec1dd493c` |
| 383 | `2026-12-24T12:06:52Z` | 469 | `f9bd7e4657200a30d9c914b0a2e1edcd51e14ee9ec310ecb710a43c7526be9f2` | 1.257 / 0.213 | [981434](https://mempool.space/block/00000000000000000001c6dbceadafd63bfa1c29b6598de251e59b0ec1dd493c) | `00000000000000000001c6dbceadafd63bfa1c29b6598de251e59b0ec1dd493c` |
| 384 | `2026-12-24T13:07:00Z` | 470 | `9912db96821d0b7896bb8e80d2ef0ffa577514bac625a3ffed8ebd4adbafea8c` | 0.27 / 0.076 | [981434](https://mempool.space/block/00000000000000000001c6dbceadafd63bfa1c29b6598de251e59b0ec1dd493c) | `00000000000000000001c6dbceadafd63bfa1c29b6598de251e59b0ec1dd493c` |
| 385 | `2026-12-24T14:23:31Z` | 471 | `9ca3b263bfda2c79c0abc593ec2b0cfa11511f7a54464382af4e49a9d342dc61` | 1.704 / 0.113 | pending | `stamped_to_ots_calendars_pending_block` |


