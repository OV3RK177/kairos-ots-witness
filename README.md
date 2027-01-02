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
| Seals & Decisions Anchored | `603` Merkle seals (`603` BTC-confirmed), `673` hourly decisions, `38` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=603`) | Merkle `6289fa38890e437bc3d12fa50d4f0e48eeff8f1d83b93e9035464132be0b1b1d` -> BTC Block [982759](https://mempool.space/block/00000000000000000001541e0268df2efb7ec172d3f8f1f551e549120c216dc7) (`00000000000000000001541e0268df2efb7ec172d3f8f1f551e549120c216dc7`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `673` (`2027-01-02T11:07:03+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1172.64 | +17.26% | 13.54% | 1.000 | 3377.34 | 1115.79 | 56.85 | 27.25 | 23.09 | 0 | 354 | FALSE |
| 2 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1169.82 | +16.98% | 14.49% | 1.000 | 833.89 | 1169.82 | 0.00 | 17.04 | 23.56 | 0 | 474 | FALSE |
| 3 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1165.96 | +16.60% | 13.77% | 1.000 | 1632.60 | 1108.24 | 57.72 | 17.19 | 23.64 | 0 | 413 | FALSE |
| 4 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1154.51 | +15.45% | 7.45% | 1.000 | 21029.51 | 0.00 | 1154.51 | 15.39 | 26.24 | 0 | 0 | FALSE |
| 5 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1096.59 | +9.66% | 16.04% | 1.000 | 3475.27 | 1096.59 | 0.00 | 48.20 | 20.12 | 0 | 167 | FALSE |
| 6 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1085.80 | +8.58% | 16.79% | 0.026 | 20.95 | 1085.80 | 0.00 | 5.24 | 12.08 | 0 | 564 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1062.75 | +6.28% | 17.79% | 0.029 | 653.60 | 905.47 | 157.28 | 7.59 | 14.11 | 0 | 508 | FALSE |
| 8 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1060.56 | +6.06% | 17.87% | 0.028 | 641.83 | 905.29 | 155.26 | 16.03 | 13.66 | 0 | 647 | FALSE |
| 9 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1045.97 | +4.60% | 15.60% | 0.024 | 534.74 | 889.39 | 156.58 | 6.80 | 11.83 | 0 | 687 | FALSE |
| 10 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1040.89 | +4.09% | 12.68% | 1.000 | 1052.24 | 983.17 | 57.72 | 12.14 | 20.40 | 0 | 506 | FALSE |
| 11 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1015.33 | +1.53% | 2.93% | 1.000 | 381.31 | 1015.33 | 0.00 | 5.43 | 7.21 | 0 | 287 | FALSE |
| 12 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1000.96 | +0.10% | 18.83% | 1.000 | 1322.25 | 1000.96 | 0.00 | 19.15 | 18.22 | 0 | 325 | FALSE |
| 13 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 998.19 | -0.18% | 19.17% | 1.000 | 805.50 | 998.19 | 0.00 | 32.97 | 19.70 | 0 | 373 | FALSE |
| 14 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 985.47 | -1.45% | 18.84% | 1.000 | 1002.31 | 985.47 | 0.00 | 13.79 | 11.37 | 0 | 0 | FALSE |
| 15 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 963.93 | -3.61% | 17.13% | 1.000 | 1052.27 | 906.20 | 57.73 | 18.29 | 17.69 | 2 | 524 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 961.79 | -3.82% | 19.44% | 1.000 | 785.01 | 961.79 | 0.00 | 32.75 | 17.60 | 0 | 354 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 908.22 | -9.18% | 25.34% | 1.000 | 1284.33 | 908.22 | 0.00 | 19.73 | 17.05 | 0 | 386 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 887.72 | -11.23% | 31.67% | 1.000 | 1173.66 | 887.72 | 0.00 | 14.79 | 14.13 | 0 | 422 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 859.68 | -14.03% | 26.06% | 1.000 | 1137.98 | 859.68 | 0.00 | 12.80 | 13.63 | 0 | 413 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 751.54 | -24.85% | 26.67% | 1.000 | 0.00 | 751.54 | 0.00 | 15.93 | 4.75 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 745.92 | -25.41% | 27.14% | 1.000 | 0.00 | 745.92 | 0.00 | 6.52 | 5.91 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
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
| 596 | `2027-01-02T06:07:11Z` | 668 | `bf72ef888276d06fe978d5637db7ddf44933e3306a2fb67c3a85868b233e384c` | 2.924 / 0.0 | [982723](https://mempool.space/block/0000000000000000000051568684150f5e264d3bccaedb651c4f1c386ee613e2) | `0000000000000000000051568684150f5e264d3bccaedb651c4f1c386ee613e2` |
| 597 | `2027-01-02T06:09:07Z` | 668 | `fcabcbb056b9c879d34f243a0d0bcd4d28905ef885c652664d25e1e45442c572` | 6.737 / 0.0 | [982723](https://mempool.space/block/0000000000000000000051568684150f5e264d3bccaedb651c4f1c386ee613e2) | `0000000000000000000051568684150f5e264d3bccaedb651c4f1c386ee613e2` |
| 598 | `2027-01-02T07:07:14Z` | 669 | `744d6260b2524336f8cf5b1b7a3f35191607d091b084c80a3d10825938bfb6da` | 0.656 / 0.0 | [982729](https://mempool.space/block/000000000000000000017b0ebfc83cbc7c84c2dee2a669834d09c8c1127f4e07) | `000000000000000000017b0ebfc83cbc7c84c2dee2a669834d09c8c1127f4e07` |
| 599 | `2027-01-02T08:07:02Z` | 670 | `82a299b00b2943ec690d02bcaa67a3451faf51265744e02e44fe6e6669c8bec1` | 1.695 / 0.0 | [982738](https://mempool.space/block/00000000000000000001d51d2f50ba39f9a7f4f8f83b0d9ace62c7cb846ce58c) | `00000000000000000001d51d2f50ba39f9a7f4f8f83b0d9ace62c7cb846ce58c` |
| 600 | `2027-01-02T09:06:54Z` | 671 | `0b50646a39e84dcb648c97ed7b5882bf9690d3d71330c122985f2df2ec7cb24b` | 0.577 / 0.0 | [982748](https://mempool.space/block/00000000000000000000267b6043f025a0e3ad45354fcba2eb754b1e789d24f1) | `00000000000000000000267b6043f025a0e3ad45354fcba2eb754b1e789d24f1` |
| 601 | `2027-01-02T09:08:36Z` | 671 | `95c97910ce143239aa88595423bf211ac4fa2596040ed852ca808e270dbe87d0` | 7.346 / 0.0 | [982748](https://mempool.space/block/00000000000000000000267b6043f025a0e3ad45354fcba2eb754b1e789d24f1) | `00000000000000000000267b6043f025a0e3ad45354fcba2eb754b1e789d24f1` |
| 602 | `2027-01-02T10:45:49Z` | 672 | `757316b6d8d0f6c490b7832df944291eadf5ff5e577c68c04948686cd34f8234` | 0.655 / 0.0 | [982756](https://mempool.space/block/00000000000000000000bc4d8fade0d1f0d5d858b99acd57ff245af3624c0a3c) | `00000000000000000000bc4d8fade0d1f0d5d858b99acd57ff245af3624c0a3c` |
| 603 | `2027-01-02T11:07:07Z` | 673 | `6289fa38890e437bc3d12fa50d4f0e48eeff8f1d83b93e9035464132be0b1b1d` | 0.933 / 0.0 | [982759](https://mempool.space/block/00000000000000000001541e0268df2efb7ec172d3f8f1f551e549120c216dc7) | `00000000000000000001541e0268df2efb7ec172d3f8f1f551e549120c216dc7` |


