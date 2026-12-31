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
| Seals & Decisions Anchored | `553` Merkle seals (`553` BTC-confirmed), `630` hourly decisions, `31` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=553`) | Merkle `4cd7530e797bd51f244b7cf2177507999b90a34506169803a521ce3972b03788` -> BTC Block [982454](https://mempool.space/block/00000000000000000001ea9c8996593e39343d3c4d54f4c0076c438c24a06255) (`00000000000000000001ea9c8996593e39343d3c4d54f4c0076c438c24a06255`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `630` (`2026-12-31T12:07:11+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1258.30 | +25.83% | 14.49% | 1.000 | 325.92 | 1258.30 | 0.00 | 10.64 | 22.10 | 0 | 390 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1251.13 | +25.11% | 13.77% | 1.000 | 1056.00 | 1194.97 | 56.16 | 11.01 | 22.25 | 0 | 338 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1233.46 | +23.35% | 13.54% | 1.000 | 1030.22 | 1178.07 | 55.39 | 17.97 | 21.39 | 0 | 280 | FALSE |
| 4 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1126.40 | +12.64% | 12.68% | 1.000 | 1024.22 | 1070.24 | 56.16 | 7.11 | 19.37 | 0 | 407 | FALSE |
| 5 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1123.31 | +12.33% | 7.45% | 1.000 | 14946.79 | 0.00 | 1123.31 | 14.44 | 24.68 | 0 | 0 | FALSE |
| 6 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1083.48 | +8.35% | 16.79% | 0.025 | 45.32 | 1083.48 | 0.00 | 5.23 | 12.02 | 0 | 517 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1059.46 | +5.95% | 17.78% | 0.027 | 519.43 | 903.17 | 156.29 | 7.48 | 13.99 | 0 | 442 | FALSE |
| 8 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1057.30 | +5.73% | 17.85% | 0.027 | 506.74 | 902.98 | 154.32 | 15.95 | 13.55 | 0 | 598 | FALSE |
| 9 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1051.32 | +5.13% | 16.04% | 1.000 | 3744.09 | 1051.32 | 0.00 | 44.86 | 14.71 | 0 | 152 | FALSE |
| 10 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1045.26 | +4.53% | 15.57% | 0.024 | 476.30 | 889.56 | 155.70 | 6.34 | 11.74 | 0 | 549 | FALSE |
| 11 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1044.85 | +4.48% | 17.13% | 1.000 | 994.16 | 988.68 | 56.17 | 12.96 | 16.75 | 2 | 440 | FALSE |
| 12 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1041.47 | +4.15% | 19.17% | 1.000 | 428.02 | 1041.47 | 0.00 | 26.27 | 18.83 | 0 | 349 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1038.09 | +3.81% | 18.83% | 1.000 | 430.76 | 1038.09 | 0.00 | 15.44 | 17.47 | 0 | 303 | FALSE |
| 14 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1030.35 | +3.03% | 18.84% | 1.000 | 0.00 | 1030.35 | 0.00 | 10.51 | 11.17 | 0 | 0 | FALSE |
| 15 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1006.28 | +0.63% | 2.93% | 1.000 | 417.72 | 1006.28 | 0.00 | 5.04 | 6.69 | 0 | 271 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 1003.30 | +0.33% | 19.44% | 1.000 | 413.22 | 1003.30 | 0.00 | 26.92 | 16.87 | 0 | 335 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 990.86 | -0.91% | 25.34% | 1.000 | 410.07 | 990.86 | 0.00 | 14.48 | 16.18 | 0 | 365 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 900.87 | -9.91% | 31.67% | 1.000 | 354.48 | 900.87 | 0.00 | 11.92 | 13.49 | 0 | 394 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 871.60 | -12.84% | 26.06% | 1.000 | 342.69 | 871.60 | 0.00 | 10.00 | 13.01 | 0 | 384 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 772.59 | -22.74% | 26.67% | 1.000 | 0.00 | 772.59 | 0.00 | 14.39 | 4.87 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 757.09 | -24.29% | 27.14% | 1.000 | 0.00 | 757.09 | 0.00 | 5.80 | 6.03 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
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
| 540 | `2026-12-31T01:06:50Z` | 619 | `425be0f7bc2fb7ddaf4b62aa6464cc4017f12eed3d9ed1b6c710bbbd446cbc14` | 7.375 / 0.081 | [982386](https://mempool.space/block/000000000000000000004b7161b794b4b76d4a44210ce8886af6abacf6b4369b) | `000000000000000000004b7161b794b4b76d4a44210ce8886af6abacf6b4369b` |
| 541 | `2026-12-31T01:18:47Z` | 619 | `b0723492fc176132bf60affe578b91052cccf4484ccfb4bcb6c36adac9dd892b` | 23.861 / 3.615 | [982386](https://mempool.space/block/000000000000000000004b7161b794b4b76d4a44210ce8886af6abacf6b4369b) | `000000000000000000004b7161b794b4b76d4a44210ce8886af6abacf6b4369b` |
| 542 | `2026-12-31T02:07:15Z` | 620 | `2d9833c35f385b18d59c859c323d9dc6a3c09fd729629e12e3c78852773c4bbd` | 2.906 / 0.278 | [982391](https://mempool.space/block/00000000000000000000a5482e7a22c7e37eb701ad7b16d7911d5ad71806eccd) | `00000000000000000000a5482e7a22c7e37eb701ad7b16d7911d5ad71806eccd` |
| 543 | `2026-12-31T03:07:20Z` | 621 | `5da66bc0e04d97ede6766437e284283ae41ffed491a5c1181c18c0dfff92f008` | 4.399 / 0.225 | [982391](https://mempool.space/block/00000000000000000000a5482e7a22c7e37eb701ad7b16d7911d5ad71806eccd) | `00000000000000000000a5482e7a22c7e37eb701ad7b16d7911d5ad71806eccd` |
| 544 | `2026-12-31T04:06:44Z` | 622 | `9cdcb15e71edf975b28599bd04b54a5a06fc93d840fe05156ad30fd60dca7b8b` | 1.392 / 0.395 | [982400](https://mempool.space/block/000000000000000000006be893cbc9fc3284db19d178ab25e2381f4b54b7547f) | `000000000000000000006be893cbc9fc3284db19d178ab25e2381f4b54b7547f` |
| 545 | `2026-12-31T05:06:45Z` | 623 | `66dad6ec0e3e8d2f57df0edf298fbddd327d8a2d11aea0aaa86ee89a3795adf5` | 4.733 / 0.056 | [982406](https://mempool.space/block/00000000000000000002135c8a2753d245873940257874093145b2fa08851906) | `00000000000000000002135c8a2753d245873940257874093145b2fa08851906` |
| 546 | `2026-12-31T05:08:31Z` | 623 | `ddd4a8e880c70bff0e8c3291636ff447e9882090cae39c380f0f89f96aadf68d` | 9.226 / 0.42 | [982406](https://mempool.space/block/00000000000000000002135c8a2753d245873940257874093145b2fa08851906) | `00000000000000000002135c8a2753d245873940257874093145b2fa08851906` |
| 547 | `2026-12-31T06:06:46Z` | 624 | `68a3398947c421da13b992e7195c60d0c9258fdc3d29be02322af28b60c0ff85` | 0.538 / 0.1 | [982406](https://mempool.space/block/00000000000000000002135c8a2753d245873940257874093145b2fa08851906) | `00000000000000000002135c8a2753d245873940257874093145b2fa08851906` |
| 548 | `2026-12-31T07:07:13Z` | 625 | `95e079576c8d94c76f89a0524bcca73155ef4081e486cf98c1368c47b5b92856` | 1.498 / 0.185 | [982416](https://mempool.space/block/00000000000000000000c20053e3bda3ba57ecdfe7ac74f9f2f50b494ad0b641) | `00000000000000000000c20053e3bda3ba57ecdfe7ac74f9f2f50b494ad0b641` |
| 549 | `2026-12-31T08:06:58Z` | 626 | `d5c4d94336e36ba9d38d9be63295a695ffce62aee76181b89cd68ca56d0463e0` | 3.809 / 0.39 | [982416](https://mempool.space/block/00000000000000000000c20053e3bda3ba57ecdfe7ac74f9f2f50b494ad0b641) | `00000000000000000000c20053e3bda3ba57ecdfe7ac74f9f2f50b494ad0b641` |
| 550 | `2026-12-31T09:07:20Z` | 627 | `75bac7c115651191d4d661650846eff5b3939fe3ab842ba126d41ca9c36450b7` | 2.655 / 0.379 | [982419](https://mempool.space/block/00000000000000000000c55c66472bfbb2e397a857e2b76d46d33daf7963cf4f) | `00000000000000000000c55c66472bfbb2e397a857e2b76d46d33daf7963cf4f` |
| 551 | `2026-12-31T10:07:01Z` | 628 | `5aa647ff04da28058a426d00bc905171608d9611dbbfdca64d62fb42382c64fd` | 2.66 / 0.265 | [982430](https://mempool.space/block/0000000000000000000129df26e3f6b75f31873ae64c725a4d3bd0bb9d8d51fe) | `0000000000000000000129df26e3f6b75f31873ae64c725a4d3bd0bb9d8d51fe` |
| 552 | `2026-12-31T11:07:03Z` | 629 | `e3c46293502fec9bb699f3af86b0e654e2d3f1b3c48b50206a3f1b985f1d6205` | 3.076 / 0.176 | [982436](https://mempool.space/block/0000000000000000000145b1f831733afc5e3532f6f11b0203c76c471e7ff52f) | `0000000000000000000145b1f831733afc5e3532f6f11b0203c76c471e7ff52f` |
| 553 | `2026-12-31T12:07:14Z` | 630 | `4cd7530e797bd51f244b7cf2177507999b90a34506169803a521ce3972b03788` | 1.216 / 0.117 | [982454](https://mempool.space/block/00000000000000000001ea9c8996593e39343d3c4d54f4c0076c438c24a06255) | `00000000000000000001ea9c8996593e39343d3c4d54f4c0076c438c24a06255` |


