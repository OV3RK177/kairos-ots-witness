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
| Seals & Decisions Anchored | `403` Merkle seals (`401` BTC-confirmed), `489` hourly decisions, `19` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=401`) | Merkle `15b6de66d17cbcdddbca2ab39f70c6b9753019b868ad49fd3f324045095e9ab8` -> BTC Block [981536](https://mempool.space/block/000000000000000000004958b30fcd058c554a27fdb5a0e99a1d5880915cc3e8) (`000000000000000000004958b30fcd058c554a27fdb5a0e99a1d5880915cc3e8`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `489` (`2026-12-25T10:45:56+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1218.49 | +21.85% | 14.49% | 1.000 | 357.15 | 1218.49 | 0.00 | 7.84 | 21.73 | 0 | 346 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1210.54 | +21.05% | 13.77% | 1.000 | 1231.88 | 1155.95 | 54.59 | 8.17 | 21.61 | 0 | 285 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1205.11 | +20.51% | 13.54% | 1.000 | 1210.40 | 1151.20 | 53.91 | 14.79 | 20.53 | 0 | 233 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1105.32 | +10.53% | 15.85% | 0.186 | 497.29 | 1105.32 | 0.00 | 4.56 | 11.21 | 0 | 367 | FALSE |
| 5 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1091.87 | +9.19% | 7.45% | 1.000 | 18051.67 | 0.00 | 1091.87 | 13.18 | 18.46 | 0 | 0 | FALSE |
| 6 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1088.13 | +8.81% | 12.68% | 1.000 | 1197.44 | 1033.54 | 54.59 | 4.31 | 18.81 | 0 | 355 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1084.31 | +8.43% | 16.67% | 0.206 | 1315.21 | 929.21 | 155.09 | 6.49 | 12.87 | 0 | 298 | FALSE |
| 8 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1080.21 | +8.02% | 13.66% | 0.269 | 1307.75 | 925.62 | 154.59 | 5.26 | 10.47 | 0 | 349 | FALSE |
| 9 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1077.68 | +7.77% | 16.97% | 0.184 | 1212.01 | 924.43 | 153.25 | 14.12 | 12.57 | 0 | 413 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1016.92 | +1.69% | 19.17% | 1.000 | 389.57 | 1016.92 | 0.00 | 21.23 | 17.00 | 0 | 267 | FALSE |
| 11 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1015.52 | +1.55% | 18.84% | 1.000 | 0.00 | 1015.52 | 0.00 | 8.45 | 11.52 | 0 | 0 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1009.91 | +0.99% | 17.13% | 1.000 | 1149.15 | 955.32 | 54.59 | 10.38 | 16.20 | 2 | 378 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1007.16 | +0.72% | 18.83% | 1.000 | 392.54 | 1007.16 | 0.00 | 12.44 | 15.74 | 0 | 226 | FALSE |
| 14 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 994.81 | -0.52% | 1.54% | 1.000 | 396.78 | 994.81 | 0.00 | 4.14 | 4.60 | 0 | 206 | FALSE |
| 15 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 979.50 | -2.05% | 19.44% | 1.000 | 374.93 | 979.50 | 0.00 | 22.06 | 15.11 | 0 | 262 | FALSE |
| 16 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 971.57 | -2.84% | 14.68% | 1.000 | 2499.48 | 971.57 | 0.00 | 37.10 | 10.36 | 0 | 97 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 950.88 | -4.91% | 25.34% | 1.000 | 330.86 | 950.88 | 0.00 | 10.72 | 14.75 | 0 | 278 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 874.66 | -12.53% | 31.67% | 1.000 | 305.03 | 874.66 | 0.00 | 9.61 | 11.97 | 0 | 300 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 846.09 | -15.39% | 26.06% | 1.000 | 295.15 | 846.09 | 0.00 | 7.76 | 11.54 | 0 | 283 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 768.41 | -23.16% | 26.67% | 1.000 | 0.00 | 768.41 | 0.00 | 12.81 | 5.01 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 753.18 | -24.68% | 27.14% | 1.000 | 0.00 | 753.18 | 0.00 | 5.25 | 6.12 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 379 | `2026-12-24T08:07:01Z` | 465 | `6143b676ec2bb730e412a3dcc882a4fd1fb6f7753344298dd2bb7a9e29a83c10` | 3.517 / 0.202 | [981414](https://mempool.space/block/000000000000000000010d83871a036f765c1f74564e204b2b8681856b1c0bcf) | `000000000000000000010d83871a036f765c1f74564e204b2b8681856b1c0bcf` |
| 380 | `2026-12-24T09:10:30Z` | 466 | `14ee1eb03aa733f29a856069a1aabccbc852b0ecb701d0a8ea0482b7af5c72ac` | 3.705 / 0.392 | [981420](https://mempool.space/block/000000000000000000011110e47416039bd7ca857a4447375bd3fe1df3274b86) | `000000000000000000011110e47416039bd7ca857a4447375bd3fe1df3274b86` |
| 381 | `2026-12-24T10:07:15Z` | 467 | `11424a3fc24266edc74766f708ba2c7e2853981596d35a6fe8531cb0d8b73095` | 3.04 / 0.089 | [981427](https://mempool.space/block/00000000000000000001e49cf245b8d0bb3218e2ebed6de595fbc3e9c728b466) | `00000000000000000001e49cf245b8d0bb3218e2ebed6de595fbc3e9c728b466` |
| 382 | `2026-12-24T11:07:09Z` | 468 | `3e4f244c4c7cdd9824b3d251892a5a886e84be37d4c182b1283ac466c741f705` | 1.401 / 0.195 | [981434](https://mempool.space/block/00000000000000000001c6dbceadafd63bfa1c29b6598de251e59b0ec1dd493c) | `00000000000000000001c6dbceadafd63bfa1c29b6598de251e59b0ec1dd493c` |
| 383 | `2026-12-24T12:06:52Z` | 469 | `f9bd7e4657200a30d9c914b0a2e1edcd51e14ee9ec310ecb710a43c7526be9f2` | 1.257 / 0.213 | [981434](https://mempool.space/block/00000000000000000001c6dbceadafd63bfa1c29b6598de251e59b0ec1dd493c) | `00000000000000000001c6dbceadafd63bfa1c29b6598de251e59b0ec1dd493c` |
| 384 | `2026-12-24T13:07:00Z` | 470 | `9912db96821d0b7896bb8e80d2ef0ffa577514bac625a3ffed8ebd4adbafea8c` | 0.27 / 0.076 | [981434](https://mempool.space/block/00000000000000000001c6dbceadafd63bfa1c29b6598de251e59b0ec1dd493c) | `00000000000000000001c6dbceadafd63bfa1c29b6598de251e59b0ec1dd493c` |
| 385 | `2026-12-24T14:23:31Z` | 471 | `9ca3b263bfda2c79c0abc593ec2b0cfa11511f7a54464382af4e49a9d342dc61` | 1.704 / 0.113 | [981456](https://mempool.space/block/00000000000000000000102efdb8cb2667cd3bbe55e6b34aec68f8ece434a36d) | `00000000000000000000102efdb8cb2667cd3bbe55e6b34aec68f8ece434a36d` |
| 386 | `2026-12-24T15:06:52Z` | 472 | `56e513b6d13372fc9f12e7050083d47f86954063baaf261af02a3b8174d65507` | 4.675 / 0.289 | [981456](https://mempool.space/block/00000000000000000000102efdb8cb2667cd3bbe55e6b34aec68f8ece434a36d) | `00000000000000000000102efdb8cb2667cd3bbe55e6b34aec68f8ece434a36d` |
| 387 | `2026-12-24T16:07:10Z` | 473 | `9f05e1bccea184ca09431274f1ee1f76a4fbaacc0ca79bf5f9b2bb960c3f3405` | 3.583 / 0.095 | [981456](https://mempool.space/block/00000000000000000000102efdb8cb2667cd3bbe55e6b34aec68f8ece434a36d) | `00000000000000000000102efdb8cb2667cd3bbe55e6b34aec68f8ece434a36d` |
| 388 | `2026-12-24T17:07:04Z` | 474 | `54eba7406e12bc0ef5a8541f0aaf2a0d3a90426ec15a77c2d09e3856df33eab0` | 1.94 / 0.353 | [981456](https://mempool.space/block/00000000000000000000102efdb8cb2667cd3bbe55e6b34aec68f8ece434a36d) | `00000000000000000000102efdb8cb2667cd3bbe55e6b34aec68f8ece434a36d` |
| 389 | `2026-12-24T18:06:58Z` | 475 | `68ec1ba00dceaaeb2d9e60efc98690bbf29635a162e0b28065557d696c33d22e` | 4.698 / 0.106 | [981465](https://mempool.space/block/00000000000000000000179a2d1d02e6c9ca0e9400369f1efb7e00ba7d653a11) | `00000000000000000000179a2d1d02e6c9ca0e9400369f1efb7e00ba7d653a11` |
| 390 | `2026-12-24T19:06:58Z` | 476 | `8be5dcc9a11ff7840eab59d0034e4f27584d50d981a31a9e7b33975b89a30816` | 3.317 / 0.0 | [981467](https://mempool.space/block/000000000000000000020184f9c7b1f3f2cccbcd7e318f7850e023edaee3ba41) | `000000000000000000020184f9c7b1f3f2cccbcd7e318f7850e023edaee3ba41` |
| 391 | `2026-12-24T20:07:13Z` | 477 | `77ea33fa7df55b04d26acf1bbe5f36fb53fdcb3780e96a5096978a6c3905d1e3` | 1.424 / 0.0 | [981470](https://mempool.space/block/00000000000000000000b3b3175543d8655742925e6085bceb2328e300a29e13) | `00000000000000000000b3b3175543d8655742925e6085bceb2328e300a29e13` |
| 392 | `2026-12-24T21:06:53Z` | 478 | `2d20c9a0ccbc782f458d8091afaba6d2a5843101527b87ed44d340896c7fd49e` | 0.665 / 0.0 | [981474](https://mempool.space/block/000000000000000000002881e261a1c0e81794fd0d6d163e01776f415a01c763) | `000000000000000000002881e261a1c0e81794fd0d6d163e01776f415a01c763` |
| 393 | `2026-12-24T22:10:34Z` | 479 | `0f0ad1e5bb3c823452d7051955296103222c403f901975e45fb75ad8696dec48` | 1.214 / 0.0 | [981485](https://mempool.space/block/00000000000000000001a80d94601223171ce5bc99f08026cd3fe73bee252784) | `00000000000000000001a80d94601223171ce5bc99f08026cd3fe73bee252784` |
| 394 | `2026-12-24T23:07:13Z` | 480 | `d6b8b51401eccf16d6fa1daf2b6e2991f47ddf52632e1779c90c034c32305a40` | 1.682 / 0.0 | [981485](https://mempool.space/block/00000000000000000001a80d94601223171ce5bc99f08026cd3fe73bee252784) | `00000000000000000001a80d94601223171ce5bc99f08026cd3fe73bee252784` |
| 395 | `2026-12-25T00:08:58Z` | 481 | `7a59fe5701486dd775f2c55ae0936a96b60d22a695ae29c476481f67d7eb95d6` | 1.051 / 0.0 | [981490](https://mempool.space/block/000000000000000000001b3b6b91c5567f3d0a9e965c6fea17523182b5206126) | `000000000000000000001b3b6b91c5567f3d0a9e965c6fea17523182b5206126` |
| 396 | `2026-12-25T01:07:15Z` | 482 | `a71123a6892d8e6af6f841df32fff8c93f586e694a6b94a1d74bfdccb668cf19` | 1.235 / 0.0 | [981496](https://mempool.space/block/00000000000000000000c2b43eaedaed6fe990c51c05a1abd952f750860b336e) | `00000000000000000000c2b43eaedaed6fe990c51c05a1abd952f750860b336e` |
| 397 | `2026-12-25T02:07:01Z` | 483 | `6fdf425df4cad3b5ab09f5a547f38f955ad725df06fcfcf0e160d763ddec372f` | 0.967 / 0.0 | [981499](https://mempool.space/block/000000000000000000009cc6455fb48cc4cf138e21f0ba4f5a1537782df88a33) | `000000000000000000009cc6455fb48cc4cf138e21f0ba4f5a1537782df88a33` |
| 398 | `2026-12-25T05:23:32Z` | 484 | `398027e4718432302945f92e2b5aa1d4d107126ba9a4ede2345265a3efd67f93` | 1.541 / 0.0 | [981518](https://mempool.space/block/000000000000000000010c8f331733b5e7b8ced5e1beb80c0ced6312bab80348) | `000000000000000000010c8f331733b5e7b8ced5e1beb80c0ced6312bab80348` |
| 399 | `2026-12-25T06:06:58Z` | 485 | `6dc7c39bec15ab193bad1e85da2ea272d850705440de16af9d8c08298bc00489` | 2.222 / 0.0 | [981522](https://mempool.space/block/0000000000000000000021cbcbf6f7f0fd2b26b38a466b1b100a57b9141bb05f) | `0000000000000000000021cbcbf6f7f0fd2b26b38a466b1b100a57b9141bb05f` |
| 400 | `2026-12-25T07:06:49Z` | 486 | `12d91d17fce59f5a6245420ccf4959b1c29692a819c81f0178023dee822abbdf` | 0.705 / 0.0 | [981531](https://mempool.space/block/000000000000000000017859fed1caf722e11b40eeea798974d4e9fd60bdb949) | `000000000000000000017859fed1caf722e11b40eeea798974d4e9fd60bdb949` |
| 401 | `2026-12-25T08:07:14Z` | 487 | `15b6de66d17cbcdddbca2ab39f70c6b9753019b868ad49fd3f324045095e9ab8` | 2.394 / 0.0 | [981536](https://mempool.space/block/000000000000000000004958b30fcd058c554a27fdb5a0e99a1d5880915cc3e8) | `000000000000000000004958b30fcd058c554a27fdb5a0e99a1d5880915cc3e8` |
| 402 | `2026-12-25T09:06:58Z` | 488 | `bbca8f709522d37ef7c2e4792a530e620fb38d4d009bfad12412fe533da69f6d` | 0.367 / 0.0 | pending | `stamped_to_ots_calendars_pending_block` |
| 403 | `2026-12-25T10:46:02Z` | 489 | `43de0de6fb161415015edbc90ae45b7483b5be2e9c1c69bd54d123610b8800f9` | 2.967 / 0.0 | pending | `stamped_to_ots_calendars_pending_block` |


