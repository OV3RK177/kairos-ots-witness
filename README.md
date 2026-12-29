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
| Seals & Decisions Anchored | `501` Merkle seals (`499` BTC-confirmed), `587` hourly decisions, `19` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=499`) | Merkle `ac6ab12fb3f02a83db6008016ad0313c11f3ee87f9cd342784f1d16599a2a406` -> BTC Block [982180](https://mempool.space/block/000000000000000000003640b3806fd83b07f9892f987867e0ec06f71a858aff) (`000000000000000000003640b3806fd83b07f9892f987867e0ec06f71a858aff`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `587` (`2026-12-29T16:07:13+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1291.77 | +29.18% | 14.49% | 1.000 | 2919.77 | 1291.77 | 0.00 | 10.14 | 22.08 | 0 | 377 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1284.64 | +28.46% | 13.77% | 1.000 | 3627.40 | 1228.85 | 55.80 | 10.51 | 22.08 | 0 | 321 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1246.81 | +24.68% | 13.54% | 1.000 | 2276.32 | 1191.77 | 55.04 | 17.35 | 21.11 | 0 | 265 | FALSE |
| 4 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1160.27 | +16.03% | 12.68% | 1.000 | 3578.00 | 1104.47 | 55.80 | 6.62 | 19.23 | 0 | 390 | FALSE |
| 5 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1115.99 | +11.60% | 7.45% | 1.000 | 14604.14 | 0.00 | 1115.99 | 14.29 | 21.56 | 0 | 0 | FALSE |
| 6 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1095.72 | +9.57% | 16.05% | 0.169 | 527.45 | 1095.72 | 0.00 | 4.85 | 11.88 | 0 | 451 | FALSE |
| 7 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1074.65 | +7.47% | 17.13% | 1.000 | 3201.43 | 1018.85 | 55.80 | 12.53 | 16.60 | 2 | 419 | FALSE |
| 8 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1072.93 | +7.29% | 16.96% | 0.182 | 1122.96 | 916.88 | 156.04 | 6.91 | 13.73 | 0 | 381 | FALSE |
| 9 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1069.80 | +6.98% | 13.89% | 0.247 | 1168.74 | 914.31 | 155.49 | 5.68 | 11.39 | 0 | 429 | FALSE |
| 10 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1068.30 | +6.83% | 17.21% | 0.166 | 1048.29 | 914.21 | 154.09 | 14.96 | 13.34 | 0 | 503 | FALSE |
| 11 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1065.43 | +6.54% | 19.17% | 1.000 | 1639.22 | 1065.43 | 0.00 | 24.47 | 19.05 | 0 | 323 | FALSE |
| 12 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1060.46 | +6.05% | 18.83% | 1.000 | 1625.62 | 1060.46 | 0.00 | 14.55 | 17.69 | 0 | 276 | FALSE |
| 13 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1051.21 | +5.12% | 18.84% | 1.000 | 1307.04 | 1051.21 | 0.00 | 9.93 | 11.29 | 0 | 0 | FALSE |
| 14 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1037.67 | +3.77% | 15.18% | 1.000 | 3533.88 | 1037.67 | 0.00 | 41.96 | 13.45 | 0 | 132 | FALSE |
| 15 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 1029.11 | +2.91% | 25.34% | 1.000 | 2596.84 | 1029.11 | 0.00 | 13.17 | 16.49 | 0 | 340 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 1026.27 | +2.63% | 19.44% | 1.000 | 1574.91 | 1026.27 | 0.00 | 25.20 | 17.08 | 0 | 311 | FALSE |
| 17 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1012.35 | +1.24% | 1.54% | 1.000 | 413.71 | 1012.35 | 0.00 | 4.76 | 6.76 | 0 | 251 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 917.21 | -8.28% | 31.67% | 1.000 | 1140.98 | 917.21 | 0.00 | 11.28 | 13.65 | 0 | 364 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 887.34 | -11.27% | 26.06% | 1.000 | 1103.09 | 887.34 | 0.00 | 9.38 | 13.17 | 0 | 353 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 780.02 | -22.00% | 26.67% | 1.000 | 452.66 | 780.02 | 0.00 | 13.99 | 4.92 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 762.10 | -23.79% | 27.14% | 1.000 | 315.58 | 762.10 | 0.00 | 5.66 | 6.06 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 477 | `2026-12-28T14:20:08Z` | 563 | `3a593bf301e88dd7d8b8bfc2958385f7862c627bd5f0f0528e1d3a0d372a77ca` | 4.846 / 0.431 | [982015](https://mempool.space/block/00000000000000000001051b69770ade19c6f807ed7cf8d36f862fd91556c60b) | `00000000000000000001051b69770ade19c6f807ed7cf8d36f862fd91556c60b` |
| 478 | `2026-12-28T15:07:05Z` | 564 | `f2ee6456ac03472190a22df7691e373c8184480309732ee69bc7261ffd3e206c` | 1.948 / 0.424 | [982023](https://mempool.space/block/00000000000000000000ec426df2ab5de6e71cff4b291048647e36cef93a5994) | `00000000000000000000ec426df2ab5de6e71cff4b291048647e36cef93a5994` |
| 479 | `2026-12-28T16:10:06Z` | 565 | `64d6746057707d0b6341a630936bd81d7059454764da5398a04aa50d27d445ce` | 2.253 / 0.057 | [982033](https://mempool.space/block/000000000000000000013a3d445805f4f18804929181ae3819b45a984d60e07e) | `000000000000000000013a3d445805f4f18804929181ae3819b45a984d60e07e` |
| 480 | `2026-12-28T17:06:49Z` | 566 | `43375dfeaf6802b9f5aec098e6c1a269d7fa4b411de7b3d6b93271ee0da970ae` | 2.746 / 0.037 | [982035](https://mempool.space/block/00000000000000000001c48b0ca1c1c150d0fdee02ba69737c725eba85b48037) | `00000000000000000001c48b0ca1c1c150d0fdee02ba69737c725eba85b48037` |
| 481 | `2026-12-28T18:07:11Z` | 567 | `3360ed1c9bb0638a917c91fce599540c8cd0e786b811d914980d1f973a734008` | 0.556 / 0.082 | [982046](https://mempool.space/block/000000000000000000011720d1d84dd2f5f7b71cca8ee54248e68ae2ceba3e1f) | `000000000000000000011720d1d84dd2f5f7b71cca8ee54248e68ae2ceba3e1f` |
| 482 | `2026-12-28T19:52:29Z` | 568 | `2e3ee32e8e78f579cd9aa4eff78a85c6c4646cc770332b6125ca617ac344a8c2` | 1.105 / 0.101 | [982056](https://mempool.space/block/000000000000000000021da5af977b6c9fdf045032d5a6b909854c156aff238e) | `000000000000000000021da5af977b6c9fdf045032d5a6b909854c156aff238e` |
| 483 | `2026-12-28T20:07:18Z` | 569 | `d84848ea3a18ec44d4aafe99f4496d2c98e128a7d0413b1d0c9f6e3bf56f8c77` | 5.601 / 0.173 | [982058](https://mempool.space/block/00000000000000000000a2a703c4d9303c428b95e5d18de80367caea93e23334) | `00000000000000000000a2a703c4d9303c428b95e5d18de80367caea93e23334` |
| 484 | `2026-12-28T21:19:47Z` | 570 | `8b1ad2441f6bbd17b73658184dd8c40f9420f8e8e4394bc7baf4acde40f1b9d7` | 0.831 / 0.0 | [982068](https://mempool.space/block/00000000000000000001da3f6166db3aeee6efec945a05ce7a20264f08075df7) | `00000000000000000001da3f6166db3aeee6efec945a05ce7a20264f08075df7` |
| 485 | `2026-12-28T22:43:03Z` | 571 | `69f61a88d8bc8b8d95ae0f02839b671c6643829772c43b41a1d40ef812e46185` | 0.782 / 0.059 | [982074](https://mempool.space/block/0000000000000000000094f28b5eb99f41053de82717d7d9b565b591dcac2af9) | `0000000000000000000094f28b5eb99f41053de82717d7d9b565b591dcac2af9` |
| 486 | `2026-12-28T23:10:18Z` | 572 | `c688279dc90d9661786ffe196a48a6787429e75b556d38eadd29b0c9b594fe3e` | 1.282 / 0.0 | [982077](https://mempool.space/block/00000000000000000001861820ef1aedcccc8c56db5ae4c04837f18f60e4fecc) | `00000000000000000001861820ef1aedcccc8c56db5ae4c04837f18f60e4fecc` |
| 487 | `2026-12-29T00:09:07Z` | 573 | `71e4a65448e9697aa0bd6e725c3cf4c01d1db77de55758fe7b801118e9e88d06` | 2.328 / 0.114 | [982082](https://mempool.space/block/000000000000000000017970ca569beacb1d7e0ff0b2018ef93a5bbac5fc3230) | `000000000000000000017970ca569beacb1d7e0ff0b2018ef93a5bbac5fc3230` |
| 488 | `2026-12-29T01:07:00Z` | 574 | `3949363b9faac3016b1cecd91e52499484aac6135d9ad902ff7c9c2a9908bc93` | 1.841 / 0.276 | [982091](https://mempool.space/block/000000000000000000012873ab704ffda02e19d013699b88e9970fd534603474) | `000000000000000000012873ab704ffda02e19d013699b88e9970fd534603474` |
| 489 | `2026-12-29T02:06:58Z` | 575 | `6923a6f5f17ab2a0a5bb6ee96474af180077db34ea7601260431f3cc3dd46599` | 0.406 / 0.372 | [982091](https://mempool.space/block/000000000000000000012873ab704ffda02e19d013699b88e9970fd534603474) | `000000000000000000012873ab704ffda02e19d013699b88e9970fd534603474` |
| 490 | `2026-12-29T03:06:59Z` | 576 | `b45b3760c236919d827efb9a90ed36c8b4b73e744ac6e1b78c6e0a143008fef3` | 0.851 / 0.197 | [982101](https://mempool.space/block/00000000000000000000b440fde5505a9458c53fd3f045f883f5394f96bc7caf) | `00000000000000000000b440fde5505a9458c53fd3f045f883f5394f96bc7caf` |
| 491 | `2026-12-29T04:16:44Z` | 577 | `aa552571948698313e113de628152a8ee21948f85baecedc8507ad16ec7db62d` | 1.144 / 0.019 | [982110](https://mempool.space/block/0000000000000000000208b52289541e2d183c12c9ec691248667fdf18e0d582) | `0000000000000000000208b52289541e2d183c12c9ec691248667fdf18e0d582` |
| 492 | `2026-12-29T05:06:50Z` | 578 | `ba19dca3c01e5e085598b3f44a0a9a0729f68b1f027f0b92fdc47543867eb97b` | 1.899 / 0.206 | [982110](https://mempool.space/block/0000000000000000000208b52289541e2d183c12c9ec691248667fdf18e0d582) | `0000000000000000000208b52289541e2d183c12c9ec691248667fdf18e0d582` |
| 493 | `2026-12-29T08:07:03Z` | 579 | `31112d138ccd262647a17a855368dab436390b5a727de1f2387b1e011b3bf4bd` | 3.429 / 0.736 | [982134](https://mempool.space/block/000000000000000000009bf5335bceccbd491bab3b6b8540398ca861f4c01902) | `000000000000000000009bf5335bceccbd491bab3b6b8540398ca861f4c01902` |
| 494 | `2026-12-29T09:06:53Z` | 580 | `314d218c2e6ce35167246a8a91087f1c65ffcd9d3af0af344ca26fdc0ce4be28` | 2.979 / 0.683 | [982142](https://mempool.space/block/0000000000000000000014756be6d2a6d96e0e8f148834100431514e3cf72738) | `0000000000000000000014756be6d2a6d96e0e8f148834100431514e3cf72738` |
| 495 | `2026-12-29T10:13:48Z` | 581 | `74828a7d948814a4c592f8a21fc83d870cb76f7bb28f9acc825b6f52059acc60` | 1.143 / 0.22 | [982146](https://mempool.space/block/0000000000000000000141086077f1345bac2622a3e064eea1da1710a865da4e) | `0000000000000000000141086077f1345bac2622a3e064eea1da1710a865da4e` |
| 496 | `2026-12-29T11:07:09Z` | 582 | `7232510f9aec2705d965d008275d873d6c47be5ffcd6ac52cb4808261b67a351` | 1.088 / 0.408 | [982158](https://mempool.space/block/000000000000000000017ad393b7dbafec84a3a49bcd4d2068499e5a020350fb) | `000000000000000000017ad393b7dbafec84a3a49bcd4d2068499e5a020350fb` |
| 497 | `2026-12-29T12:07:09Z` | 583 | `59a9e089abd4976537d953c36b96d00a3195afb028f419baf2d435cbfa026e28` | 4.419 / 0.122 | [982168](https://mempool.space/block/00000000000000000000e68b7edbfff3ac3a75475803c91023626622af962ad2) | `00000000000000000000e68b7edbfff3ac3a75475803c91023626622af962ad2` |
| 498 | `2026-12-29T13:06:53Z` | 584 | `34fd578acc883d1807f191e895a678ec240cbff26b9bdd1e3d5191684d68b8f3` | 1.858 / 0.132 | [982171](https://mempool.space/block/0000000000000000000197811a53d541fca6e40b5a758fadc682b94352820130) | `0000000000000000000197811a53d541fca6e40b5a758fadc682b94352820130` |
| 499 | `2026-12-29T14:07:25Z` | 585 | `ac6ab12fb3f02a83db6008016ad0313c11f3ee87f9cd342784f1d16599a2a406` | 1.534 / 0.931 | [982180](https://mempool.space/block/000000000000000000003640b3806fd83b07f9892f987867e0ec06f71a858aff) | `000000000000000000003640b3806fd83b07f9892f987867e0ec06f71a858aff` |
| 500 | `2026-12-29T15:10:36Z` | 586 | `48c33383b6b01ad2b016d61a4c3c43eefbc13e9b9a16bd8cefb8fc4f053ac0fc` | 3.423 / 1.15 | pending | `stamped_to_ots_calendars_pending_block` |
| 501 | `2026-12-29T16:07:15Z` | 587 | `334e0586ccbbfc5b90a600ca6891ce81f164b30a8100e6c800fce6700aca2b90` | 1.87 / 0.57 | pending | `stamped_to_ots_calendars_pending_block` |


