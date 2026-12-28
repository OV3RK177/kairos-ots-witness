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
| Seals & Decisions Anchored | `468` Merkle seals (`466` BTC-confirmed), `554` hourly decisions, `19` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=466`) | Merkle `755b76731b019ee1cb9be5f9951cf827020a32842c7aa9e3520edd47d84b1ede` -> BTC Block [981931](https://mempool.space/block/0000000000000000000066d45ba132226340770ea8bf1f827f3a789c1e6be015) (`0000000000000000000066d45ba132226340770ea8bf1f827f3a789c1e6be015`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `554` (`2026-12-28T05:06:44+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1230.21 | +23.02% | 14.49% | 1.000 | 1318.22 | 1230.21 | 0.00 | 8.43 | 22.08 | 0 | 371 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1223.60 | +22.36% | 13.77% | 1.000 | 2204.14 | 1168.03 | 55.58 | 8.76 | 22.02 | 0 | 312 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1212.08 | +21.21% | 13.54% | 1.000 | 1669.03 | 1157.22 | 54.87 | 15.52 | 20.94 | 0 | 258 | FALSE |
| 4 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1111.60 | +11.16% | 7.45% | 1.000 | 18213.74 | 0.00 | 1111.60 | 13.49 | 20.02 | 0 | 0 | FALSE |
| 5 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1101.05 | +10.10% | 12.68% | 1.000 | 2174.58 | 1045.47 | 55.58 | 4.89 | 19.18 | 0 | 382 | FALSE |
| 6 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1096.62 | +9.66% | 15.97% | 0.164 | 359.67 | 1096.62 | 0.00 | 4.73 | 11.68 | 0 | 432 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1075.36 | +7.54% | 16.83% | 0.182 | 1123.97 | 919.48 | 155.88 | 6.71 | 13.45 | 0 | 347 | FALSE |
| 8 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1070.36 | +7.04% | 13.89% | 0.238 | 1120.51 | 915.03 | 155.33 | 5.51 | 11.09 | 0 | 412 | FALSE |
| 9 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1069.40 | +6.94% | 17.14% | 0.161 | 1033.42 | 915.44 | 153.96 | 14.60 | 13.09 | 0 | 483 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1026.72 | +2.67% | 19.17% | 1.000 | 878.09 | 1026.72 | 0.00 | 22.55 | 18.93 | 0 | 309 | FALSE |
| 11 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1026.55 | +2.65% | 18.84% | 1.000 | 1016.52 | 1026.55 | 0.00 | 8.90 | 11.50 | 0 | 0 | FALSE |
| 12 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1024.43 | +2.44% | 18.83% | 1.000 | 1388.20 | 1024.43 | 0.00 | 13.36 | 17.63 | 0 | 263 | FALSE |
| 13 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1023.95 | +2.40% | 17.13% | 1.000 | 2137.41 | 968.37 | 55.58 | 10.95 | 16.54 | 2 | 409 | FALSE |
| 14 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1000.86 | +0.09% | 1.54% | 1.000 | 466.71 | 1000.86 | 0.00 | 4.61 | 6.50 | 0 | 238 | FALSE |
| 15 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 989.33 | -1.07% | 19.44% | 1.000 | 862.58 | 989.33 | 0.00 | 23.33 | 16.97 | 0 | 299 | FALSE |
| 16 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 969.70 | -3.03% | 25.34% | 1.000 | 1300.99 | 969.70 | 0.00 | 11.56 | 16.50 | 0 | 324 | FALSE |
| 17 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 965.70 | -3.43% | 14.84% | 1.000 | 3367.56 | 965.70 | 0.00 | 40.66 | 12.81 | 0 | 122 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 891.77 | -10.82% | 31.67% | 1.000 | 1146.53 | 891.77 | 0.00 | 10.36 | 13.58 | 0 | 346 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 862.69 | -13.73% | 26.06% | 1.000 | 1109.30 | 862.69 | 0.00 | 8.50 | 13.10 | 0 | 333 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 772.89 | -22.71% | 26.67% | 1.000 | 440.85 | 772.89 | 0.00 | 13.20 | 5.00 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 756.48 | -24.35% | 27.14% | 1.000 | 302.06 | 756.48 | 0.00 | 5.39 | 6.12 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 444 | `2026-12-27T04:07:08Z` | 530 | `ad8bae55edfcb8477524bdf1ca7348555378e71819b99b0169ccb789234fce86` | 2.145 / 0.0 | [981793](https://mempool.space/block/0000000000000000000098aa73c79af2c6f98e63745925fbc1cb752d16e9ebd5) | `0000000000000000000098aa73c79af2c6f98e63745925fbc1cb752d16e9ebd5` |
| 445 | `2026-12-27T05:06:50Z` | 531 | `570e358df3580d50527816984dfa3af20dc8afe7ec82c5dee47c4d809b35f527` | 0.686 / 0.0 | [981793](https://mempool.space/block/0000000000000000000098aa73c79af2c6f98e63745925fbc1cb752d16e9ebd5) | `0000000000000000000098aa73c79af2c6f98e63745925fbc1cb752d16e9ebd5` |
| 446 | `2026-12-27T06:07:04Z` | 532 | `902f93e5540284c03a635200087d5d00894381f3624d2456e16c6f7f8f8fda5d` | 0.53 / 0.0 | [981802](https://mempool.space/block/000000000000000000006b774861c1062bc142dda6f87fac8aab99754bdb54fd) | `000000000000000000006b774861c1062bc142dda6f87fac8aab99754bdb54fd` |
| 447 | `2026-12-27T07:07:11Z` | 533 | `f0665be36492dc40940aefff45c9eb45ddd5adbf4f96ef570cd6218b1af53ed0` | 1.634 / 0.0 | [981805](https://mempool.space/block/000000000000000000001b539e38e6a4b1dcefac4bbc44acc6e2ff9b942cc93f) | `000000000000000000001b539e38e6a4b1dcefac4bbc44acc6e2ff9b942cc93f` |
| 448 | `2026-12-27T08:49:02Z` | 534 | `1b0262194dfe00582140034dfa67cbe1de9d73a0ed167b8db37940c7c14bdd26` | 1.425 / 0.0 | [981817](https://mempool.space/block/0000000000000000000155c2f98f77c2d760c2d3b8c7e4d28ecbe653f590daa2) | `0000000000000000000155c2f98f77c2d760c2d3b8c7e4d28ecbe653f590daa2` |
| 449 | `2026-12-27T09:07:05Z` | 535 | `32e4a689da704ae628424e6a09e4b8d9f00b66a770944e29608426f864aecdfe` | 0.533 / 0.0 | [981820](https://mempool.space/block/0000000000000000000233078e8a1cb942bbbf82ddc074619f30b7aef1004042) | `0000000000000000000233078e8a1cb942bbbf82ddc074619f30b7aef1004042` |
| 450 | `2026-12-27T10:06:44Z` | 536 | `306d8be2db48e5ff4289cc5602e36cbca93b2d76ae4ce17d8642eead83bf50ab` | 1.128 / 0.0 | [981824](https://mempool.space/block/00000000000000000000d66c6e9d3ce748050d4b0fbfc4fb022aaea0dfb4a2a4) | `00000000000000000000d66c6e9d3ce748050d4b0fbfc4fb022aaea0dfb4a2a4` |
| 451 | `2026-12-27T11:10:11Z` | 537 | `acffe1c34d84b1ecd2c578a434365a0f598e7be2ba1a6552cc6be734df67c465` | 0.418 / 0.0 | [981830](https://mempool.space/block/000000000000000000007a35f40823e5085707b18c5419bd88584d108026b135) | `000000000000000000007a35f40823e5085707b18c5419bd88584d108026b135` |
| 452 | `2026-12-27T12:06:48Z` | 538 | `5867692dfe8c6cd99432f00859494284e41347302b37a392ea3746bd35c41b22` | 0.907 / 0.0 | [981831](https://mempool.space/block/0000000000000000000174c5f41c162e79b830e830c88d12baa12f857d214cc0) | `0000000000000000000174c5f41c162e79b830e830c88d12baa12f857d214cc0` |
| 453 | `2026-12-27T13:07:06Z` | 539 | `a5ce86934e2f31b37327243db4caf9539a5df9fd30e629e0869cbd93072487e8` | 2.516 / 0.0 | [981839](https://mempool.space/block/000000000000000000012f370df679d01b6e88aa0e92bb0bf52dd8b69b900169) | `000000000000000000012f370df679d01b6e88aa0e92bb0bf52dd8b69b900169` |
| 454 | `2026-12-27T14:07:11Z` | 540 | `42b10b41e0947827ec13b85afe5c1a63eab69db85cbc766bf3a7b700af9f43e0` | 1.708 / 0.0 | [981849](https://mempool.space/block/000000000000000000013704b835ee26ba3bfbccfdf3eddc2f0644401aad92d2) | `000000000000000000013704b835ee26ba3bfbccfdf3eddc2f0644401aad92d2` |
| 455 | `2026-12-27T15:06:55Z` | 541 | `0c04a7ee1201cf60e26e025a084ddc8c825a8ad81522c002da45cd475f77956a` | 1.463 / 0.0 | [981860](https://mempool.space/block/00000000000000000001606b117397d33d2f420814a2c2212f241450b4b9e76e) | `00000000000000000001606b117397d33d2f420814a2c2212f241450b4b9e76e` |
| 456 | `2026-12-27T16:07:14Z` | 542 | `c0e4a958d4ebcccda4f7d92dcef98881862351eee0fb9ec980fa8022ce2c65c6` | 1.305 / 0.0 | [981868](https://mempool.space/block/0000000000000000000091371130ccfb9d14cc2d735805048aeb4480f8c9ffc2) | `0000000000000000000091371130ccfb9d14cc2d735805048aeb4480f8c9ffc2` |
| 457 | `2026-12-27T17:06:53Z` | 543 | `6f1e20a57666f038ae27e4ba705b5b054c9ab4ca4620318e6144cff766b3b5f5` | 0.495 / 0.0 | [981876](https://mempool.space/block/0000000000000000000202565913b3612f32c008978982d21461de3587f71d6a) | `0000000000000000000202565913b3612f32c008978982d21461de3587f71d6a` |
| 458 | `2026-12-27T19:20:14Z` | 544 | `838e742a249c6b417393fe64772f72f811463e2ed18ef1061a0f0e4b51ff4ffd` | 1.025 / 0.0 | [981880](https://mempool.space/block/00000000000000000000924508c067762f3ee1db5c22da5eefb1003eabeb656c) | `00000000000000000000924508c067762f3ee1db5c22da5eefb1003eabeb656c` |
| 459 | `2026-12-27T20:33:21Z` | 545 | `f7bf4becdd0f954e8e74b1b6dcda6b7e204189afd6f2a62e6acc09f97cd2334c` | 0.265 / 0.0 | [981890](https://mempool.space/block/0000000000000000000213f244f30bb781b4da55815d7e9fd136ad7996bd1074) | `0000000000000000000213f244f30bb781b4da55815d7e9fd136ad7996bd1074` |
| 460 | `2026-12-27T21:06:46Z` | 546 | `1569d5119ffcdf34bbab3a48daca8deb1a3d9c6e2879ddef74690461d5d8afbe` | 0.488 / 0.0 | [981890](https://mempool.space/block/0000000000000000000213f244f30bb781b4da55815d7e9fd136ad7996bd1074) | `0000000000000000000213f244f30bb781b4da55815d7e9fd136ad7996bd1074` |
| 461 | `2026-12-27T22:36:26Z` | 547 | `c68d85e805fef8ef633a27e3dd469548da558cb8435ba117a3ca5d0bf7cbd220` | 2.832 / 0.0 | [981898](https://mempool.space/block/00000000000000000000023ade14e15a3578f3cc7fa33747d26c4d44e1f448d1) | `00000000000000000000023ade14e15a3578f3cc7fa33747d26c4d44e1f448d1` |
| 462 | `2026-12-27T23:06:56Z` | 548 | `893b84133ef1f3dae265e2e8463b2dd74ecaf6883ca4733dda444598fe818998` | 0.202 / 0.031 | [981903](https://mempool.space/block/000000000000000000015d32be18db4144bdef401cbc15a5c6e2d13b307a9889) | `000000000000000000015d32be18db4144bdef401cbc15a5c6e2d13b307a9889` |
| 463 | `2026-12-28T00:09:04Z` | 549 | `a9f61adaaa467b3de65db0d9be1aa6a70fe3d89c1b75b904e79a0b22e06f3b18` | 0.444 / 0.057 | [981910](https://mempool.space/block/00000000000000000001bab74db2f3675eff5a4432a346895c98f6d5a83ef9b1) | `00000000000000000001bab74db2f3675eff5a4432a346895c98f6d5a83ef9b1` |
| 464 | `2026-12-28T01:07:17Z` | 550 | `86f34bc564fb06b020cf5e239e1ec25d625629cffe9154985594a78c0eef871e` | 6.229 / 0.091 | [981916](https://mempool.space/block/00000000000000000000816dd7565ed2e251b3fbd3647e66fdba6fc9b6078206) | `00000000000000000000816dd7565ed2e251b3fbd3647e66fdba6fc9b6078206` |
| 465 | `2026-12-28T02:07:02Z` | 551 | `471146a89645e8ae4fb113bcfe376db52f4a8ce2dbcda3e97725c62d2ff3c9fe` | 1.853 / 0.207 | [981927](https://mempool.space/block/00000000000000000000a84e381075e7839cb3b2c01ddbd4bedc49add00d99d7) | `00000000000000000000a84e381075e7839cb3b2c01ddbd4bedc49add00d99d7` |
| 466 | `2026-12-28T03:06:59Z` | 552 | `755b76731b019ee1cb9be5f9951cf827020a32842c7aa9e3520edd47d84b1ede` | 1.921 / 0.151 | [981931](https://mempool.space/block/0000000000000000000066d45ba132226340770ea8bf1f827f3a789c1e6be015) | `0000000000000000000066d45ba132226340770ea8bf1f827f3a789c1e6be015` |
| 467 | `2026-12-28T04:06:57Z` | 553 | `29f0e558eee390e394f319336d49fb1ef0ecbb8c6d6b62fb7d2c1f828437a116` | 0.919 / 0.138 | pending | `stamped_to_ots_calendars_pending_block` |
| 468 | `2026-12-28T05:06:47Z` | 554 | `cef255579ad9e8d3899995f6a04197c29ea57eb19659d2a4650417647ceff495` | 1.381 / 0.018 | pending | `stamped_to_ots_calendars_pending_block` |


