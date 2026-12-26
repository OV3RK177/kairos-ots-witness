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
| Seals & Decisions Anchored | `438` Merkle seals (`438` BTC-confirmed), `524` hourly decisions, `19` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=438`) | Merkle `88241ba2ed972f89f7e2ec05d4ba42675701222294d6f408b48b3e9107564eb1` -> BTC Block [981746](https://mempool.space/block/000000000000000000014ca46334548e1dc651f542897449d48179e0ba4a69db) (`000000000000000000014ca46334548e1dc651f542897449d48179e0ba4a69db`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `524` (`2026-12-26T22:06:47+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1219.53 | +21.95% | 14.49% | 1.000 | 242.20 | 1219.53 | 0.00 | 7.88 | 21.75 | 0 | 357 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1211.70 | +21.17% | 13.77% | 1.000 | 1132.30 | 1157.11 | 54.59 | 8.21 | 21.64 | 0 | 296 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1206.21 | +20.62% | 13.54% | 1.000 | 1110.72 | 1152.30 | 53.91 | 14.88 | 20.56 | 0 | 243 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1097.71 | +9.77% | 15.85% | 0.168 | 412.71 | 1097.71 | 0.00 | 4.58 | 11.36 | 0 | 398 | FALSE |
| 5 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1091.87 | +9.19% | 7.45% | 1.000 | 18051.67 | 0.00 | 1091.87 | 13.18 | 18.46 | 0 | 0 | FALSE |
| 6 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1089.14 | +8.91% | 12.68% | 1.000 | 1108.25 | 1034.54 | 54.59 | 4.35 | 18.83 | 0 | 366 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1075.80 | +7.58% | 16.72% | 0.186 | 1230.71 | 920.70 | 155.09 | 6.51 | 13.03 | 0 | 318 | FALSE |
| 8 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1071.18 | +7.12% | 13.71% | 0.244 | 1230.36 | 916.60 | 154.59 | 5.29 | 10.65 | 0 | 379 | FALSE |
| 9 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1070.12 | +7.01% | 17.07% | 0.165 | 1128.37 | 916.87 | 153.25 | 14.18 | 12.71 | 0 | 445 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1016.27 | +1.63% | 19.17% | 1.000 | 279.78 | 1016.27 | 0.00 | 21.51 | 17.04 | 0 | 285 | FALSE |
| 11 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1015.52 | +1.55% | 18.84% | 1.000 | 0.00 | 1015.52 | 0.00 | 8.45 | 11.52 | 0 | 0 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1011.60 | +1.16% | 17.13% | 1.000 | 1079.19 | 957.00 | 54.59 | 10.42 | 16.22 | 2 | 389 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1007.00 | +0.70% | 18.83% | 1.000 | 292.76 | 1007.00 | 0.00 | 12.59 | 15.78 | 0 | 241 | FALSE |
| 14 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 994.50 | -0.55% | 1.54% | 1.000 | 288.99 | 994.50 | 0.00 | 4.29 | 4.64 | 0 | 220 | FALSE |
| 15 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 979.00 | -2.10% | 19.44% | 1.000 | 259.29 | 979.00 | 0.00 | 22.32 | 15.15 | 0 | 279 | FALSE |
| 16 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 960.62 | -3.94% | 14.84% | 1.000 | 2250.65 | 960.62 | 0.00 | 38.31 | 10.18 | 0 | 105 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 951.52 | -4.85% | 25.34% | 1.000 | 258.20 | 951.52 | 0.00 | 10.85 | 14.79 | 0 | 293 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 875.28 | -12.47% | 31.67% | 1.000 | 238.58 | 875.28 | 0.00 | 9.73 | 12.01 | 0 | 316 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 846.72 | -15.33% | 26.06% | 1.000 | 231.15 | 846.72 | 0.00 | 7.88 | 11.58 | 0 | 300 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 768.41 | -23.16% | 26.67% | 1.000 | 0.00 | 768.41 | 0.00 | 12.81 | 5.01 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 753.18 | -24.68% | 27.14% | 1.000 | 0.00 | 753.18 | 0.00 | 5.25 | 6.12 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 414 | `2026-12-25T21:07:20Z` | 500 | `1209a17b8d771babd976f3ad54ef059313c2101f0c8e7fe91b1fd16bcc4c2c1e` | 0.524 / 0.0 | [981599](https://mempool.space/block/000000000000000000010cddfb5977b460c2682493a38109cbadbace4eeeda5c) | `000000000000000000010cddfb5977b460c2682493a38109cbadbace4eeeda5c` |
| 415 | `2026-12-25T22:06:55Z` | 501 | `a233b682c0defa1937bda6b6a2c727182d3071e660d48d3ea97166f9d25ab7a7` | 1.348 / 0.0 | [981605](https://mempool.space/block/00000000000000000000242065418f75ae3d23b6aa44572b58844781dfb18bfd) | `00000000000000000000242065418f75ae3d23b6aa44572b58844781dfb18bfd` |
| 416 | `2026-12-26T00:09:29Z` | 502 | `21e01bf8d22421780c5bdf2f9c991ed87c3bbe2a8376b9dda27c2d1e5d6edda1` | 0.614 / 0.0 | [981616](https://mempool.space/block/0000000000000000000072bb80767efc1bf24daceaff8d86f3b092a9ed83a1c9) | `0000000000000000000072bb80767efc1bf24daceaff8d86f3b092a9ed83a1c9` |
| 417 | `2026-12-26T01:07:08Z` | 503 | `73df17d9b799f824a17b482e347b019e25b0dfc365c2598a1a03d66f006e6f3b` | 0.276 / 0.0 | [981625](https://mempool.space/block/00000000000000000001fc767ca1d2eccb0cb41c8d6683b552658f4328d24ea9) | `00000000000000000001fc767ca1d2eccb0cb41c8d6683b552658f4328d24ea9` |
| 418 | `2026-12-26T02:06:52Z` | 504 | `f88a563528cf76e8c55c18be56983149c68d543765f61c00e54694c6ba5520eb` | 1.191 / 0.0 | [981632](https://mempool.space/block/00000000000000000001088c7e35e4c9b9676d4221b20e6da1d25b6a03839f78) | `00000000000000000001088c7e35e4c9b9676d4221b20e6da1d25b6a03839f78` |
| 419 | `2026-12-26T03:06:47Z` | 505 | `3504a00b90957cd9df5c20174b4c3b3f3099d807324ed4a923ac1abf380d1a31` | 0.191 / 0.0 | [981635](https://mempool.space/block/000000000000000000002e0205b7180c474983faf072774c617ca054f1e02bfb) | `000000000000000000002e0205b7180c474983faf072774c617ca054f1e02bfb` |
| 420 | `2026-12-26T04:07:11Z` | 506 | `87ccde0c3a39e8fafc0ae0d17dd32d3c1d2ad3097ec4cd4aa2329da20777926d` | 3.686 / 0.0 | [981640](https://mempool.space/block/00000000000000000000f26660d15869b83e01339288c56aa49e252c2346763a) | `00000000000000000000f26660d15869b83e01339288c56aa49e252c2346763a` |
| 421 | `2026-12-26T05:07:01Z` | 507 | `2207e01a7a671fb575bb7d931031efb844e04695568bf755899b959cfb025121` | 0.612 / 0.0 | [981647](https://mempool.space/block/00000000000000000000b00336bdcfe234cc3ee857ad12430be30f576419606b) | `00000000000000000000b00336bdcfe234cc3ee857ad12430be30f576419606b` |
| 422 | `2026-12-26T06:23:12Z` | 508 | `6752e8eaabc615992ec11a506167281be461b2a171957793e3e5f20212c99abd` | 2.527 / 0.0 | [981652](https://mempool.space/block/00000000000000000001c9b9a68cfc0ec9541cd12cb7e5380f0ca0d02c29c44c) | `00000000000000000001c9b9a68cfc0ec9541cd12cb7e5380f0ca0d02c29c44c` |
| 423 | `2026-12-26T07:10:34Z` | 509 | `a76946c3b044934d4536bba745b6ba797c7b6eab44550a49efe0089a8f9933cb` | 0.642 / 0.0 | [981660](https://mempool.space/block/000000000000000000001cae4b691af34ed86e4cb99ca22a3fb03bdf225f4569) | `000000000000000000001cae4b691af34ed86e4cb99ca22a3fb03bdf225f4569` |
| 424 | `2026-12-26T08:07:16Z` | 510 | `f1f88f4ad32bc4fc9c7ebba316c1d0ed851f7d728a739e100b4c84ba63829cd1` | 0.861 / 0.0 | [981666](https://mempool.space/block/000000000000000000000b1f4a43aeffe658cb4fe6e19981ecfab988c986b1f6) | `000000000000000000000b1f4a43aeffe658cb4fe6e19981ecfab988c986b1f6` |
| 425 | `2026-12-26T09:10:25Z` | 511 | `6b283aabaaf9d936a47bc5508f629ae0b606be376a183f5f08351d5c277f7399` | 1.276 / 0.0 | [981672](https://mempool.space/block/000000000000000000019f9df6e7d3bf6020d2477da18f06576e21214b243ae2) | `000000000000000000019f9df6e7d3bf6020d2477da18f06576e21214b243ae2` |
| 426 | `2026-12-26T10:07:03Z` | 512 | `7bea9667266aa9e0363a653c4449f71c416c94561fbee2615a28a6b72b828e6b` | 3.192 / 0.0 | [981674](https://mempool.space/block/00000000000000000001f5c21ec34d395f226d18043eb1358f68f34a7ddc316b) | `00000000000000000001f5c21ec34d395f226d18043eb1358f68f34a7ddc316b` |
| 427 | `2026-12-26T11:07:14Z` | 513 | `70791837754fedab7350a4e68cce9ed02a06ff844b2e09dd3474a1e9b0ad93fd` | 1.313 / 0.0 | [981680](https://mempool.space/block/0000000000000000000160e5cfcbab41538070f1598e637f1bc752c0bd111870) | `0000000000000000000160e5cfcbab41538070f1598e637f1bc752c0bd111870` |
| 428 | `2026-12-26T12:13:34Z` | 514 | `c04866385f768b3097f287f88c592b5aaebb01dac9054bb9ea4efedd33ed3117` | 0.378 / 0.0 | [981689](https://mempool.space/block/000000000000000000018567aad4cec4efffaed57016c699734ca6d507146fab) | `000000000000000000018567aad4cec4efffaed57016c699734ca6d507146fab` |
| 429 | `2026-12-26T13:13:38Z` | 515 | `8ae987ab34a7bda8fbac4fece5c0f6236cd2847bf6f781593f440e4b1bc1a16a` | 0.776 / 0.0 | [981689](https://mempool.space/block/000000000000000000018567aad4cec4efffaed57016c699734ca6d507146fab) | `000000000000000000018567aad4cec4efffaed57016c699734ca6d507146fab` |
| 430 | `2026-12-26T14:07:12Z` | 516 | `8786faba52177bc869587092e2b804d19657acf356de871a75f483510774ed47` | 1.265 / 0.0 | [981698](https://mempool.space/block/000000000000000000013cea058227ea7468d59bf2931da44c0e34a2114d0a40) | `000000000000000000013cea058227ea7468d59bf2931da44c0e34a2114d0a40` |
| 431 | `2026-12-26T15:19:57Z` | 517 | `05a2c46e5c19ebc5d484767bd2e35b37057e39b7eb3c42e15c8cfac2313b737c` | 3.594 / 0.0 | [981700](https://mempool.space/block/000000000000000000000a3581e3699454a6e0a5a7287fc3372490383a5d0a5a) | `000000000000000000000a3581e3699454a6e0a5a7287fc3372490383a5d0a5a` |
| 432 | `2026-12-26T16:06:56Z` | 518 | `a256c29b39f00374d0380b743c29666a27c6cd9035a68fdd90693b916c399887` | 0.192 / 0.0 | [981703](https://mempool.space/block/00000000000000000000b27258533a29761f27144aafa828ee27292eb21d0cc5) | `00000000000000000000b27258533a29761f27144aafa828ee27292eb21d0cc5` |
| 433 | `2026-12-26T17:07:08Z` | 519 | `ce1c0341a40c5f3f93dd41cae1f9d33b7ca38fa27c500bc794c636af6ec5051b` | 3.609 / 0.0 | [981709](https://mempool.space/block/000000000000000000001c2f88023896834fd9ed295957f6b0a91d6d029d279a) | `000000000000000000001c2f88023896834fd9ed295957f6b0a91d6d029d279a` |
| 434 | `2026-12-26T18:32:44Z` | 520 | `fca5fac89482e30e243fbc4541fc7ccf920fcca4351c83ef5c15727e6ebfd879` | 0.205 / 0.0 | [981719](https://mempool.space/block/00000000000000000000d461b4dd996e54131128416b329ec99faae6fceaafc9) | `00000000000000000000d461b4dd996e54131128416b329ec99faae6fceaafc9` |
| 435 | `2026-12-26T19:07:08Z` | 521 | `a91e9c395ea6ad7751fa7833e1497f3bacc5f3fa62c5ff1530c210ec0b13ba97` | 1.928 / 0.0 | [981722](https://mempool.space/block/00000000000000000001f62c515da17c688a2577cf479fa920646629adca7863) | `00000000000000000001f62c515da17c688a2577cf479fa920646629adca7863` |
| 436 | `2026-12-26T20:06:54Z` | 522 | `8cc0622f865302a4b3a1ac3a014697d168e77430ada62c42726ac1c0aa2408f0` | 0.317 / 0.0 | [981731](https://mempool.space/block/0000000000000000000012badff3378d5d7fe37ac9cfcb8baebf44a67e93843c) | `0000000000000000000012badff3378d5d7fe37ac9cfcb8baebf44a67e93843c` |
| 437 | `2026-12-26T21:07:09Z` | 523 | `6af9e643d74efe0d1880143e2a909ff660d1c7bb7c61ef4cc72457edb4836c19` | 0.361 / 0.0 | [981742](https://mempool.space/block/00000000000000000001fedf137c92dc1f0d47a0ade494950c7f66fdeca4f9ca) | `00000000000000000001fedf137c92dc1f0d47a0ade494950c7f66fdeca4f9ca` |
| 438 | `2026-12-26T22:06:49Z` | 524 | `88241ba2ed972f89f7e2ec05d4ba42675701222294d6f408b48b3e9107564eb1` | 2.875 / 0.0 | [981746](https://mempool.space/block/000000000000000000014ca46334548e1dc651f542897449d48179e0ba4a69db) | `000000000000000000014ca46334548e1dc651f542897449d48179e0ba4a69db` |


