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
| Seals & Decisions Anchored | `597` Merkle seals (`595` BTC-confirmed), `668` hourly decisions, `37` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=595`) | Merkle `9003b304fb7399477d0c822953b2775b75a3b3537de448b0e41df781667a20d9` -> BTC Block [982716](https://mempool.space/block/000000000000000000001e96bbf75d00fefc770d1db560de06cc025b52f99d63) (`000000000000000000001e96bbf75d00fefc770d1db560de06cc025b52f99d63`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `668` (`2027-01-02T06:07:07+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1196.56 | +19.66% | 14.49% | 1.000 | 4942.80 | 1196.56 | 0.00 | 16.43 | 23.45 | 0 | 446 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1192.61 | +19.26% | 13.77% | 1.000 | 5742.71 | 1134.89 | 57.72 | 16.57 | 23.56 | 0 | 388 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1187.10 | +18.71% | 13.54% | 1.000 | 5422.99 | 1130.25 | 56.85 | 26.63 | 22.77 | 0 | 329 | FALSE |
| 4 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1154.51 | +15.45% | 7.45% | 1.000 | 21029.51 | 0.00 | 1154.51 | 15.39 | 26.24 | 0 | 0 | FALSE |
| 5 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1098.51 | +9.85% | 16.04% | 1.000 | 3466.39 | 1098.51 | 0.00 | 48.20 | 20.18 | 0 | 167 | FALSE |
| 6 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1085.71 | +8.57% | 16.79% | 0.026 | 20.96 | 1085.71 | 0.00 | 5.24 | 12.08 | 0 | 564 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1062.81 | +6.28% | 17.79% | 0.029 | 654.57 | 905.53 | 157.28 | 7.55 | 14.11 | 0 | 495 | FALSE |
| 8 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1062.47 | +6.25% | 12.68% | 1.000 | 4230.60 | 1004.74 | 57.72 | 11.67 | 20.45 | 0 | 473 | FALSE |
| 9 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1060.46 | +6.05% | 17.87% | 0.028 | 641.83 | 905.20 | 155.26 | 16.03 | 13.66 | 0 | 647 | FALSE |
| 10 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1045.95 | +4.59% | 15.60% | 0.024 | 534.75 | 889.37 | 156.58 | 6.80 | 11.83 | 0 | 687 | FALSE |
| 11 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1014.77 | +1.48% | 2.93% | 1.000 | 380.38 | 1014.77 | 0.00 | 5.43 | 7.18 | 0 | 287 | FALSE |
| 12 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 997.45 | -0.26% | 19.17% | 1.000 | 1734.73 | 997.45 | 0.00 | 32.06 | 19.66 | 0 | 373 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 991.98 | -0.80% | 18.83% | 1.000 | 2504.07 | 991.98 | 0.00 | 18.58 | 18.13 | 0 | 325 | FALSE |
| 14 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 990.33 | -0.97% | 17.13% | 1.000 | 5165.04 | 932.61 | 57.73 | 17.68 | 17.69 | 2 | 499 | FALSE |
| 15 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 976.86 | -2.31% | 18.84% | 1.000 | 2238.88 | 976.86 | 0.00 | 13.23 | 11.31 | 0 | 0 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 961.00 | -3.90% | 19.44% | 1.000 | 1717.03 | 961.00 | 0.00 | 31.85 | 17.56 | 0 | 354 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 905.64 | -9.44% | 25.34% | 1.000 | 3226.85 | 905.64 | 0.00 | 18.82 | 17.00 | 0 | 386 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 877.08 | -12.29% | 31.67% | 1.000 | 1979.60 | 877.08 | 0.00 | 14.39 | 14.03 | 0 | 422 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 849.37 | -15.06% | 26.06% | 1.000 | 1918.41 | 849.37 | 0.00 | 12.41 | 13.53 | 0 | 413 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 756.59 | -24.34% | 26.67% | 1.000 | 554.81 | 756.59 | 0.00 | 15.44 | 4.77 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 749.61 | -25.04% | 27.14% | 1.000 | 444.27 | 749.61 | 0.00 | 6.32 | 5.93 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 573 | `2027-01-01T07:26:31Z` | 647 | `310070a7032abaea712eb33cdd033f84a41a6a3e1fc58182fcb3c074eda74e91` | 0.714 / 0.0 | [982594](https://mempool.space/block/0000000000000000000227814a95bdc134a83fefdcb2519596e555555fe40748) | `0000000000000000000227814a95bdc134a83fefdcb2519596e555555fe40748` |
| 574 | `2027-01-01T09:13:17Z` | 648 | `33f36a82ee4cff2c0af93f175466b096ca3c50f217763d6bca18f20672f66a3e` | 0.784 / 0.0 | [982605](https://mempool.space/block/000000000000000000003b1fb95e540d3aec6ce5d178d4c1526bf2cd3f55b15e) | `000000000000000000003b1fb95e540d3aec6ce5d178d4c1526bf2cd3f55b15e` |
| 575 | `2027-01-01T10:06:59Z` | 649 | `a10cada1b7b7df62b7f14d7f0d467d69289c3fab9031f1e61acd78f01b9afaf6` | 0.2 / 0.0 | [982611](https://mempool.space/block/00000000000000000000f74d466a1cf1af9782116350704bf1cba560651c6d22) | `00000000000000000000f74d466a1cf1af9782116350704bf1cba560651c6d22` |
| 576 | `2027-01-01T12:06:59Z` | 650 | `452026e97cf892f2ee8c459fdca03fd85eb6b537b16a015df580c03ca79d491b` | 0.694 / 0.0 | [982617](https://mempool.space/block/000000000000000000009d5ea185b84d4e99a80b313f7811c6c2ea339296e45d) | `000000000000000000009d5ea185b84d4e99a80b313f7811c6c2ea339296e45d` |
| 577 | `2027-01-01T13:06:55Z` | 651 | `dc3a43347f84c226ec8c4c505779c739db389e6b4d9ac13f0237a3ef24a4aed4` | 0.409 / 0.0 | [982620](https://mempool.space/block/000000000000000000012a2bb22d73f41f991b97557aa7e91b4ab2983e23e4d8) | `000000000000000000012a2bb22d73f41f991b97557aa7e91b4ab2983e23e4d8` |
| 578 | `2027-01-01T14:07:09Z` | 652 | `54c2b2eb27d24248a32374b5745d849d57c1b9ef60a85af1ec8d97605f1113ea` | 1.562 / 0.0 | [982625](https://mempool.space/block/00000000000000000000bf82d47bb951b1a8930d61e27f1798097abb4b7a9379) | `00000000000000000000bf82d47bb951b1a8930d61e27f1798097abb4b7a9379` |
| 579 | `2027-01-01T15:07:02Z` | 653 | `c353d8e396f6991cd290407f5aacd300eaa32943261a587271e876002e9fa775` | 1.864 / 0.0 | [982635](https://mempool.space/block/00000000000000000001d953978e01b95d47f07a2bdf37d60184d2ac930dcf24) | `00000000000000000001d953978e01b95d47f07a2bdf37d60184d2ac930dcf24` |
| 580 | `2027-01-01T16:06:53Z` | 654 | `a199fffee070c52084a962836858fc6ae3908961ca33ee2967c16c05eeb0f2b2` | 2.407 / 0.0 | [982640](https://mempool.space/block/00000000000000000000414115af5657abad255747bf7888b59c7a673a547d3b) | `00000000000000000000414115af5657abad255747bf7888b59c7a673a547d3b` |
| 581 | `2027-01-01T17:07:12Z` | 655 | `fa8ec43f5e24a8934c982379b44bcaad0eb6349fa6224ccdf1b3c314fffa2b18` | 1.631 / 0.0 | [982649](https://mempool.space/block/000000000000000000000a5f9c17d47b4c9fa4fe75ea353d08a9444bd1f6e69a) | `000000000000000000000a5f9c17d47b4c9fa4fe75ea353d08a9444bd1f6e69a` |
| 582 | `2027-01-01T18:06:53Z` | 656 | `6f699151eb53f9bf374f11e8b2b35a5b1c6f02e594c12124a7ccdb19589bc85a` | 1.221 / 0.0 | [982651](https://mempool.space/block/00000000000000000001e6732470f02850842a3d021692369041550b0efe7f7c) | `00000000000000000001e6732470f02850842a3d021692369041550b0efe7f7c` |
| 583 | `2027-01-01T19:07:11Z` | 657 | `6516b4c320eeecd4b6dcd1eaae21e6e49e785c23f861bfea3d1350378714a087` | 0.784 / 0.0 | [982653](https://mempool.space/block/0000000000000000000156a0f9a0521021ca82ee4c424a2d723e2dad7a2796cb) | `0000000000000000000156a0f9a0521021ca82ee4c424a2d723e2dad7a2796cb` |
| 584 | `2027-01-01T20:32:57Z` | 658 | `728567e6322c2f8c28a9aaf7954ddbdef60a76bfe4e623d07037c5927f766de8` | 1.185 / 0.0 | [982668](https://mempool.space/block/0000000000000000000083972bd3cbc4cd165d0d620d543792634053b760ad37) | `0000000000000000000083972bd3cbc4cd165d0d620d543792634053b760ad37` |
| 585 | `2027-01-01T21:06:50Z` | 659 | `a0c0f18c32ab72d1cc090ac8d5ed2423fd0f8dc2a0afbc7406a6faa1c34088a3` | 1.189 / 0.0 | [982668](https://mempool.space/block/0000000000000000000083972bd3cbc4cd165d0d620d543792634053b760ad37) | `0000000000000000000083972bd3cbc4cd165d0d620d543792634053b760ad37` |
| 586 | `2027-01-01T22:07:19Z` | 660 | `f930fb792f59809599d35f7f6b62bb15e18a53eca58ccc44471060b3a1080886` | 2.443 / 0.0 | [982675](https://mempool.space/block/0000000000000000000043ed237433ed17e0ad24f24caf5fcb3657928227c5da) | `0000000000000000000043ed237433ed17e0ad24f24caf5fcb3657928227c5da` |
| 587 | `2027-01-01T22:18:06Z` | 660 | `b1136f162792cd74e44bf7dde0e38d3d6cc76fa7ba2697f42399ee0e8c29e6b5` | 20.692 / 0.0 | [982678](https://mempool.space/block/000000000000000000005f9a0060278c2910107643d904a2a66ab544dbfe84d9) | `000000000000000000005f9a0060278c2910107643d904a2a66ab544dbfe84d9` |
| 588 | `2027-01-01T23:07:06Z` | 661 | `5c334b86a78bd9f2a530a782b6c1decf8bb8f8b90696c601032a285ba4316898` | 4.008 / 0.0 | [982681](https://mempool.space/block/00000000000000000000a07916231f38b11eacc83fa76cde2277b8e3d8ff4b41) | `00000000000000000000a07916231f38b11eacc83fa76cde2277b8e3d8ff4b41` |
| 589 | `2027-01-01T23:12:18Z` | 661 | `105c6df44ecd57aa84fe9320e4a38679dab17e3bbd5514beb5591ad106315ee5` | 14.896 / 0.0 | [982681](https://mempool.space/block/00000000000000000000a07916231f38b11eacc83fa76cde2277b8e3d8ff4b41) | `00000000000000000000a07916231f38b11eacc83fa76cde2277b8e3d8ff4b41` |
| 590 | `2027-01-02T00:09:12Z` | 662 | `17436806b38ac0761322f1ef5b801c31c8fd16c2939b7310105d79f34a9faae1` | 6.956 / 0.0 | [982685](https://mempool.space/block/00000000000000000000ed175698775de519cf3eab389397ad0c1cdeffb115f5) | `00000000000000000000ed175698775de519cf3eab389397ad0c1cdeffb115f5` |
| 591 | `2027-01-02T01:07:01Z` | 663 | `7644a09f8612524bd4b2c88a305ce33b265f239a308dd7dced569779cc60c72a` | 5.421 / 0.0 | [982695](https://mempool.space/block/0000000000000000000161d3fd80c4ef968e26c6087f19291f2e2bc96869359f) | `0000000000000000000161d3fd80c4ef968e26c6087f19291f2e2bc96869359f` |
| 592 | `2027-01-02T02:07:19Z` | 664 | `e2f9d4e51433bc6dd2edb12bd9cffa1003571774339ffb15c25be499c9028ef0` | 1.472 / 0.0 | [982700](https://mempool.space/block/00000000000000000001e68f4a873db879a5ca5fbe064addaba2bf43d40af44f) | `00000000000000000001e68f4a873db879a5ca5fbe064addaba2bf43d40af44f` |
| 593 | `2027-01-02T03:07:26Z` | 665 | `2f9ae446b1f25f0e84f6b86e2c21499b80a95fbeb2eaa272b725f505e0d3f388` | 1.036 / 0.0 | [982704](https://mempool.space/block/00000000000000000001ea85b401822ba00dc843e616f0cbfdd62958397c8433) | `00000000000000000001ea85b401822ba00dc843e616f0cbfdd62958397c8433` |
| 594 | `2027-01-02T04:07:15Z` | 666 | `23155165f986c11881a6ca4de1f7871b31899fc9eb136823ef92b6905399acc9` | 1.752 / 0.0 | [982713](https://mempool.space/block/00000000000000000000d499608cb6bdc8150f2b7428de9de4c119e27867b2d8) | `00000000000000000000d499608cb6bdc8150f2b7428de9de4c119e27867b2d8` |
| 595 | `2027-01-02T05:07:05Z` | 667 | `9003b304fb7399477d0c822953b2775b75a3b3537de448b0e41df781667a20d9` | 0.562 / 0.0 | [982716](https://mempool.space/block/000000000000000000001e96bbf75d00fefc770d1db560de06cc025b52f99d63) | `000000000000000000001e96bbf75d00fefc770d1db560de06cc025b52f99d63` |
| 596 | `2027-01-02T06:07:11Z` | 668 | `bf72ef888276d06fe978d5637db7ddf44933e3306a2fb67c3a85868b233e384c` | 2.924 / 0.0 | pending | `stamped_to_ots_calendars_pending_block` |
| 597 | `2027-01-02T06:09:07Z` | 668 | `fcabcbb056b9c879d34f243a0d0bcd4d28905ef885c652664d25e1e45442c572` | 6.737 / 0.0 | pending | `stamped_to_ots_calendars_pending_block` |


