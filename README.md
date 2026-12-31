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
| Seals & Decisions Anchored | `559` Merkle seals (`559` BTC-confirmed), `635` hourly decisions, `32` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=559`) | Merkle `87273bf504644276831a9fb934aae65fe4bf4f901cef92b541c98f9c80ce3dd8` -> BTC Block [982491](https://mempool.space/block/00000000000000000000366b3aebec3b701b0ad837a2312f6a1d05316362a84a) (`00000000000000000000366b3aebec3b701b0ad837a2312f6a1d05316362a84a`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `635` (`2026-12-31T17:06:47+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1252.29 | +25.23% | 14.49% | 1.000 | 5940.38 | 1252.29 | 0.00 | 13.20 | 22.19 | 0 | 390 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1246.72 | +24.67% | 13.77% | 1.000 | 6416.98 | 1189.29 | 57.43 | 13.45 | 22.34 | 0 | 338 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1227.88 | +22.79% | 13.54% | 1.000 | 4614.68 | 1171.26 | 56.62 | 21.25 | 21.48 | 0 | 280 | FALSE |
| 4 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1148.65 | +14.87% | 7.45% | 1.000 | 14946.79 | 0.00 | 1148.65 | 14.44 | 24.68 | 0 | 0 | FALSE |
| 5 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1122.55 | +12.26% | 12.68% | 1.000 | 5888.01 | 1065.12 | 57.43 | 9.32 | 19.44 | 0 | 407 | FALSE |
| 6 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1083.88 | +8.39% | 16.79% | 0.025 | 44.14 | 1083.88 | 0.00 | 5.23 | 12.04 | 0 | 517 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1060.59 | +6.06% | 17.79% | 0.027 | 518.18 | 903.50 | 157.09 | 7.48 | 14.01 | 0 | 442 | FALSE |
| 8 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1058.32 | +5.83% | 17.87% | 0.027 | 505.55 | 903.21 | 155.10 | 15.95 | 13.56 | 0 | 598 | FALSE |
| 9 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1045.55 | +4.56% | 15.60% | 0.024 | 473.69 | 889.14 | 156.41 | 6.47 | 11.75 | 0 | 567 | FALSE |
| 10 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1041.81 | +4.18% | 17.13% | 1.000 | 5448.82 | 984.38 | 57.43 | 14.98 | 16.82 | 2 | 440 | FALSE |
| 11 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1039.70 | +3.97% | 16.04% | 1.000 | 3602.23 | 1039.70 | 0.00 | 44.86 | 14.96 | 0 | 152 | FALSE |
| 12 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1039.44 | +3.94% | 19.17% | 1.000 | 2413.64 | 1039.44 | 0.00 | 28.07 | 18.74 | 0 | 349 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1037.56 | +3.76% | 18.83% | 1.000 | 2278.82 | 1037.56 | 0.00 | 16.28 | 17.38 | 0 | 303 | FALSE |
| 14 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1028.99 | +2.90% | 18.84% | 1.000 | 1853.84 | 1028.99 | 0.00 | 11.34 | 11.17 | 0 | 0 | FALSE |
| 15 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1007.14 | +0.71% | 2.93% | 1.000 | 401.74 | 1007.14 | 0.00 | 5.04 | 6.60 | 0 | 271 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 1001.97 | +0.20% | 19.44% | 1.000 | 1935.68 | 1001.97 | 0.00 | 28.31 | 16.79 | 0 | 335 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 989.56 | -1.04% | 25.34% | 1.000 | 3216.94 | 989.56 | 0.00 | 15.75 | 16.10 | 0 | 365 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 901.31 | -9.87% | 31.67% | 1.000 | 1809.21 | 901.31 | 0.00 | 12.58 | 13.41 | 0 | 394 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 872.03 | -12.80% | 26.06% | 1.000 | 1768.57 | 872.03 | 0.00 | 10.65 | 12.94 | 0 | 384 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 772.25 | -22.78% | 26.67% | 1.000 | 282.94 | 772.25 | 0.00 | 14.65 | 4.87 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 756.88 | -24.31% | 27.14% | 1.000 | 333.77 | 756.88 | 0.00 | 5.95 | 6.03 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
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
| 554 | `2026-12-31T13:07:04Z` | 631 | `cfb1984c28f9446e978b308c99f4cc27d372a74241241e693a64480766397338` | 1.063 / 0.633 | [982463](https://mempool.space/block/0000000000000000000085da15bea8b4384702af10ef7e4c9d11a2c43b433402) | `0000000000000000000085da15bea8b4384702af10ef7e4c9d11a2c43b433402` |
| 555 | `2026-12-31T14:06:48Z` | 632 | `dd83d76f7f464ee087b57f55657b36dac66e636a5a27090dea559de49a6fafe1` | 1.774 / 0.316 | [982480](https://mempool.space/block/00000000000000000001761008a2be23766902887619b53d10853fb785580dae) | `00000000000000000001761008a2be23766902887619b53d10853fb785580dae` |
| 556 | `2026-12-31T15:07:17Z` | 633 | `417055751276df50b713f5c90ec8f7d5278a6d64be8c7d510d3302fff010ce78` | 2.242 / 0.335 | [982480](https://mempool.space/block/00000000000000000001761008a2be23766902887619b53d10853fb785580dae) | `00000000000000000001761008a2be23766902887619b53d10853fb785580dae` |
| 557 | `2026-12-31T16:07:09Z` | 634 | `358930b3162237f0f4baf55bdce003d8de6865286a6bb3856c2134ea2aa5036d` | 5.687 / 0.98 | [982484](https://mempool.space/block/000000000000000000003964ef8caa2b6fb3834b72628f8a2a19e23418679beb) | `000000000000000000003964ef8caa2b6fb3834b72628f8a2a19e23418679beb` |
| 558 | `2026-12-31T17:06:52Z` | 635 | `2ff9565c8bdd7379dad97db282a7c7bcd3009e2be3bbfbc249c6ae56f60ecc7d` | 1.388 / 0.451 | [982491](https://mempool.space/block/00000000000000000000366b3aebec3b701b0ad837a2312f6a1d05316362a84a) | `00000000000000000000366b3aebec3b701b0ad837a2312f6a1d05316362a84a` |
| 559 | `2026-12-31T17:08:24Z` | 635 | `87273bf504644276831a9fb934aae65fe4bf4f901cef92b541c98f9c80ce3dd8` | 9.476 / 0.352 | [982491](https://mempool.space/block/00000000000000000000366b3aebec3b701b0ad837a2312f6a1d05316362a84a) | `00000000000000000000366b3aebec3b701b0ad837a2312f6a1d05316362a84a` |


