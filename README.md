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
| Seals & Decisions Anchored | `454` Merkle seals (`454` BTC-confirmed), `540` hourly decisions, `19` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=454`) | Merkle `42b10b41e0947827ec13b85afe5c1a63eab69db85cbc766bf3a7b700af9f43e0` -> BTC Block [981849](https://mempool.space/block/000000000000000000013704b835ee26ba3bfbccfdf3eddc2f0644401aad92d2) (`000000000000000000013704b835ee26ba3bfbccfdf3eddc2f0644401aad92d2`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `540` (`2026-12-27T14:07:06+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1220.19 | +22.02% | 14.49% | 1.000 | 218.82 | 1220.19 | 0.00 | 7.92 | 21.78 | 0 | 363 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1212.19 | +21.22% | 13.77% | 1.000 | 1099.54 | 1157.60 | 54.59 | 8.24 | 21.66 | 0 | 303 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1206.66 | +20.67% | 13.54% | 1.000 | 1078.29 | 1152.75 | 53.91 | 14.94 | 20.58 | 0 | 249 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1099.91 | +9.99% | 15.85% | 0.176 | 462.94 | 1099.91 | 0.00 | 4.60 | 11.49 | 0 | 414 | FALSE |
| 5 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1091.87 | +9.19% | 7.45% | 1.000 | 18051.67 | 0.00 | 1091.87 | 13.18 | 18.46 | 0 | 0 | FALSE |
| 6 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1089.57 | +8.96% | 12.68% | 1.000 | 1079.16 | 1034.98 | 54.59 | 4.37 | 18.86 | 0 | 373 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1078.21 | +7.82% | 16.72% | 0.195 | 1277.42 | 923.12 | 155.09 | 6.54 | 13.18 | 0 | 331 | FALSE |
| 8 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1073.65 | +7.37% | 13.71% | 0.255 | 1277.94 | 919.07 | 154.59 | 5.32 | 10.81 | 0 | 395 | FALSE |
| 9 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1072.22 | +7.22% | 17.07% | 0.172 | 1172.90 | 918.97 | 153.25 | 14.24 | 12.84 | 0 | 462 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1021.93 | +2.19% | 19.17% | 1.000 | 272.89 | 1021.93 | 0.00 | 21.74 | 18.21 | 0 | 298 | FALSE |
| 11 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1015.52 | +1.55% | 18.84% | 1.000 | 0.00 | 1015.52 | 0.00 | 8.45 | 11.52 | 0 | 0 | FALSE |
| 12 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1013.11 | +1.31% | 18.83% | 1.000 | 319.44 | 1013.11 | 0.00 | 12.71 | 16.94 | 0 | 253 | FALSE |
| 13 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1012.03 | +1.20% | 17.13% | 1.000 | 1052.84 | 957.44 | 54.59 | 10.44 | 16.24 | 2 | 398 | FALSE |
| 14 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1000.54 | +0.05% | 1.54% | 1.000 | 316.26 | 1000.54 | 0.00 | 4.42 | 5.78 | 0 | 229 | FALSE |
| 15 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 984.49 | -1.55% | 19.44% | 1.000 | 262.03 | 984.49 | 0.00 | 22.53 | 16.28 | 0 | 290 | FALSE |
| 16 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 974.33 | -2.57% | 14.84% | 1.000 | 2220.87 | 974.33 | 0.00 | 39.35 | 11.02 | 0 | 115 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 957.19 | -4.28% | 25.34% | 1.000 | 276.91 | 957.19 | 0.00 | 10.95 | 15.89 | 0 | 307 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 880.52 | -11.95% | 31.67% | 1.000 | 257.19 | 880.52 | 0.00 | 9.82 | 13.02 | 0 | 330 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 851.79 | -14.82% | 26.06% | 1.000 | 248.78 | 851.79 | 0.00 | 7.97 | 12.56 | 0 | 314 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 768.41 | -23.16% | 26.67% | 1.000 | 0.00 | 768.41 | 0.00 | 12.81 | 5.01 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 753.18 | -24.68% | 27.14% | 1.000 | 0.00 | 753.18 | 0.00 | 5.25 | 6.12 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 430 | `2026-12-26T14:07:12Z` | 516 | `8786faba52177bc869587092e2b804d19657acf356de871a75f483510774ed47` | 1.265 / 0.0 | [981698](https://mempool.space/block/000000000000000000013cea058227ea7468d59bf2931da44c0e34a2114d0a40) | `000000000000000000013cea058227ea7468d59bf2931da44c0e34a2114d0a40` |
| 431 | `2026-12-26T15:19:57Z` | 517 | `05a2c46e5c19ebc5d484767bd2e35b37057e39b7eb3c42e15c8cfac2313b737c` | 3.594 / 0.0 | [981700](https://mempool.space/block/000000000000000000000a3581e3699454a6e0a5a7287fc3372490383a5d0a5a) | `000000000000000000000a3581e3699454a6e0a5a7287fc3372490383a5d0a5a` |
| 432 | `2026-12-26T16:06:56Z` | 518 | `a256c29b39f00374d0380b743c29666a27c6cd9035a68fdd90693b916c399887` | 0.192 / 0.0 | [981703](https://mempool.space/block/00000000000000000000b27258533a29761f27144aafa828ee27292eb21d0cc5) | `00000000000000000000b27258533a29761f27144aafa828ee27292eb21d0cc5` |
| 433 | `2026-12-26T17:07:08Z` | 519 | `ce1c0341a40c5f3f93dd41cae1f9d33b7ca38fa27c500bc794c636af6ec5051b` | 3.609 / 0.0 | [981709](https://mempool.space/block/000000000000000000001c2f88023896834fd9ed295957f6b0a91d6d029d279a) | `000000000000000000001c2f88023896834fd9ed295957f6b0a91d6d029d279a` |
| 434 | `2026-12-26T18:32:44Z` | 520 | `fca5fac89482e30e243fbc4541fc7ccf920fcca4351c83ef5c15727e6ebfd879` | 0.205 / 0.0 | [981719](https://mempool.space/block/00000000000000000000d461b4dd996e54131128416b329ec99faae6fceaafc9) | `00000000000000000000d461b4dd996e54131128416b329ec99faae6fceaafc9` |
| 435 | `2026-12-26T19:07:08Z` | 521 | `a91e9c395ea6ad7751fa7833e1497f3bacc5f3fa62c5ff1530c210ec0b13ba97` | 1.928 / 0.0 | [981722](https://mempool.space/block/00000000000000000001f62c515da17c688a2577cf479fa920646629adca7863) | `00000000000000000001f62c515da17c688a2577cf479fa920646629adca7863` |
| 436 | `2026-12-26T20:06:54Z` | 522 | `8cc0622f865302a4b3a1ac3a014697d168e77430ada62c42726ac1c0aa2408f0` | 0.317 / 0.0 | [981731](https://mempool.space/block/0000000000000000000012badff3378d5d7fe37ac9cfcb8baebf44a67e93843c) | `0000000000000000000012badff3378d5d7fe37ac9cfcb8baebf44a67e93843c` |
| 437 | `2026-12-26T21:07:09Z` | 523 | `6af9e643d74efe0d1880143e2a909ff660d1c7bb7c61ef4cc72457edb4836c19` | 0.361 / 0.0 | [981742](https://mempool.space/block/00000000000000000001fedf137c92dc1f0d47a0ade494950c7f66fdeca4f9ca) | `00000000000000000001fedf137c92dc1f0d47a0ade494950c7f66fdeca4f9ca` |
| 438 | `2026-12-26T22:06:49Z` | 524 | `88241ba2ed972f89f7e2ec05d4ba42675701222294d6f408b48b3e9107564eb1` | 2.875 / 0.0 | [981746](https://mempool.space/block/000000000000000000014ca46334548e1dc651f542897449d48179e0ba4a69db) | `000000000000000000014ca46334548e1dc651f542897449d48179e0ba4a69db` |
| 439 | `2026-12-26T23:45:55Z` | 525 | `7eea312d7fc6ff5b9ad6ada5c57ad0dab6890383aa9e4da43f2428b54d7d6d2d` | 0.139 / 0.0 | [981758](https://mempool.space/block/000000000000000000010bfda128f210f99e16d5d5585bf42a2b82ad26ab9d50) | `000000000000000000010bfda128f210f99e16d5d5585bf42a2b82ad26ab9d50` |
| 440 | `2026-12-27T00:09:03Z` | 526 | `3c628c7f45f3a523c21620b97f44ffca3e918418cf402310a6cbfbae235b5653` | 1.362 / 0.0 | [981760](https://mempool.space/block/0000000000000000000141b0e7c769f565c9c272cc8cfd03506c2f1febebc807) | `0000000000000000000141b0e7c769f565c9c272cc8cfd03506c2f1febebc807` |
| 441 | `2026-12-27T01:06:50Z` | 527 | `3563f65a9ee0fd4d02fb301408d6ac5987661081a5e8633d2c34d81f5ca512bc` | 3.905 / 0.0 | [981767](https://mempool.space/block/0000000000000000000194713690fdc6690e4513f9462a9c771fd2cec4822ea4) | `0000000000000000000194713690fdc6690e4513f9462a9c771fd2cec4822ea4` |
| 442 | `2026-12-27T02:06:56Z` | 528 | `4fe5103c2478b4b53945d2c07dd9cc98b1e0d7883b0e0051c749dd20980a6167` | 0.159 / 0.0 | [981778](https://mempool.space/block/000000000000000000012b909b42514ffdff5b99514a2a9eab7c5d419dca2acd) | `000000000000000000012b909b42514ffdff5b99514a2a9eab7c5d419dca2acd` |
| 443 | `2026-12-27T03:06:49Z` | 529 | `a7cf6d52a1cb23e4f8f1ac4ac2446c37ef18cdec39fd8a1b5d464971809803dc` | 1.273 / 0.0 | [981784](https://mempool.space/block/000000000000000000007577efec5d7d2ac2a1c3c5c4bd7319b4d3f1274d8cca) | `000000000000000000007577efec5d7d2ac2a1c3c5c4bd7319b4d3f1274d8cca` |
| 444 | `2026-12-27T04:07:08Z` | 530 | `ad8bae55edfcb8477524bdf1ca7348555378e71819b99b0169ccb789234fce86` | 2.145 / 0.0 | [981793](https://mempool.space/block/0000000000000000000098aa73c79af2c6f98e63745925fbc1cb752d16e9ebd5) | `0000000000000000000098aa73c79af2c6f98e63745925fbc1cb752d16e9ebd5` |
| 445 | `2026-12-27T05:06:50Z` | 531 | `570e358df3580d50527816984dfa3af20dc8afe7ec82c5dee47c4d809b35f527` | 0.686 / 0.0 | [981793](https://mempool.space/block/0000000000000000000098aa73c79af2c6f98e63745925fbc1cb752d16e9ebd5) | `0000000000000000000098aa73c79af2c6f98e63745925fbc1cb752d16e9ebd5` |
| 446 | `2026-12-27T06:07:04Z` | 532 | `902f93e5540284c03a635200087d5d00894381f3624d2456e16c6f7f8f8fda5d` | 0.53 / 0.0 | [981802](https://mempool.space/block/000000000000000000006b774861c1062bc142dda6f87fac8aab99754bdb54fd) | `000000000000000000006b774861c1062bc142dda6f87fac8aab99754bdb54fd` |
| 447 | `2026-12-27T07:07:11Z` | 533 | `f0665be36492dc40940aefff45c9eb45ddd5adbf4f96ef570cd6218b1af53ed0` | 1.634 / 0.0 | [981805](https://mempool.space/block/000000000000000000001b539e38e6a4b1dcefac4bbc44acc6e2ff9b942cc93f) | `000000000000000000001b539e38e6a4b1dcefac4bbc44acc6e2ff9b942cc93f` |
| 448 | `2026-12-27T08:49:02Z` | 534 | `1b0262194dfe00582140034dfa67cbe1de9d73a0ed167b8db37940c7c14bdd26` | 1.425 / 0.0 | [981817](https://mempool.space/block/0000000000000000000155c2f98f77c2d760c2d3b8c7e4d28ecbe653f590daa2) | `0000000000000000000155c2f98f77c2d760c2d3b8c7e4d28ecbe653f590daa2` |
| 449 | `2026-12-27T09:07:05Z` | 535 | `32e4a689da704ae628424e6a09e4b8d9f00b66a770944e29608426f864aecdfe` | 0.533 / 0.0 | [981820](https://mempool.space/block/0000000000000000000233078e8a1cb942bbbf82ddc074619f30b7aef1004042) | `0000000000000000000233078e8a1cb942bbbf82ddc074619f30b7aef1004042` |
| 450 | `2026-12-27T10:06:44Z` | 536 | `306d8be2db48e5ff4289cc5602e36cbca93b2d76ae4ce17d8642eead83bf50ab` | 1.128 / 0.0 | [981824](https://mempool.space/block/00000000000000000000d66c6e9d3ce748050d4b0fbfc4fb022aaea0dfb4a2a4) | `00000000000000000000d66c6e9d3ce748050d4b0fbfc4fb022aaea0dfb4a2a4` |
| 451 | `2026-12-27T11:10:11Z` | 537 | `acffe1c34d84b1ecd2c578a434365a0f598e7be2ba1a6552cc6be734df67c465` | 0.418 / 0.0 | [981830](https://mempool.space/block/000000000000000000007a35f40823e5085707b18c5419bd88584d108026b135) | `000000000000000000007a35f40823e5085707b18c5419bd88584d108026b135` |
| 452 | `2026-12-27T12:06:48Z` | 538 | `5867692dfe8c6cd99432f00859494284e41347302b37a392ea3746bd35c41b22` | 0.907 / 0.0 | [981831](https://mempool.space/block/0000000000000000000174c5f41c162e79b830e830c88d12baa12f857d214cc0) | `0000000000000000000174c5f41c162e79b830e830c88d12baa12f857d214cc0` |
| 453 | `2026-12-27T13:07:06Z` | 539 | `a5ce86934e2f31b37327243db4caf9539a5df9fd30e629e0869cbd93072487e8` | 2.516 / 0.0 | [981839](https://mempool.space/block/000000000000000000012f370df679d01b6e88aa0e92bb0bf52dd8b69b900169) | `000000000000000000012f370df679d01b6e88aa0e92bb0bf52dd8b69b900169` |
| 454 | `2026-12-27T14:07:11Z` | 540 | `42b10b41e0947827ec13b85afe5c1a63eab69db85cbc766bf3a7b700af9f43e0` | 1.708 / 0.0 | [981849](https://mempool.space/block/000000000000000000013704b835ee26ba3bfbccfdf3eddc2f0644401aad92d2) | `000000000000000000013704b835ee26ba3bfbccfdf3eddc2f0644401aad92d2` |


