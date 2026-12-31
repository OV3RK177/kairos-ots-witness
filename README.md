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
| Seals & Decisions Anchored | `542` Merkle seals (`539` BTC-confirmed), `620` hourly decisions, `30` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=539`) | Merkle `8ca059587278f6141111267418e862adcdc90265dd9d5481855e55506742bcfd` -> BTC Block [982381](https://mempool.space/block/00000000000000000001ababdc5e82a1623c2c6a0467c7b9c969047308dba196) (`00000000000000000001ababdc5e82a1623c2c6a0467c7b9c969047308dba196`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `620` (`2026-12-31T02:07:12+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1261.02 | +26.10% | 14.49% | 1.000 | 323.01 | 1261.02 | 0.00 | 10.64 | 21.96 | 0 | 390 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1253.35 | +25.33% | 13.77% | 1.000 | 1053.22 | 1197.54 | 55.81 | 11.01 | 22.11 | 0 | 338 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1235.65 | +23.57% | 13.54% | 1.000 | 1027.48 | 1180.61 | 55.04 | 17.97 | 21.26 | 0 | 280 | FALSE |
| 4 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1128.36 | +12.84% | 12.68% | 1.000 | 1021.75 | 1072.56 | 55.81 | 7.11 | 19.25 | 0 | 407 | FALSE |
| 5 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1116.16 | +11.62% | 7.45% | 1.000 | 14946.79 | 0.00 | 1116.16 | 14.44 | 24.68 | 0 | 0 | FALSE |
| 6 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1083.57 | +8.36% | 16.76% | 0.025 | 45.34 | 1083.57 | 0.00 | 5.23 | 12.00 | 0 | 517 | FALSE |
| 7 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1074.81 | +7.48% | 15.18% | 1.000 | 3713.56 | 1074.81 | 0.00 | 44.86 | 14.59 | 0 | 152 | FALSE |
| 8 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1059.33 | +5.93% | 17.78% | 0.027 | 519.46 | 903.27 | 156.06 | 7.48 | 13.97 | 0 | 442 | FALSE |
| 9 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1057.16 | +5.72% | 17.85% | 0.027 | 506.77 | 903.06 | 154.10 | 15.95 | 13.52 | 0 | 598 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1049.12 | +4.91% | 19.17% | 1.000 | 419.87 | 1049.12 | 0.00 | 26.27 | 19.06 | 0 | 349 | FALSE |
| 11 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1046.66 | +4.67% | 17.13% | 1.000 | 991.91 | 990.85 | 55.81 | 12.96 | 16.64 | 2 | 440 | FALSE |
| 12 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1045.78 | +4.58% | 15.54% | 0.024 | 479.49 | 890.28 | 155.50 | 6.21 | 11.72 | 0 | 531 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1045.61 | +4.56% | 18.83% | 1.000 | 422.55 | 1045.61 | 0.00 | 15.44 | 17.69 | 0 | 303 | FALSE |
| 14 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1030.35 | +3.03% | 18.84% | 1.000 | 0.00 | 1030.35 | 0.00 | 10.51 | 11.17 | 0 | 0 | FALSE |
| 15 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1013.63 | +1.36% | 2.05% | 1.000 | 409.67 | 1013.63 | 0.00 | 5.04 | 6.91 | 0 | 271 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 1010.65 | +1.06% | 19.44% | 1.000 | 405.35 | 1010.65 | 0.00 | 26.92 | 17.09 | 0 | 335 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 997.96 | -0.20% | 25.34% | 1.000 | 402.28 | 997.96 | 0.00 | 14.48 | 16.39 | 0 | 365 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 907.44 | -9.26% | 31.67% | 1.000 | 347.40 | 907.44 | 0.00 | 11.92 | 13.68 | 0 | 394 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 877.95 | -12.20% | 26.06% | 1.000 | 335.84 | 877.95 | 0.00 | 10.00 | 13.20 | 0 | 384 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 772.59 | -22.74% | 26.67% | 1.000 | 0.00 | 772.59 | 0.00 | 14.39 | 4.87 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 757.09 | -24.29% | 27.14% | 1.000 | 0.00 | 757.09 | 0.00 | 5.80 | 6.03 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 518 | `2026-12-30T06:07:05Z` | 601 | `1f04a41de3d3d01bfc21f1500cee024f048d4dea6dde9b4c5f86c214333626ff` | 1.904 / 0.091 | [982269](https://mempool.space/block/00000000000000000000867ad3206bf3f0d38418ca41eb5be6bbf542256370dd) | `00000000000000000000867ad3206bf3f0d38418ca41eb5be6bbf542256370dd` |
| 519 | `2026-12-30T07:07:10Z` | 602 | `393b18517ea78535a140a39049fb695bb37cb4ca95cc228a3cda8f5f23e19048` | 1.083 / 0.407 | [982278](https://mempool.space/block/000000000000000000014eabd5456f5d745c6005ff4dd8877be5cae2529c4556) | `000000000000000000014eabd5456f5d745c6005ff4dd8877be5cae2529c4556` |
| 520 | `2026-12-30T08:06:56Z` | 603 | `d76e26cd6e4c6d562c01dfb8920b349862fb04158a8b51c749430e5f56360962` | 0.452 / 0.266 | [982282](https://mempool.space/block/000000000000000000017205b9f156c734024e72183b50bc73641e4d036cd579) | `000000000000000000017205b9f156c734024e72183b50bc73641e4d036cd579` |
| 521 | `2026-12-30T09:07:18Z` | 604 | `38c0a98cd036a5964c38059c63a3feee06822e944eb36ed373ebb4e25f3a4d9e` | 0.832 / 0.49 | [982286](https://mempool.space/block/00000000000000000000bbb4c2d2ce785a33fb065381749bd07daaebeee595f4) | `00000000000000000000bbb4c2d2ce785a33fb065381749bd07daaebeee595f4` |
| 522 | `2026-12-30T09:52:59Z` | 604 | `88d6382505406255eb4b50f392b848b4e847126ee2f11c9f84c508c128f83e31` | 25.224 / 3.211 | [982288](https://mempool.space/block/0000000000000000000230a5e2c02b2f02ba8b548d987db4ebc5b530f4518585) | `0000000000000000000230a5e2c02b2f02ba8b548d987db4ebc5b530f4518585` |
| 523 | `2026-12-30T10:22:52Z` | 604 | `cd51c0c110c170324f7bf0a79689fdd31f1157345e6f15d97629ecc5052bc42f` | 31.735 / 3.58 | [982295](https://mempool.space/block/000000000000000000021979506eccc5e6c731fa6214701f207928575fe03b04) | `000000000000000000021979506eccc5e6c731fa6214701f207928575fe03b04` |
| 524 | `2026-12-30T10:27:18Z` | 604 | `7ee168603915303434876e4d490ec8dbb8cd999bcabbc2f60515c0b0a7560e07` | 27.454 / 2.034 | [982295](https://mempool.space/block/000000000000000000021979506eccc5e6c731fa6214701f207928575fe03b04) | `000000000000000000021979506eccc5e6c731fa6214701f207928575fe03b04` |
| 525 | `2026-12-30T11:46:08Z` | 605 | `334c6ba21bd4c35b630c00c3c439bbf74ee8fbeeb465832cfcfd18141e0b10e4` | 1.809 / 0.179 | [982302](https://mempool.space/block/000000000000000000019780a40ed340827e5629a3bc2163bd9b65d001a74fdc) | `000000000000000000019780a40ed340827e5629a3bc2163bd9b65d001a74fdc` |
| 526 | `2026-12-30T12:07:07Z` | 606 | `eb5aae11e425f3e1c749f96765fc1f36c7d199b265a485658b470561edc67270` | 0.758 / 0.244 | [982305](https://mempool.space/block/0000000000000000000118fce908c5744594784f9b2449028759de492396c167) | `0000000000000000000118fce908c5744594784f9b2449028759de492396c167` |
| 527 | `2026-12-30T13:17:02Z` | 607 | `21d7da12a3083a5f8ae0f5ed9be4bad1d673a59166641999e3cf2e7338df594c` | 2.229 / 0.223 | [982312](https://mempool.space/block/0000000000000000000167991526ad78ef13c557151ae4b0c798ddb4daee3958) | `0000000000000000000167991526ad78ef13c557151ae4b0c798ddb4daee3958` |
| 528 | `2026-12-30T14:07:09Z` | 608 | `5d04c9bfc3b9849488f5fe76ae01faa8e640d4f6f2e73c379d772770cb30a3ce` | 2.506 / 0.522 | [982320](https://mempool.space/block/00000000000000000000f4553a3fec8275d54c2704fea3544df4c2eea30f9dda) | `00000000000000000000f4553a3fec8275d54c2704fea3544df4c2eea30f9dda` |
| 529 | `2026-12-30T15:13:35Z` | 609 | `29b80ac88fa27ae2ae85e7de0fa38b0eabc856eeb8b5cd054db4118f3521edd2` | 4.712 / 0.565 | [982321](https://mempool.space/block/00000000000000000001096dc14008133c9c5e01bc963b2a1013aed88d4b6eda) | `00000000000000000001096dc14008133c9c5e01bc963b2a1013aed88d4b6eda` |
| 530 | `2026-12-30T16:07:17Z` | 610 | `de663091ac6a072f394d4f28b3ea4f5399693509c701ba18fa858ec45a1e1732` | 2.802 / 0.514 | [982328](https://mempool.space/block/000000000000000000009a77c3011048ae428b36a21ea26453e10c37766ae48c) | `000000000000000000009a77c3011048ae428b36a21ea26453e10c37766ae48c` |
| 531 | `2026-12-30T17:17:09Z` | 611 | `291705b8f82375125edb8e8a4c652d4587974bdc54974dc0e9218aba7021e070` | 2.717 / 0.25 | [982337](https://mempool.space/block/0000000000000000000067cc1c2730ada8a66f444f724632c278251f6aa6b9d5) | `0000000000000000000067cc1c2730ada8a66f444f724632c278251f6aa6b9d5` |
| 532 | `2026-12-30T17:18:37Z` | 611 | `fc9f75d0756d71b2fb275b01b9a59af0f47a07a75b4422765e891efd25456c3d` | 14.198 / 1.01 | [982337](https://mempool.space/block/0000000000000000000067cc1c2730ada8a66f444f724632c278251f6aa6b9d5) | `0000000000000000000067cc1c2730ada8a66f444f724632c278251f6aa6b9d5` |
| 533 | `2026-12-30T18:07:23Z` | 612 | `e77a334a2883274a659e7c01fc91f6b70c4af74347fe83544404bdf88f52214f` | 1.127 / 0.347 | [982337](https://mempool.space/block/0000000000000000000067cc1c2730ada8a66f444f724632c278251f6aa6b9d5) | `0000000000000000000067cc1c2730ada8a66f444f724632c278251f6aa6b9d5` |
| 534 | `2026-12-30T19:07:10Z` | 613 | `6339d1a47b72419ed6d6b31011c7f92467d935f397d33b5751ee724a3d073c5b` | 3.409 / 0.235 | [982343](https://mempool.space/block/000000000000000000020594aedfa00c8c3fa98607cce0b53cf87ad83d9b66c1) | `000000000000000000020594aedfa00c8c3fa98607cce0b53cf87ad83d9b66c1` |
| 535 | `2026-12-30T20:07:06Z` | 614 | `c8d490938686dcbb9cc7a3e862019abcc4c0b1bcac543d26b5d9c8ac33794732` | 1.054 / 0.264 | [982351](https://mempool.space/block/000000000000000000015710ba8218f38d05d8121225dfc6e45cb9ab338b991f) | `000000000000000000015710ba8218f38d05d8121225dfc6e45cb9ab338b991f` |
| 536 | `2026-12-30T21:26:51Z` | 615 | `9b9c5fc1246fec9d52ec1f7fa6333e3b96ad6b21beaf8f1004901d5b38c2da68` | 1.778 / 0.443 | [982361](https://mempool.space/block/0000000000000000000036b2f9eed106e7758f7ccbf9dcfe161877e94d8541e8) | `0000000000000000000036b2f9eed106e7758f7ccbf9dcfe161877e94d8541e8` |
| 537 | `2026-12-30T22:07:19Z` | 616 | `804b7f65ba900ba13e0e4eeb012b2b05ee11f2d84323134bd802af98177f0381` | 1.8 / 0.0 | [982365](https://mempool.space/block/00000000000000000001e0528969dd4d77f90356511a23f9be50ddfa4f292642) | `00000000000000000001e0528969dd4d77f90356511a23f9be50ddfa4f292642` |
| 538 | `2026-12-30T23:07:13Z` | 617 | `bd978b82473c19e81e249495969912e9de6aaceb128c7aa500e347b92de95c01` | 5.425 / 0.031 | [982374](https://mempool.space/block/00000000000000000000930b47ce162565f3de831da2b44b0c891c1f4292481c) | `00000000000000000000930b47ce162565f3de831da2b44b0c891c1f4292481c` |
| 539 | `2026-12-31T00:09:12Z` | 618 | `8ca059587278f6141111267418e862adcdc90265dd9d5481855e55506742bcfd` | 3.082 / 0.297 | [982381](https://mempool.space/block/00000000000000000001ababdc5e82a1623c2c6a0467c7b9c969047308dba196) | `00000000000000000001ababdc5e82a1623c2c6a0467c7b9c969047308dba196` |
| 540 | `2026-12-31T01:06:50Z` | 619 | `425be0f7bc2fb7ddaf4b62aa6464cc4017f12eed3d9ed1b6c710bbbd446cbc14` | 7.375 / 0.081 | pending | `stamped_to_ots_calendars_pending_block` |
| 541 | `2026-12-31T01:18:47Z` | 619 | `b0723492fc176132bf60affe578b91052cccf4484ccfb4bcb6c36adac9dd892b` | 23.861 / 3.615 | pending | `stamped_to_ots_calendars_pending_block` |
| 542 | `2026-12-31T02:07:15Z` | 620 | `2d9833c35f385b18d59c859c323d9dc6a3c09fd729629e12e3c78852773c4bbd` | 2.906 / 0.278 | pending | `stamped_to_ots_calendars_pending_block` |


