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
| Seals & Decisions Anchored | `569` Merkle seals (`569` BTC-confirmed), `643` hourly decisions, `34` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=569`) | Merkle `d446ecd0afed9220ca492dbfd97dcc0898b613c707364be86e4fc555c4158d56` -> BTC Block [982556](https://mempool.space/block/0000000000000000000107937baef037affe54d5fe09e83fa1f58ddd737b0664) (`0000000000000000000107937baef037affe54d5fe09e83fa1f58ddd737b0664`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `643` (`2027-01-01T02:06:47+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1267.12 | +26.71% | 14.49% | 1.000 | 5957.38 | 1267.12 | 0.00 | 13.25 | 23.50 | 0 | 397 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1261.82 | +26.18% | 13.77% | 1.000 | 6738.83 | 1204.10 | 57.72 | 13.55 | 23.65 | 0 | 346 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1236.09 | +23.61% | 13.54% | 1.000 | 4933.54 | 1179.24 | 56.85 | 21.44 | 22.46 | 0 | 287 | FALSE |
| 4 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1154.51 | +15.45% | 7.45% | 1.000 | 21029.51 | 0.00 | 1154.51 | 15.39 | 26.24 | 0 | 0 | FALSE |
| 5 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1137.61 | +13.76% | 12.68% | 1.000 | 6210.15 | 1079.88 | 57.72 | 9.41 | 20.62 | 0 | 415 | FALSE |
| 6 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1090.49 | +9.05% | 16.04% | 1.000 | 3156.16 | 1090.49 | 0.00 | 46.50 | 16.79 | 0 | 161 | FALSE |
| 7 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1085.10 | +8.51% | 16.79% | 0.026 | 23.26 | 1085.10 | 0.00 | 5.23 | 12.07 | 0 | 539 | FALSE |
| 8 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1062.10 | +6.21% | 17.79% | 0.028 | 670.97 | 904.82 | 157.28 | 7.51 | 14.09 | 0 | 462 | FALSE |
| 9 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1061.40 | +6.14% | 18.83% | 1.000 | 2215.84 | 1061.40 | 0.00 | 16.47 | 17.81 | 0 | 314 | FALSE |
| 10 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1059.77 | +5.98% | 17.87% | 0.028 | 653.46 | 904.50 | 155.26 | 16.02 | 13.64 | 0 | 622 | FALSE |
| 11 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1056.94 | +5.69% | 17.13% | 1.000 | 5751.84 | 999.21 | 57.73 | 15.06 | 17.89 | 2 | 450 | FALSE |
| 12 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1055.10 | +5.51% | 19.17% | 1.000 | 2333.70 | 1055.10 | 0.00 | 28.44 | 19.32 | 0 | 360 | FALSE |
| 13 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1045.90 | +4.59% | 15.60% | 0.024 | 545.45 | 889.32 | 156.58 | 6.69 | 11.83 | 0 | 624 | FALSE |
| 14 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1045.42 | +4.54% | 18.84% | 1.000 | 1869.97 | 1045.42 | 0.00 | 11.34 | 11.47 | 0 | 0 | FALSE |
| 15 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 1017.28 | +1.73% | 19.44% | 1.000 | 1859.31 | 1017.28 | 0.00 | 28.67 | 17.23 | 0 | 345 | FALSE |
| 16 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1014.35 | +1.43% | 2.93% | 1.000 | 353.82 | 1014.35 | 0.00 | 5.22 | 6.71 | 0 | 280 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 1013.37 | +1.34% | 25.34% | 1.000 | 3158.55 | 1013.37 | 0.00 | 15.94 | 16.80 | 0 | 375 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 923.89 | -7.61% | 31.67% | 1.000 | 1739.28 | 923.89 | 0.00 | 12.72 | 13.72 | 0 | 409 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 894.39 | -10.56% | 26.06% | 1.000 | 1701.51 | 894.39 | 0.00 | 10.78 | 13.23 | 0 | 399 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 780.26 | -21.97% | 26.67% | 1.000 | 290.98 | 780.26 | 0.00 | 14.65 | 4.84 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 766.33 | -23.37% | 27.14% | 1.000 | 343.25 | 766.33 | 0.00 | 5.95 | 5.99 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 545 | `2026-12-31T05:06:45Z` | 623 | `66dad6ec0e3e8d2f57df0edf298fbddd327d8a2d11aea0aaa86ee89a3795adf5` | 4.733 / 0.056 | [982406](https://mempool.space/block/00000000000000000002135c8a2753d245873940257874093145b2fa08851906) | `00000000000000000002135c8a2753d245873940257874093145b2fa08851906` |
| 546 | `2026-12-31T05:08:31Z` | 623 | `ddd4a8e880c70bff0e8c3291636ff447e9882090cae39c380f0f89f96aadf68d` | 9.226 / 0.42 | [982406](https://mempool.space/block/00000000000000000002135c8a2753d245873940257874093145b2fa08851906) | `00000000000000000002135c8a2753d245873940257874093145b2fa08851906` |
| 547 | `2026-12-31T06:06:46Z` | 624 | `68a3398947c421da13b992e7195c60d0c9258fdc3d29be02322af28b60c0ff85` | 0.538 / 0.1 | [982406](https://mempool.space/block/00000000000000000002135c8a2753d245873940257874093145b2fa08851906) | `00000000000000000002135c8a2753d245873940257874093145b2fa08851906` |
| 548 | `2026-12-31T07:07:13Z` | 625 | `95e079576c8d94c76f89a0524bcca73155ef4081e486cf98c1368c47b5b92856` | 1.498 / 0.185 | [982416](https://mempool.space/block/00000000000000000000c20053e3bda3ba57ecdfe7ac74f9f2f50b494ad0b641) | `00000000000000000000c20053e3bda3ba57ecdfe7ac74f9f2f50b494ad0b641` |
| 549 | `2026-12-31T08:06:58Z` | 626 | `d5c4d94336e36ba9d38d9be63295a695ffce62aee76181b89cd68ca56d0463e0` | 3.809 / 0.39 | [982416](https://mempool.space/block/00000000000000000000c20053e3bda3ba57ecdfe7ac74f9f2f50b494ad0b641) | `00000000000000000000c20053e3bda3ba57ecdfe7ac74f9f2f50b494ad0b641` |
| 550 | `2026-12-31T09:07:20Z` | 627 | `75bac7c115651191d4d661650846eff5b3939fe3ab842ba126d41ca9c36450b7` | 2.655 / 0.379 | [982419](https://mempool.space/block/00000000000000000000c55c66472bfbb2e397a857e2b76d46d33daf7963cf4f) | `00000000000000000000c55c66472bfbb2e397a857e2b76d46d33daf7963cf4f` |
| 551 | `2026-12-31T10:07:01Z` | 628 | `5aa647ff04da28058a426d00bc905171608d9611dbbfdca64d62fb42382c64fd` | 2.66 / 0.265 | [982430](https://mempool.space/block/0000000000000000000129df26e3f6b75f31873ae64c725a4d3bd0bb9d8d51fe) | `0000000000000000000129df26e3f6b75f31873ae64c725a4d3bd0bb9d8d51fe` |
| 552 | `2026-12-31T11:07:03Z` | 629 | `e3c46293502fec9bb699f3af86b0e654e2d3f1b3c48b50206a3f1b985f1d6205` | 3.076 / 0.176 | [982436](https://mempool.space/block/0000000000000000000145b1f831733afc5e3532f6f11b0203c76c471e7ff52f) | `0000000000000000000145b1f831733afc5e3532f6f11b0203c76c471e7ff52f` |
| 553 | `2026-12-31T12:07:14Z` | 630 | `4cd7530e797bd51f244b7cf2177507999b90a34506169803a521ce3972b03788` | 1.216 / 0.117 | [982454](https://mempool.space/block/00000000000000000001ea9c8996593e39343d3c4d54f4c0076c438c24a06255) | `00000000000000000001ea9c8996593e39343d3c4d54f4c0076c438c24a06255` |
| 554 | `2026-12-31T13:07:04Z` | 631 | `cfb1984c28f9446e978b308c99f4cc27d372a74241241e693a64480766397338` | 1.063 / 0.633 | [982463](https://mempool.space/block/0000000000000000000085da15bea8b4384702af10ef7e4c9d11a2c43b433402) | `0000000000000000000085da15bea8b4384702af10ef7e4c9d11a2c43b433402` |
| 555 | `2026-12-31T14:06:48Z` | 632 | `dd83d76f7f464ee087b57f55657b36dac66e636a5a27090dea559de49a6fafe1` | 1.774 / 0.316 | [982480](https://mempool.space/block/00000000000000000001761008a2be23766902887619b53d10853fb785580dae) | `00000000000000000001761008a2be23766902887619b53d10853fb785580dae` |
| 556 | `2026-12-31T15:07:17Z` | 633 | `417055751276df50b713f5c90ec8f7d5278a6d64be8c7d510d3302fff010ce78` | 2.242 / 0.335 | [982480](https://mempool.space/block/00000000000000000001761008a2be23766902887619b53d10853fb785580dae) | `00000000000000000001761008a2be23766902887619b53d10853fb785580dae` |
| 557 | `2026-12-31T16:07:09Z` | 634 | `358930b3162237f0f4baf55bdce003d8de6865286a6bb3856c2134ea2aa5036d` | 5.687 / 0.98 | [982484](https://mempool.space/block/000000000000000000003964ef8caa2b6fb3834b72628f8a2a19e23418679beb) | `000000000000000000003964ef8caa2b6fb3834b72628f8a2a19e23418679beb` |
| 558 | `2026-12-31T17:06:52Z` | 635 | `2ff9565c8bdd7379dad97db282a7c7bcd3009e2be3bbfbc249c6ae56f60ecc7d` | 1.388 / 0.451 | [982491](https://mempool.space/block/00000000000000000000366b3aebec3b701b0ad837a2312f6a1d05316362a84a) | `00000000000000000000366b3aebec3b701b0ad837a2312f6a1d05316362a84a` |
| 559 | `2026-12-31T17:08:24Z` | 635 | `87273bf504644276831a9fb934aae65fe4bf4f901cef92b541c98f9c80ce3dd8` | 9.476 / 0.352 | [982491](https://mempool.space/block/00000000000000000000366b3aebec3b701b0ad837a2312f6a1d05316362a84a) | `00000000000000000000366b3aebec3b701b0ad837a2312f6a1d05316362a84a` |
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


