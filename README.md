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
| Seals & Decisions Anchored | `421` Merkle seals (`412` BTC-confirmed), `507` hourly decisions, `19` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=412`) | Merkle `fa581d29923c896007921ad0b26520a300a892df64db9fbdb647860c043a3049` -> BTC Block [981591](https://mempool.space/block/00000000000000000001442b2e55e3f47e9f6104fc09b7a3b205bba013850825) (`00000000000000000001442b2e55e3f47e9f6104fc09b7a3b205bba013850825`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `507` (`2026-12-26T05:06:58+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1218.13 | +21.81% | 14.49% | 1.000 | 241.83 | 1218.13 | 0.00 | 7.88 | 21.74 | 0 | 357 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1210.37 | +21.04% | 13.77% | 1.000 | 1131.94 | 1155.78 | 54.59 | 8.21 | 21.62 | 0 | 296 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1204.90 | +20.49% | 13.54% | 1.000 | 1110.37 | 1150.98 | 53.91 | 14.88 | 20.54 | 0 | 243 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1096.24 | +9.62% | 15.85% | 0.168 | 411.81 | 1096.24 | 0.00 | 4.58 | 11.32 | 0 | 398 | FALSE |
| 5 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1091.87 | +9.19% | 7.45% | 1.000 | 18051.67 | 0.00 | 1091.87 | 13.18 | 18.46 | 0 | 0 | FALSE |
| 6 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1087.94 | +8.79% | 12.68% | 1.000 | 1107.92 | 1033.35 | 54.59 | 4.35 | 18.82 | 0 | 366 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1074.09 | +7.41% | 16.67% | 0.186 | 1229.64 | 919.00 | 155.09 | 6.51 | 12.99 | 0 | 318 | FALSE |
| 8 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1069.34 | +6.93% | 13.66% | 0.244 | 1229.18 | 914.75 | 154.59 | 5.29 | 10.60 | 0 | 379 | FALSE |
| 9 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1068.67 | +6.87% | 16.97% | 0.165 | 1127.47 | 915.42 | 153.25 | 14.18 | 12.67 | 0 | 445 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1015.99 | +1.60% | 19.17% | 1.000 | 280.36 | 1015.99 | 0.00 | 21.51 | 16.96 | 0 | 285 | FALSE |
| 11 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1015.52 | +1.55% | 18.84% | 1.000 | 0.00 | 1015.52 | 0.00 | 8.45 | 11.52 | 0 | 0 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1010.54 | +1.05% | 17.13% | 1.000 | 1078.93 | 955.95 | 54.59 | 10.42 | 16.21 | 2 | 389 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1006.49 | +0.65% | 18.83% | 1.000 | 293.58 | 1006.49 | 0.00 | 12.59 | 15.70 | 0 | 241 | FALSE |
| 14 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 993.98 | -0.60% | 1.54% | 1.000 | 289.79 | 993.98 | 0.00 | 4.29 | 4.56 | 0 | 220 | FALSE |
| 15 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 978.83 | -2.12% | 19.44% | 1.000 | 259.94 | 978.83 | 0.00 | 22.32 | 15.08 | 0 | 279 | FALSE |
| 16 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 958.11 | -4.19% | 14.68% | 1.000 | 2255.39 | 958.11 | 0.00 | 38.31 | 10.10 | 0 | 105 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 951.15 | -4.89% | 25.34% | 1.000 | 259.11 | 951.15 | 0.00 | 10.85 | 14.71 | 0 | 293 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 874.92 | -12.51% | 31.67% | 1.000 | 239.44 | 874.92 | 0.00 | 9.73 | 11.94 | 0 | 316 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 846.35 | -15.36% | 26.06% | 1.000 | 231.99 | 846.35 | 0.00 | 7.88 | 11.51 | 0 | 300 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 768.41 | -23.16% | 26.67% | 1.000 | 0.00 | 768.41 | 0.00 | 12.81 | 5.01 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 753.18 | -24.68% | 27.14% | 1.000 | 0.00 | 753.18 | 0.00 | 5.25 | 6.12 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 397 | `2026-12-25T02:07:01Z` | 483 | `6fdf425df4cad3b5ab09f5a547f38f955ad725df06fcfcf0e160d763ddec372f` | 0.967 / 0.0 | [981499](https://mempool.space/block/000000000000000000009cc6455fb48cc4cf138e21f0ba4f5a1537782df88a33) | `000000000000000000009cc6455fb48cc4cf138e21f0ba4f5a1537782df88a33` |
| 398 | `2026-12-25T05:23:32Z` | 484 | `398027e4718432302945f92e2b5aa1d4d107126ba9a4ede2345265a3efd67f93` | 1.541 / 0.0 | [981518](https://mempool.space/block/000000000000000000010c8f331733b5e7b8ced5e1beb80c0ced6312bab80348) | `000000000000000000010c8f331733b5e7b8ced5e1beb80c0ced6312bab80348` |
| 399 | `2026-12-25T06:06:58Z` | 485 | `6dc7c39bec15ab193bad1e85da2ea272d850705440de16af9d8c08298bc00489` | 2.222 / 0.0 | [981522](https://mempool.space/block/0000000000000000000021cbcbf6f7f0fd2b26b38a466b1b100a57b9141bb05f) | `0000000000000000000021cbcbf6f7f0fd2b26b38a466b1b100a57b9141bb05f` |
| 400 | `2026-12-25T07:06:49Z` | 486 | `12d91d17fce59f5a6245420ccf4959b1c29692a819c81f0178023dee822abbdf` | 0.705 / 0.0 | [981531](https://mempool.space/block/000000000000000000017859fed1caf722e11b40eeea798974d4e9fd60bdb949) | `000000000000000000017859fed1caf722e11b40eeea798974d4e9fd60bdb949` |
| 401 | `2026-12-25T08:07:14Z` | 487 | `15b6de66d17cbcdddbca2ab39f70c6b9753019b868ad49fd3f324045095e9ab8` | 2.394 / 0.0 | [981536](https://mempool.space/block/000000000000000000004958b30fcd058c554a27fdb5a0e99a1d5880915cc3e8) | `000000000000000000004958b30fcd058c554a27fdb5a0e99a1d5880915cc3e8` |
| 402 | `2026-12-25T09:06:58Z` | 488 | `bbca8f709522d37ef7c2e4792a530e620fb38d4d009bfad12412fe533da69f6d` | 0.367 / 0.0 | [981539](https://mempool.space/block/00000000000000000001a0211dd284bca2d80605c8ea8682270dd20da592245c) | `00000000000000000001a0211dd284bca2d80605c8ea8682270dd20da592245c` |
| 403 | `2026-12-25T10:46:02Z` | 489 | `43de0de6fb161415015edbc90ae45b7483b5be2e9c1c69bd54d123610b8800f9` | 2.967 / 0.0 | [981544](https://mempool.space/block/00000000000000000000a025cbec8cc2fbfb21980c5a5ad18d0299bc8c60598c) | `00000000000000000000a025cbec8cc2fbfb21980c5a5ad18d0299bc8c60598c` |
| 404 | `2026-12-25T11:07:03Z` | 490 | `48f4abf41cc33adb99934eb04c2e16d724fa87b8fae866d06ccbcb3e1df31e9e` | 1.393 / 0.0 | [981549](https://mempool.space/block/000000000000000000000a9c210a1e3eb76d27a078532a75a614f2834ce88be2) | `000000000000000000000a9c210a1e3eb76d27a078532a75a614f2834ce88be2` |
| 405 | `2026-12-25T12:17:03Z` | 491 | `94de28e956a03b1b9c177ae2a1e409f068963aaa58ba7ebee057617f5303d78d` | 1.244 / 0.0 | [981555](https://mempool.space/block/000000000000000000017a86ce5570dbcb9f56593187ef798ecec0ce8b2bf43d) | `000000000000000000017a86ce5570dbcb9f56593187ef798ecec0ce8b2bf43d` |
| 406 | `2026-12-25T13:07:10Z` | 492 | `213c7ffd774c8f2b1edd35f4d698ea6aeb0bf23bdca1edb11963e41f0bd26727` | 2.278 / 0.0 | [981555](https://mempool.space/block/000000000000000000017a86ce5570dbcb9f56593187ef798ecec0ce8b2bf43d) | `000000000000000000017a86ce5570dbcb9f56593187ef798ecec0ce8b2bf43d` |
| 407 | `2026-12-25T14:07:07Z` | 493 | `6228e23be24e249a67fb888b4b963a93ae2deffe9eccfdc8f79da64c0b6b9f82` | 0.629 / 0.0 | [981559](https://mempool.space/block/000000000000000000001b929b487f4e2521bb2d121edfd04ed9370a64893bf5) | `000000000000000000001b929b487f4e2521bb2d121edfd04ed9370a64893bf5` |
| 408 | `2026-12-25T15:06:58Z` | 494 | `77cfc32fdf2276886a9bb23dbfed3e662288f7eebd8a42c2adc5bf043a3d26ab` | 5.401 / 0.0 | [981569](https://mempool.space/block/00000000000000000001a6105269d030af60336686a92a5d11520f221072208b) | `00000000000000000001a6105269d030af60336686a92a5d11520f221072208b` |
| 409 | `2026-12-25T16:07:15Z` | 495 | `8c8ee4810e00a87885d398646c5e06bf8e44f4137503df75255f9556c9591b4f` | 3.12 / 0.0 | [981574](https://mempool.space/block/0000000000000000000077558ce6e0cacabe62d9c536f29f20de12b1c34e0e8a) | `0000000000000000000077558ce6e0cacabe62d9c536f29f20de12b1c34e0e8a` |
| 410 | `2026-12-25T17:10:22Z` | 496 | `8ad2f980e322c08350f81fa3f304fc344a69f6e46434a2aba93e1f478887471e` | 0.883 / 0.0 | [981580](https://mempool.space/block/00000000000000000000b2586cfa7685eb287cf882f69e1b196a32461751a283) | `00000000000000000000b2586cfa7685eb287cf882f69e1b196a32461751a283` |
| 411 | `2026-12-25T18:13:32Z` | 497 | `a3b8d59f98fbca94574247a403ccf89355bd3c20b1f0a256a076a8277894ea5a` | 0.205 / 0.0 | [981584](https://mempool.space/block/00000000000000000000d51ee2e84964dd4414e6d0126ee537d7e6922e6a06df) | `00000000000000000000d51ee2e84964dd4414e6d0126ee537d7e6922e6a06df` |
| 412 | `2026-12-25T19:10:24Z` | 498 | `fa581d29923c896007921ad0b26520a300a892df64db9fbdb647860c043a3049` | 0.207 / 0.0 | [981591](https://mempool.space/block/00000000000000000001442b2e55e3f47e9f6104fc09b7a3b205bba013850825) | `00000000000000000001442b2e55e3f47e9f6104fc09b7a3b205bba013850825` |
| 413 | `2026-12-25T20:07:02Z` | 499 | `a535ba35a10993eb5276f36cf9214132ec2d023744d6f3a1a2aa0301656e68cb` | 0.162 / 0.0 | pending | `stamped_to_ots_calendars_pending_block` |
| 414 | `2026-12-25T21:07:20Z` | 500 | `1209a17b8d771babd976f3ad54ef059313c2101f0c8e7fe91b1fd16bcc4c2c1e` | 0.524 / 0.0 | pending | `stamped_to_ots_calendars_pending_block` |
| 415 | `2026-12-25T22:06:55Z` | 501 | `a233b682c0defa1937bda6b6a2c727182d3071e660d48d3ea97166f9d25ab7a7` | 1.348 / 0.0 | pending | `stamped_to_ots_calendars_pending_block` |
| 416 | `2026-12-26T00:09:29Z` | 502 | `21e01bf8d22421780c5bdf2f9c991ed87c3bbe2a8376b9dda27c2d1e5d6edda1` | 0.614 / 0.0 | pending | `stamped_to_ots_calendars_pending_block` |
| 417 | `2026-12-26T01:07:08Z` | 503 | `73df17d9b799f824a17b482e347b019e25b0dfc365c2598a1a03d66f006e6f3b` | 0.276 / 0.0 | pending | `stamped_to_ots_calendars_pending_block` |
| 418 | `2026-12-26T02:06:52Z` | 504 | `f88a563528cf76e8c55c18be56983149c68d543765f61c00e54694c6ba5520eb` | 1.191 / 0.0 | pending | `stamped_to_ots_calendars_pending_block` |
| 419 | `2026-12-26T03:06:47Z` | 505 | `3504a00b90957cd9df5c20174b4c3b3f3099d807324ed4a923ac1abf380d1a31` | 0.191 / 0.0 | pending | `stamped_to_ots_calendars_pending_block` |
| 420 | `2026-12-26T04:07:11Z` | 506 | `87ccde0c3a39e8fafc0ae0d17dd32d3c1d2ad3097ec4cd4aa2329da20777926d` | 3.686 / 0.0 | pending | `stamped_to_ots_calendars_pending_block` |
| 421 | `2026-12-26T05:07:01Z` | 507 | `2207e01a7a671fb575bb7d931031efb844e04695568bf755899b959cfb025121` | 0.612 / 0.0 | pending | `stamped_to_ots_calendars_pending_block` |


