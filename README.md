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
| Seals & Decisions Anchored | `590` Merkle seals (`590` BTC-confirmed), `662` hourly decisions, `36` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=590`) | Merkle `17436806b38ac0761322f1ef5b801c31c8fd16c2939b7310105d79f34a9faae1` -> BTC Block [982685](https://mempool.space/block/00000000000000000000ed175698775de519cf3eab389397ad0c1cdeffb115f5) (`00000000000000000000ed175698775de519cf3eab389397ad0c1cdeffb115f5`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `662` (`2027-01-02T00:09:07+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1247.66 | +24.77% | 14.49% | 1.000 | 4180.68 | 1247.66 | 0.00 | 16.05 | 23.51 | 0 | 416 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1242.02 | +24.20% | 13.77% | 1.000 | 5232.26 | 1184.30 | 57.72 | 16.31 | 23.66 | 0 | 363 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1226.85 | +22.69% | 13.54% | 1.000 | 3126.88 | 1170.00 | 56.85 | 24.52 | 22.52 | 0 | 304 | FALSE |
| 4 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1154.51 | +15.45% | 7.45% | 1.000 | 21029.51 | 0.00 | 1154.51 | 15.39 | 26.24 | 0 | 0 | FALSE |
| 5 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1136.83 | +13.68% | 16.04% | 1.000 | 3554.74 | 1136.83 | 0.00 | 48.20 | 20.39 | 0 | 167 | FALSE |
| 6 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1112.88 | +11.29% | 12.68% | 1.000 | 4292.57 | 1055.15 | 57.72 | 11.67 | 20.62 | 0 | 438 | FALSE |
| 7 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1085.64 | +8.56% | 16.79% | 0.026 | 21.40 | 1085.64 | 0.00 | 5.24 | 12.08 | 0 | 564 | FALSE |
| 8 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1062.89 | +6.29% | 17.79% | 0.029 | 659.72 | 905.61 | 157.28 | 7.51 | 14.11 | 0 | 482 | FALSE |
| 9 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1060.44 | +6.04% | 17.87% | 0.028 | 642.31 | 905.18 | 155.26 | 16.03 | 13.66 | 0 | 647 | FALSE |
| 10 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1045.85 | +4.59% | 15.60% | 0.024 | 534.97 | 889.27 | 156.58 | 6.80 | 11.83 | 0 | 687 | FALSE |
| 11 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1045.53 | +4.55% | 18.83% | 1.000 | 1635.20 | 1045.53 | 0.00 | 18.13 | 18.20 | 0 | 325 | FALSE |
| 12 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1037.55 | +3.75% | 19.17% | 1.000 | 1349.13 | 1037.55 | 0.00 | 31.61 | 19.72 | 0 | 373 | FALSE |
| 13 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1035.94 | +3.59% | 17.13% | 1.000 | 5231.80 | 978.22 | 57.73 | 17.68 | 17.87 | 2 | 469 | FALSE |
| 14 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1025.68 | +2.57% | 18.84% | 1.000 | 1290.16 | 1025.68 | 0.00 | 12.78 | 11.38 | 0 | 0 | FALSE |
| 15 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1018.66 | +1.87% | 2.93% | 1.000 | 390.51 | 1018.66 | 0.00 | 5.43 | 7.17 | 0 | 287 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 1000.53 | +0.05% | 19.44% | 1.000 | 1328.24 | 1000.53 | 0.00 | 31.40 | 17.62 | 0 | 354 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 979.14 | -2.09% | 25.34% | 1.000 | 2373.16 | 979.14 | 0.00 | 18.37 | 17.12 | 0 | 386 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 917.62 | -8.24% | 31.67% | 1.000 | 1171.39 | 917.62 | 0.00 | 13.98 | 14.07 | 0 | 422 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 888.62 | -11.14% | 26.06% | 1.000 | 1135.78 | 888.62 | 0.00 | 12.01 | 13.57 | 0 | 413 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 771.91 | -22.81% | 26.67% | 1.000 | 570.09 | 771.91 | 0.00 | 15.44 | 4.82 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 761.87 | -23.81% | 27.14% | 1.000 | 456.51 | 761.87 | 0.00 | 6.32 | 5.97 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 566 | `2027-01-01T00:09:12Z` | 641 | `5eff1cc9f39cdd722f748afef88936096b239c2a2bdd7a4faf5956815a9b57fb` | 1.623 / 0.0 | [982540](https://mempool.space/block/00000000000000000001ff64c185866ae964deaee57d37397e0078b59d910029) | `00000000000000000001ff64c185866ae964deaee57d37397e0078b59d910029` |
| 567 | `2027-01-01T01:06:56Z` | 642 | `43bd9267e41bf81070bc469d219d69b226468b8a39ef2bbc6471bea5db72e637` | 2.438 / 0.0 | [982547](https://mempool.space/block/00000000000000000000e85aa0edd80d77f473a68126ac7cf23890638f5fdf50) | `00000000000000000000e85aa0edd80d77f473a68126ac7cf23890638f5fdf50` |
| 568 | `2027-01-01T01:08:40Z` | 642 | `d65fbb4307833a0200016e1e975393520e19c281d431ec6d14e6e25cc634c36b` | 4.016 / 0.0 | [982547](https://mempool.space/block/00000000000000000000e85aa0edd80d77f473a68126ac7cf23890638f5fdf50) | `00000000000000000000e85aa0edd80d77f473a68126ac7cf23890638f5fdf50` |
| 569 | `2027-01-01T02:06:51Z` | 643 | `d446ecd0afed9220ca492dbfd97dcc0898b613c707364be86e4fc555c4158d56` | 0.529 / 0.0 | [982556](https://mempool.space/block/0000000000000000000107937baef037affe54d5fe09e83fa1f58ddd737b0664) | `0000000000000000000107937baef037affe54d5fe09e83fa1f58ddd737b0664` |
| 570 | `2027-01-01T03:23:06Z` | 644 | `8b6d1ebee7749924335f0fea52a7e16f08ac130e88b5a2528904223018d61978` | 0.231 / 0.0 | [982565](https://mempool.space/block/000000000000000000021b9233bddf1c3ecf71c30d08836a0ad274c57cb25adc) | `000000000000000000021b9233bddf1c3ecf71c30d08836a0ad274c57cb25adc` |
| 571 | `2027-01-01T05:30:06Z` | 645 | `1c34f5881535814fa1631fc4f931c1d62824499c8cfdd354c961da444e18f7ed` | 0.653 / 0.0 | [982582](https://mempool.space/block/000000000000000000014645cef3a410d38e5b101c2c8018a141fe860eb976ff) | `000000000000000000014645cef3a410d38e5b101c2c8018a141fe860eb976ff` |
| 572 | `2027-01-01T06:06:53Z` | 646 | `8f85bc5793678e232bce709965e9280d97d42be8df8a387f468bfc84f72d3b75` | 0.565 / 0.0 | [982585](https://mempool.space/block/000000000000000000018f42c931dc15e25c860d33f9d4c57934ea00cb148e6c) | `000000000000000000018f42c931dc15e25c860d33f9d4c57934ea00cb148e6c` |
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


