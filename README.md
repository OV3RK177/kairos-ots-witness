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
| Seals & Decisions Anchored | `510` Merkle seals (`508` BTC-confirmed), `595` hourly decisions, `20` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=508`) | Merkle `b66309f0dbd02123f6d300bc01f4f02931ae8dd6acebcadd7851eabf928e9bb6` -> BTC Block [982222](https://mempool.space/block/00000000000000000001118ef9a6c9a6c2b6cda9a7125e07ea601d37e42b5c83) (`00000000000000000001118ef9a6c9a6c2b6cda9a7125e07ea601d37e42b5c83`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `595` (`2026-12-30T00:15:42+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1251.82 | +25.18% | 14.49% | 1.000 | 262.02 | 1251.82 | 0.00 | 10.59 | 21.86 | 0 | 383 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1244.96 | +24.50% | 13.77% | 1.000 | 1015.07 | 1188.85 | 56.11 | 10.96 | 21.94 | 0 | 329 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1227.39 | +22.74% | 13.54% | 1.000 | 989.23 | 1172.05 | 55.34 | 17.87 | 21.09 | 0 | 272 | FALSE |
| 4 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1122.29 | +12.23% | 7.45% | 1.000 | 15342.96 | 0.00 | 1122.29 | 14.39 | 23.08 | 0 | 0 | FALSE |
| 5 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1120.82 | +12.08% | 12.68% | 1.000 | 990.30 | 1064.71 | 56.11 | 7.06 | 19.08 | 0 | 398 | FALSE |
| 6 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1091.21 | +9.12% | 16.25% | 0.143 | 287.31 | 1091.21 | 0.00 | 5.00 | 11.92 | 0 | 474 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1067.89 | +6.79% | 17.18% | 0.156 | 838.32 | 911.60 | 156.29 | 7.08 | 13.83 | 0 | 396 | FALSE |
| 8 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1064.60 | +6.46% | 14.10% | 0.218 | 857.01 | 908.88 | 155.72 | 5.86 | 11.50 | 0 | 456 | FALSE |
| 9 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1063.37 | +6.34% | 17.41% | 0.141 | 783.93 | 909.06 | 154.32 | 15.33 | 13.44 | 0 | 532 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1043.92 | +4.39% | 19.17% | 1.000 | 332.62 | 1043.92 | 0.00 | 25.98 | 18.97 | 0 | 338 | FALSE |
| 11 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1040.31 | +4.03% | 17.13% | 1.000 | 967.71 | 984.20 | 56.11 | 12.92 | 16.48 | 2 | 429 | FALSE |
| 12 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1040.15 | +4.01% | 18.83% | 1.000 | 330.80 | 1040.15 | 0.00 | 15.29 | 17.61 | 0 | 291 | FALSE |
| 13 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1036.53 | +3.65% | 15.18% | 1.000 | 2714.97 | 1036.53 | 0.00 | 43.43 | 13.71 | 0 | 144 | FALSE |
| 14 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1030.35 | +3.03% | 18.84% | 1.000 | 0.00 | 1030.35 | 0.00 | 10.51 | 11.17 | 0 | 0 | FALSE |
| 15 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1013.13 | +1.31% | 1.54% | 1.000 | 370.78 | 1013.13 | 0.00 | 4.90 | 6.80 | 0 | 263 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 1005.63 | +0.56% | 19.44% | 1.000 | 320.54 | 1005.63 | 0.00 | 26.64 | 17.00 | 0 | 325 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 992.81 | -0.72% | 25.34% | 1.000 | 315.16 | 992.81 | 0.00 | 14.35 | 16.31 | 0 | 355 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 903.68 | -9.63% | 31.67% | 1.000 | 267.65 | 903.68 | 0.00 | 11.80 | 13.60 | 0 | 382 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 874.28 | -12.57% | 26.06% | 1.000 | 259.98 | 874.28 | 0.00 | 9.89 | 13.12 | 0 | 371 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 772.59 | -22.74% | 26.67% | 1.000 | 0.00 | 772.59 | 0.00 | 14.39 | 4.87 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 757.09 | -24.29% | 27.14% | 1.000 | 0.00 | 757.09 | 0.00 | 5.80 | 6.03 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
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
| 500 | `2026-12-29T15:10:36Z` | 586 | `48c33383b6b01ad2b016d61a4c3c43eefbc13e9b9a16bd8cefb8fc4f053ac0fc` | 3.423 / 1.15 | [982191](https://mempool.space/block/0000000000000000000157635c7e2093ed82c054c45ef5ddd875c5361ca9183e) | `0000000000000000000157635c7e2093ed82c054c45ef5ddd875c5361ca9183e` |
| 501 | `2026-12-29T16:07:15Z` | 587 | `334e0586ccbbfc5b90a600ca6891ce81f164b30a8100e6c800fce6700aca2b90` | 1.87 / 0.57 | [982191](https://mempool.space/block/0000000000000000000157635c7e2093ed82c054c45ef5ddd875c5361ca9183e) | `0000000000000000000157635c7e2093ed82c054c45ef5ddd875c5361ca9183e` |
| 502 | `2026-12-29T17:16:50Z` | 588 | `9f12de0d3abc14c227de867cf387f69314cd7910dd5d3f008b1872855a80f107` | 9.078 / 0.107 | [982201](https://mempool.space/block/00000000000000000000bd6c4bacbf66967df800fa0a03c6cec1f153b0806e70) | `00000000000000000000bd6c4bacbf66967df800fa0a03c6cec1f153b0806e70` |
| 503 | `2026-12-29T18:06:50Z` | 589 | `a67edfa841dfbb03a93c3ddba794a856df62bf4499bdfd5fb02d408071873fe1` | 3.791 / 0.278 | [982205](https://mempool.space/block/0000000000000000000172ce087e62486c9f9dba05666801503a8cb84e394587) | `0000000000000000000172ce087e62486c9f9dba05666801503a8cb84e394587` |
| 504 | `2026-12-29T19:07:31Z` | 590 | `2ee0069cf424f9f640fd00b7baea75c0f1e193e411c7d4b10505c8b6286b3a5c` | 2.141 / 0.081 | [982205](https://mempool.space/block/0000000000000000000172ce087e62486c9f9dba05666801503a8cb84e394587) | `0000000000000000000172ce087e62486c9f9dba05666801503a8cb84e394587` |
| 505 | `2026-12-29T20:07:19Z` | 591 | `b513b22fc28da1f17f4efc090e9183a02cc3ac408c06d8131248a9bacaba66e6` | 3.974 / 0.154 | [982210](https://mempool.space/block/000000000000000000019ef5be4fd83e4d6fce1667a51a316ffcef8057e4aa9a) | `000000000000000000019ef5be4fd83e4d6fce1667a51a316ffcef8057e4aa9a` |
| 506 | `2026-12-29T21:07:13Z` | 592 | `61243a5fe8d83502e23e0d737a21fde45fb768715932c3f341a85bcf06580d93` | 4.926 / 0.214 | [982214](https://mempool.space/block/0000000000000000000022c88d3f2cb5a8362240c8ea54642d12c908bf6e7b0b) | `0000000000000000000022c88d3f2cb5a8362240c8ea54642d12c908bf6e7b0b` |
| 507 | `2026-12-29T22:20:03Z` | 593 | `b39d3d5232100f59cf1cdaf08783f1d6f767ede8eb1315d4c72b5389588d1ad1` | 5.853 / 0.042 | [982218](https://mempool.space/block/000000000000000000022c3dc3720a786f26b31bbbc224f9ec16025e3938e17e) | `000000000000000000022c3dc3720a786f26b31bbbc224f9ec16025e3938e17e` |
| 508 | `2026-12-29T23:07:02Z` | 594 | `b66309f0dbd02123f6d300bc01f4f02931ae8dd6acebcadd7851eabf928e9bb6` | 1.545 / 0.101 | [982222](https://mempool.space/block/00000000000000000001118ef9a6c9a6c2b6cda9a7125e07ea601d37e42b5c83) | `00000000000000000001118ef9a6c9a6c2b6cda9a7125e07ea601d37e42b5c83` |
| 509 | `2026-12-30T00:15:49Z` | 595 | `b329abba601856d95d3f5dd7828dbf1ed96eb48dc0df5de30ae585d5382bb83e` | 1.058 / 0.281 | pending | `stamped_to_ots_calendars_pending_block` |
| 510 | `2026-12-30T00:46:41Z` | 595 | `1de2bd75d52f54eae026092c8d46c06233dc5d69886c0a6a1334c61078013ada` | 30.22 / 4.719 | pending | `stamped_to_ots_calendars_pending_block` |


