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
| Seals & Decisions Anchored | `584` Merkle seals (`583` BTC-confirmed), `658` hourly decisions, `34` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=583`) | Merkle `6516b4c320eeecd4b6dcd1eaae21e6e49e785c23f861bfea3d1350378714a087` -> BTC Block [982653](https://mempool.space/block/0000000000000000000156a0f9a0521021ca82ee4c424a2d723e2dad7a2796cb) (`0000000000000000000156a0f9a0521021ca82ee4c424a2d723e2dad7a2796cb`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `658` (`2027-01-01T20:32:53+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1284.33 | +28.43% | 14.49% | 1.000 | 1.31 | 1284.33 | 0.00 | 14.14 | 23.57 | 0 | 404 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1278.69 | +27.87% | 13.77% | 1.000 | 1052.77 | 1220.97 | 57.72 | 14.40 | 23.72 | 0 | 353 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1246.18 | +24.62% | 13.54% | 1.000 | 1037.16 | 1189.33 | 56.85 | 22.61 | 22.55 | 0 | 294 | FALSE |
| 4 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1154.52 | +15.45% | 7.45% | 1.000 | 21029.51 | 0.00 | 1154.52 | 15.39 | 26.24 | 0 | 0 | FALSE |
| 5 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1153.79 | +15.38% | 12.68% | 1.000 | 1052.35 | 1096.06 | 57.72 | 10.19 | 20.68 | 0 | 424 | FALSE |
| 6 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1121.35 | +12.13% | 16.04% | 1.000 | 3203.94 | 1121.35 | 0.00 | 46.50 | 20.13 | 0 | 161 | FALSE |
| 7 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1085.03 | +8.50% | 16.79% | 0.026 | 23.57 | 1085.03 | 0.00 | 5.23 | 12.08 | 0 | 539 | FALSE |
| 8 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1072.64 | +7.26% | 18.83% | 1.000 | 373.37 | 1072.64 | 0.00 | 17.32 | 18.19 | 0 | 314 | FALSE |
| 9 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1072.59 | +7.26% | 17.13% | 1.000 | 1052.29 | 1014.87 | 57.73 | 15.77 | 17.94 | 2 | 459 | FALSE |
| 10 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1061.83 | +6.18% | 17.79% | 0.028 | 671.54 | 904.55 | 157.28 | 7.51 | 14.11 | 0 | 462 | FALSE |
| 11 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1059.76 | +5.98% | 19.17% | 1.000 | 361.59 | 1059.76 | 0.00 | 30.25 | 19.71 | 0 | 360 | FALSE |
| 12 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1059.51 | +5.95% | 17.87% | 0.028 | 654.01 | 904.25 | 155.26 | 16.02 | 13.66 | 0 | 622 | FALSE |
| 13 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1053.89 | +5.39% | 18.84% | 1.000 | 0.00 | 1053.89 | 0.00 | 12.19 | 11.42 | 0 | 0 | FALSE |
| 14 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1045.72 | +4.57% | 15.60% | 0.024 | 545.74 | 889.14 | 156.58 | 6.69 | 11.83 | 0 | 624 | FALSE |
| 15 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 1023.62 | +2.36% | 25.34% | 1.000 | 356.40 | 1023.62 | 0.00 | 17.22 | 17.14 | 0 | 375 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 1022.76 | +2.28% | 19.44% | 1.000 | 349.62 | 1022.76 | 0.00 | 30.06 | 17.61 | 0 | 345 | FALSE |
| 17 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1017.01 | +1.70% | 2.93% | 1.000 | 358.89 | 1017.01 | 0.00 | 5.22 | 7.14 | 0 | 280 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 934.62 | -6.54% | 31.67% | 1.000 | 287.66 | 934.62 | 0.00 | 13.39 | 14.06 | 0 | 409 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 905.06 | -9.49% | 26.06% | 1.000 | 278.11 | 905.06 | 0.00 | 11.44 | 13.57 | 0 | 399 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 784.68 | -21.53% | 26.67% | 1.000 | 0.00 | 784.68 | 0.00 | 14.91 | 4.83 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 771.80 | -22.82% | 27.14% | 1.000 | 0.00 | 771.80 | 0.00 | 6.11 | 5.98 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 560 | `2026-12-31T19:10:29Z` | 636 | `cd3b9a157edf0b271cbf814849e5093981fb3d7f99999fd35ddcb3b1198ffb18` | 0.811 / 0.157 | [982504](https://mempool.space/block/00000000000000000001a5383a4d9437e0ec470798362c5a7203867d3bca5dd9) | `00000000000000000001a5383a4d9437e0ec470798362c5a7203867d3bca5dd9` |
| 561 | `2026-12-31T20:07:03Z` | 637 | `2fa271cfd6aa6da26e51159669f0ad71d950752a1ba5d8d71343ebc679a74dde` | 2.108 / 0.456 | [982512](https://mempool.space/block/00000000000000000001c486baf2e13546616803e0b6e73040d1daeabfbd6833) | `00000000000000000001c486baf2e13546616803e0b6e73040d1daeabfbd6833` |
| 562 | `2026-12-31T21:06:48Z` | 638 | `3e4aba4e161c2060436ba80b749335ae65d56edc9ef90cd64d4ac6248840680e` | 0.907 / 0.195 | [982518](https://mempool.space/block/00000000000000000000a6e54558e4f27d614dbc69fe8f1192bc0d9b756999f3) | `00000000000000000000a6e54558e4f27d614dbc69fe8f1192bc0d9b756999f3` |
| 563 | `2026-12-31T22:36:18Z` | 639 | `68d1485b9455158d8b352392e15a51561330ba7ac916a4cd8e94504dc3537667` | 0.535 / 0.0 | [982525](https://mempool.space/block/000000000000000000008b99a1a564eee327ff27db14cf39b2ee46770e50f359) | `000000000000000000008b99a1a564eee327ff27db14cf39b2ee46770e50f359` |
| 564 | `2026-12-31T22:38:34Z` | 639 | `006cc9d5d776dc705827294854bd27515dd740235227e3a8f40c326dae53e47a` | 7.404 / 0.0 | [982526](https://mempool.space/block/000000000000000000004d8a4b517155612e6bff4d28a9370376106dd102d0e2) | `000000000000000000004d8a4b517155612e6bff4d28a9370376106dd102d0e2` |
| 565 | `2026-12-31T23:07:08Z` | 640 | `3ab43f7550e29050ce9efb84601f68aa9d087ac42085fbf2514eba8858a106b0` | 3.115 / 0.0 | [982532](https://mempool.space/block/00000000000000000000fa8da08f8bff12a959b24ac6f8a5245d6d8abd2e19e1) | `00000000000000000000fa8da08f8bff12a959b24ac6f8a5245d6d8abd2e19e1` |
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
| 584 | `2027-01-01T20:32:57Z` | 658 | `728567e6322c2f8c28a9aaf7954ddbdef60a76bfe4e623d07037c5927f766de8` | 1.185 / 0.0 | pending | `stamped_to_ots_calendars_pending_block` |


