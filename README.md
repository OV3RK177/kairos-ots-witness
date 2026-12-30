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
| Seals & Decisions Anchored | `528` Merkle seals (`526` BTC-confirmed), `608` hourly decisions, `28` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=526`) | Merkle `eb5aae11e425f3e1c749f96765fc1f36c7d199b265a485658b470561edc67270` -> BTC Block [982305](https://mempool.space/block/0000000000000000000118fce908c5744594784f9b2449028759de492396c167) (`0000000000000000000118fce908c5744594784f9b2449028759de492396c167`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `608` (`2026-12-30T14:07:06+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1262.54 | +26.25% | 14.49% | 1.000 | 279.49 | 1262.54 | 0.00 | 10.59 | 21.92 | 0 | 383 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1254.70 | +25.47% | 13.77% | 1.000 | 1031.56 | 1198.98 | 55.72 | 10.96 | 22.00 | 0 | 329 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1237.02 | +23.70% | 13.54% | 1.000 | 1005.53 | 1182.06 | 54.96 | 17.87 | 21.15 | 0 | 272 | FALSE |
| 4 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1129.55 | +12.96% | 12.68% | 1.000 | 1005.15 | 1073.83 | 55.72 | 7.06 | 19.14 | 0 | 398 | FALSE |
| 5 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1114.49 | +11.45% | 7.45% | 1.000 | 15342.96 | 0.00 | 1114.49 | 14.39 | 23.08 | 0 | 0 | FALSE |
| 6 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1105.63 | +10.56% | 15.18% | 1.000 | 2877.21 | 1105.63 | 0.00 | 43.43 | 14.20 | 0 | 144 | FALSE |
| 7 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1085.14 | +8.51% | 16.64% | 0.026 | 59.29 | 1085.14 | 0.00 | 5.22 | 11.99 | 0 | 495 | FALSE |
| 8 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1061.52 | +6.15% | 17.61% | 0.029 | 588.70 | 905.50 | 156.02 | 7.31 | 13.90 | 0 | 413 | FALSE |
| 9 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1058.63 | +5.86% | 17.74% | 0.029 | 553.82 | 904.57 | 154.06 | 15.91 | 13.46 | 0 | 574 | FALSE |
| 10 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1055.78 | +5.58% | 14.71% | 0.180 | 808.32 | 900.32 | 155.46 | 6.00 | 11.59 | 0 | 486 | FALSE |
| 11 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1053.08 | +5.31% | 19.17% | 1.000 | 351.07 | 1053.08 | 0.00 | 25.98 | 19.02 | 0 | 338 | FALSE |
| 12 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1049.29 | +4.93% | 18.83% | 1.000 | 349.19 | 1049.29 | 0.00 | 15.29 | 17.66 | 0 | 291 | FALSE |
| 13 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1047.99 | +4.80% | 17.13% | 1.000 | 981.05 | 992.26 | 55.72 | 12.92 | 16.53 | 2 | 429 | FALSE |
| 14 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1030.35 | +3.03% | 18.84% | 1.000 | 0.00 | 1030.35 | 0.00 | 10.51 | 11.17 | 0 | 0 | FALSE |
| 15 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1018.77 | +1.88% | 1.54% | 1.000 | 391.94 | 1018.77 | 0.00 | 4.90 | 6.86 | 0 | 263 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 1014.50 | +1.45% | 19.44% | 1.000 | 338.41 | 1014.50 | 0.00 | 26.64 | 17.06 | 0 | 325 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 1001.54 | +0.15% | 25.34% | 1.000 | 332.74 | 1001.54 | 0.00 | 14.35 | 16.36 | 0 | 355 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 910.71 | -8.93% | 31.67% | 1.000 | 282.75 | 910.71 | 0.00 | 11.80 | 13.65 | 0 | 382 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 881.11 | -11.89% | 26.06% | 1.000 | 274.65 | 881.11 | 0.00 | 9.89 | 13.17 | 0 | 371 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 772.59 | -22.74% | 26.67% | 1.000 | 0.00 | 772.59 | 0.00 | 14.39 | 4.87 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 757.09 | -24.29% | 27.14% | 1.000 | 0.00 | 757.09 | 0.00 | 5.80 | 6.03 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 504 | `2026-12-29T19:07:31Z` | 590 | `2ee0069cf424f9f640fd00b7baea75c0f1e193e411c7d4b10505c8b6286b3a5c` | 2.141 / 0.081 | [982205](https://mempool.space/block/0000000000000000000172ce087e62486c9f9dba05666801503a8cb84e394587) | `0000000000000000000172ce087e62486c9f9dba05666801503a8cb84e394587` |
| 505 | `2026-12-29T20:07:19Z` | 591 | `b513b22fc28da1f17f4efc090e9183a02cc3ac408c06d8131248a9bacaba66e6` | 3.974 / 0.154 | [982210](https://mempool.space/block/000000000000000000019ef5be4fd83e4d6fce1667a51a316ffcef8057e4aa9a) | `000000000000000000019ef5be4fd83e4d6fce1667a51a316ffcef8057e4aa9a` |
| 506 | `2026-12-29T21:07:13Z` | 592 | `61243a5fe8d83502e23e0d737a21fde45fb768715932c3f341a85bcf06580d93` | 4.926 / 0.214 | [982214](https://mempool.space/block/0000000000000000000022c88d3f2cb5a8362240c8ea54642d12c908bf6e7b0b) | `0000000000000000000022c88d3f2cb5a8362240c8ea54642d12c908bf6e7b0b` |
| 507 | `2026-12-29T22:20:03Z` | 593 | `b39d3d5232100f59cf1cdaf08783f1d6f767ede8eb1315d4c72b5389588d1ad1` | 5.853 / 0.042 | [982218](https://mempool.space/block/000000000000000000022c3dc3720a786f26b31bbbc224f9ec16025e3938e17e) | `000000000000000000022c3dc3720a786f26b31bbbc224f9ec16025e3938e17e` |
| 508 | `2026-12-29T23:07:02Z` | 594 | `b66309f0dbd02123f6d300bc01f4f02931ae8dd6acebcadd7851eabf928e9bb6` | 1.545 / 0.101 | [982222](https://mempool.space/block/00000000000000000001118ef9a6c9a6c2b6cda9a7125e07ea601d37e42b5c83) | `00000000000000000001118ef9a6c9a6c2b6cda9a7125e07ea601d37e42b5c83` |
| 509 | `2026-12-30T00:15:49Z` | 595 | `b329abba601856d95d3f5dd7828dbf1ed96eb48dc0df5de30ae585d5382bb83e` | 1.058 / 0.281 | [982228](https://mempool.space/block/00000000000000000000ae4bbe5a6c65eb20e13666088d1e32bd32a9fe71bb48) | `00000000000000000000ae4bbe5a6c65eb20e13666088d1e32bd32a9fe71bb48` |
| 510 | `2026-12-30T00:46:41Z` | 595 | `1de2bd75d52f54eae026092c8d46c06233dc5d69886c0a6a1334c61078013ada` | 30.22 / 4.719 | [982231](https://mempool.space/block/000000000000000000008fc434a938be33105faef53cd426652d3d245fb45376) | `000000000000000000008fc434a938be33105faef53cd426652d3d245fb45376` |
| 511 | `2026-12-30T01:07:03Z` | 596 | `9019c1bbbbbdbffcfb5bfa3937fda65c1dd78725e66cfb0ded8c608d7a09c4ed` | 1.723 / 0.88 | [982233](https://mempool.space/block/00000000000000000001ea849cec201da8707c175560a3f0ef3a8a3f5f7456eb) | `00000000000000000001ea849cec201da8707c175560a3f0ef3a8a3f5f7456eb` |
| 512 | `2026-12-30T02:06:59Z` | 597 | `c7b96e568d2b3ccf38f25ad189cfcd43a7f660a974b306c5f24f31843b96db16` | 0.091 / 0.41 | [982242](https://mempool.space/block/0000000000000000000237047b9465bbbc71313e2e2c14d4f37d09eb5b35d291) | `0000000000000000000237047b9465bbbc71313e2e2c14d4f37d09eb5b35d291` |
| 513 | `2026-12-30T03:06:50Z` | 598 | `1d94e4f6511bb51b9944c83316a7b7bd962c2a1db1403cd9eb11a75bf48a1ec3` | 1.636 / 0.304 | [982247](https://mempool.space/block/00000000000000000001a8ff28bd9c3ba5b22c1880a494c00e059383d2fd5949) | `00000000000000000001a8ff28bd9c3ba5b22c1880a494c00e059383d2fd5949` |
| 514 | `2026-12-30T04:07:19Z` | 599 | `36e602f4004b1385be8f6ba58378dfe3486506172197d972aabed7e121517853` | 5.418 / 0.497 | [982258](https://mempool.space/block/0000000000000000000047e7d6632c0c4065f6812304736e869760ab8fb02d4a) | `0000000000000000000047e7d6632c0c4065f6812304736e869760ab8fb02d4a` |
| 515 | `2026-12-30T05:07:17Z` | 600 | `076a1971084ca3a8f77436ccb7d42b51aef95429e0d9a993288b724dad9af7a1` | 3.724 / 0.162 | [982265](https://mempool.space/block/00000000000000000000a69d848dab08ec738abc78e8fbe41841291af2bfc99f) | `00000000000000000000a69d848dab08ec738abc78e8fbe41841291af2bfc99f` |
| 516 | `2026-12-30T05:35:38Z` | 600 | `4ab857676c93e5149c3b4b5e5e08831b1841389e726b5a833e5144d7da505302` | 129.349 / 4.046 | [982268](https://mempool.space/block/000000000000000000014da4c4a2dd76d95c2f36f62a0de2d0527ed20b5df673) | `000000000000000000014da4c4a2dd76d95c2f36f62a0de2d0527ed20b5df673` |
| 517 | `2026-12-30T05:45:02Z` | 600 | `3a8bc8c0c74b5a8ba6d878458f88fd8c82db58c4075f122a588fc1e811868b8f` | 134.137 / 1.536 | [982268](https://mempool.space/block/000000000000000000014da4c4a2dd76d95c2f36f62a0de2d0527ed20b5df673) | `000000000000000000014da4c4a2dd76d95c2f36f62a0de2d0527ed20b5df673` |
| 518 | `2026-12-30T06:07:05Z` | 601 | `1f04a41de3d3d01bfc21f1500cee024f048d4dea6dde9b4c5f86c214333626ff` | 1.904 / 0.091 | [982269](https://mempool.space/block/00000000000000000000867ad3206bf3f0d38418ca41eb5be6bbf542256370dd) | `00000000000000000000867ad3206bf3f0d38418ca41eb5be6bbf542256370dd` |
| 519 | `2026-12-30T07:07:10Z` | 602 | `393b18517ea78535a140a39049fb695bb37cb4ca95cc228a3cda8f5f23e19048` | 1.083 / 0.407 | [982278](https://mempool.space/block/000000000000000000014eabd5456f5d745c6005ff4dd8877be5cae2529c4556) | `000000000000000000014eabd5456f5d745c6005ff4dd8877be5cae2529c4556` |
| 520 | `2026-12-30T08:06:56Z` | 603 | `d76e26cd6e4c6d562c01dfb8920b349862fb04158a8b51c749430e5f56360962` | 0.452 / 0.266 | [982282](https://mempool.space/block/000000000000000000017205b9f156c734024e72183b50bc73641e4d036cd579) | `000000000000000000017205b9f156c734024e72183b50bc73641e4d036cd579` |
| 521 | `2026-12-30T09:07:18Z` | 604 | `38c0a98cd036a5964c38059c63a3feee06822e944eb36ed373ebb4e25f3a4d9e` | 0.832 / 0.49 | [982286](https://mempool.space/block/00000000000000000000bbb4c2d2ce785a33fb065381749bd07daaebeee595f4) | `00000000000000000000bbb4c2d2ce785a33fb065381749bd07daaebeee595f4` |
| 522 | `2026-12-30T09:52:59Z` | 604 | `88d6382505406255eb4b50f392b848b4e847126ee2f11c9f84c508c128f83e31` | 25.224 / 3.211 | [982288](https://mempool.space/block/0000000000000000000230a5e2c02b2f02ba8b548d987db4ebc5b530f4518585) | `0000000000000000000230a5e2c02b2f02ba8b548d987db4ebc5b530f4518585` |
| 523 | `2026-12-30T10:22:52Z` | 604 | `cd51c0c110c170324f7bf0a79689fdd31f1157345e6f15d97629ecc5052bc42f` | 31.735 / 3.58 | [982295](https://mempool.space/block/000000000000000000021979506eccc5e6c731fa6214701f207928575fe03b04) | `000000000000000000021979506eccc5e6c731fa6214701f207928575fe03b04` |
| 524 | `2026-12-30T10:27:18Z` | 604 | `7ee168603915303434876e4d490ec8dbb8cd999bcabbc2f60515c0b0a7560e07` | 27.454 / 2.034 | [982295](https://mempool.space/block/000000000000000000021979506eccc5e6c731fa6214701f207928575fe03b04) | `000000000000000000021979506eccc5e6c731fa6214701f207928575fe03b04` |
| 525 | `2026-12-30T11:46:08Z` | 605 | `334c6ba21bd4c35b630c00c3c439bbf74ee8fbeeb465832cfcfd18141e0b10e4` | 1.809 / 0.179 | [982302](https://mempool.space/block/000000000000000000019780a40ed340827e5629a3bc2163bd9b65d001a74fdc) | `000000000000000000019780a40ed340827e5629a3bc2163bd9b65d001a74fdc` |
| 526 | `2026-12-30T12:07:07Z` | 606 | `eb5aae11e425f3e1c749f96765fc1f36c7d199b265a485658b470561edc67270` | 0.758 / 0.244 | [982305](https://mempool.space/block/0000000000000000000118fce908c5744594784f9b2449028759de492396c167) | `0000000000000000000118fce908c5744594784f9b2449028759de492396c167` |
| 527 | `2026-12-30T13:17:02Z` | 607 | `21d7da12a3083a5f8ae0f5ed9be4bad1d673a59166641999e3cf2e7338df594c` | 2.229 / 0.223 | pending | `stamped_to_ots_calendars_pending_block` |
| 528 | `2026-12-30T14:07:09Z` | 608 | `5d04c9bfc3b9849488f5fe76ae01faa8e640d4f6f2e73c379d772770cb30a3ce` | 2.506 / 0.522 | pending | `stamped_to_ots_calendars_pending_block` |


