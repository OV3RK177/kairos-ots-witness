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
| Seals & Decisions Anchored | `495` Merkle seals (`495` BTC-confirmed), `581` hourly decisions, `19` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=495`) | Merkle `74828a7d948814a4c592f8a21fc83d870cb76f7bb28f9acc825b6f52059acc60` -> BTC Block [982146](https://mempool.space/block/0000000000000000000141086077f1345bac2622a3e064eea1da1710a865da4e) (`0000000000000000000141086077f1345bac2622a3e064eea1da1710a865da4e`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `581` (`2026-12-29T10:13:45+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1224.38 | +22.44% | 14.49% | 1.000 | 387.79 | 1224.38 | 0.00 | 8.97 | 22.25 | 0 | 377 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1217.14 | +21.71% | 13.77% | 1.000 | 1088.89 | 1161.54 | 55.60 | 9.34 | 22.25 | 0 | 321 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1213.35 | +21.33% | 13.54% | 1.000 | 1067.10 | 1158.50 | 54.85 | 16.19 | 21.20 | 0 | 265 | FALSE |
| 4 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1112.12 | +11.21% | 7.45% | 1.000 | 14604.14 | 0.00 | 1112.12 | 14.29 | 21.56 | 0 | 0 | FALSE |
| 5 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1094.92 | +9.49% | 16.05% | 0.169 | 533.95 | 1094.92 | 0.00 | 4.85 | 11.85 | 0 | 451 | FALSE |
| 6 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1093.49 | +9.35% | 12.68% | 1.000 | 1050.14 | 1037.89 | 55.60 | 5.46 | 19.39 | 0 | 390 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1071.91 | +7.19% | 16.96% | 0.182 | 1129.95 | 916.01 | 155.90 | 6.91 | 13.69 | 0 | 381 | FALSE |
| 8 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1068.62 | +6.86% | 13.89% | 0.247 | 1176.46 | 913.28 | 155.35 | 5.68 | 11.35 | 0 | 429 | FALSE |
| 9 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1067.38 | +6.74% | 17.21% | 0.166 | 1054.66 | 913.43 | 153.95 | 14.96 | 13.31 | 0 | 503 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1031.41 | +3.14% | 19.17% | 1.000 | 434.66 | 1031.41 | 0.00 | 23.31 | 19.13 | 0 | 323 | FALSE |
| 11 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1025.58 | +2.56% | 18.83% | 1.000 | 431.97 | 1025.58 | 0.00 | 13.97 | 17.77 | 0 | 276 | FALSE |
| 12 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1023.65 | +2.37% | 15.18% | 1.000 | 3555.32 | 1023.65 | 0.00 | 41.96 | 13.48 | 0 | 132 | FALSE |
| 13 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1018.51 | +1.85% | 18.84% | 1.000 | 0.00 | 1018.51 | 0.00 | 9.36 | 11.37 | 0 | 0 | FALSE |
| 14 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1015.70 | +1.57% | 17.13% | 1.000 | 997.24 | 960.10 | 55.61 | 11.52 | 16.75 | 2 | 419 | FALSE |
| 15 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1010.18 | +1.02% | 1.54% | 1.000 | 416.33 | 1010.18 | 0.00 | 4.76 | 6.75 | 0 | 251 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 993.59 | -0.64% | 19.44% | 1.000 | 418.45 | 993.59 | 0.00 | 24.08 | 17.16 | 0 | 311 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 969.56 | -3.04% | 25.34% | 1.000 | 398.87 | 969.56 | 0.00 | 12.15 | 16.63 | 0 | 340 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 892.02 | -10.80% | 31.67% | 1.000 | 331.05 | 892.02 | 0.00 | 10.88 | 13.71 | 0 | 364 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 862.94 | -13.71% | 26.06% | 1.000 | 319.48 | 862.94 | 0.00 | 8.99 | 13.23 | 0 | 353 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 768.99 | -23.10% | 26.67% | 1.000 | 0.00 | 768.99 | 0.00 | 13.60 | 4.95 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 754.16 | -24.58% | 27.14% | 1.000 | 0.00 | 754.16 | 0.00 | 5.52 | 6.08 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 471 | `2026-12-28T08:06:49Z` | 557 | `42b8306a6bea2618df234a9e542363ae28af7e5e3965fb52c98d9a94635c62db` | 0.22 / 0.288 | [981967](https://mempool.space/block/00000000000000000000841c49ae5b5faf47ef1d36943a1a37f11aa9b2106b88) | `00000000000000000000841c49ae5b5faf47ef1d36943a1a37f11aa9b2106b88` |
| 472 | `2026-12-28T09:07:09Z` | 558 | `ca61689729b658f2a8016fb30b0e23ce721cd28a1abfebd08fdaa28d5fdf10e1` | 1.547 / 0.243 | [981979](https://mempool.space/block/00000000000000000000c6bfad3cc38d0f0d4b3a0fcfc4325a949861b2dc6084) | `00000000000000000000c6bfad3cc38d0f0d4b3a0fcfc4325a949861b2dc6084` |
| 473 | `2026-12-28T10:07:00Z` | 559 | `2a6fb51350939653b594b068ac021c339c361e486fc51fe1b4d1cf07a7af4203` | 1.136 / 0.163 | [981988](https://mempool.space/block/000000000000000000005140027a3acf78c6eab2f358a3c5831541480c446af6) | `000000000000000000005140027a3acf78c6eab2f358a3c5831541480c446af6` |
| 474 | `2026-12-28T11:56:05Z` | 560 | `77f4d3273cb5f2af47b04e5b4f140c5528542a48bef50c476afba1fdac9356f4` | 1.098 / 0.362 | [981999](https://mempool.space/block/00000000000000000001b6965b699f8d69c8b9905bc1ed3f23f25695a86baa61) | `00000000000000000001b6965b699f8d69c8b9905bc1ed3f23f25695a86baa61` |
| 475 | `2026-12-28T12:07:16Z` | 561 | `ccd91e3fff00ab0cff9e9ed0b066ea203b543b4b95cf48f713e81b76135c0d58` | 0.819 / 0.231 | [982000](https://mempool.space/block/00000000000000000000dea3e0668461cba49229f0f2a1fe75e15c04b7c7ad70) | `00000000000000000000dea3e0668461cba49229f0f2a1fe75e15c04b7c7ad70` |
| 476 | `2026-12-28T13:07:08Z` | 562 | `dbdebdc617b32191559c28e5e97958b7ed56cc8b613ce2c1e70060f26b8fe90e` | 0.989 / 0.436 | [982005](https://mempool.space/block/00000000000000000001dfc5bfbcfa87080d145adc35c579ca10a22eacb65390) | `00000000000000000001dfc5bfbcfa87080d145adc35c579ca10a22eacb65390` |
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


