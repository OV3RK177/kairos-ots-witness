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
| Seals & Decisions Anchored | `318` Merkle seals (`318` BTC-confirmed), `406` hourly decisions, `16` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=318`) | Merkle `e5c0e09dce18d4da449d7ce8bfe6d1d2b7284513a242298f02daedf5f7d9b95c` -> BTC Block [981022](https://mempool.space/block/000000000000000000010ebf66037341a08da8e8e6b4d7a7f0e7cc8ef299d3f1) (`000000000000000000010ebf66037341a08da8e8e6b4d7a7f0e7cc8ef299d3f1`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `406` (`2026-12-21T05:07:13+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1222.28 | +22.23% | 14.49% | 1.000 | 314.78 | 1222.28 | 0.00 | 7.60 | 21.70 | 0 | 298 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1215.34 | +21.53% | 13.77% | 1.000 | 1142.52 | 1159.72 | 55.62 | 7.77 | 21.31 | 0 | 231 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1210.33 | +21.03% | 13.54% | 1.000 | 1128.85 | 1155.24 | 55.09 | 14.01 | 20.23 | 0 | 187 | FALSE |
| 4 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1112.41 | +11.24% | 7.45% | 1.000 | 16869.17 | 0.00 | 1112.41 | 9.73 | 12.96 | 0 | 0 | FALSE |
| 5 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1106.01 | +10.60% | 15.46% | 0.217 | 688.26 | 1106.01 | 0.00 | 3.99 | 11.55 | 0 | 277 | FALSE |
| 6 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1092.73 | +9.27% | 12.68% | 1.000 | 1109.77 | 1037.12 | 55.62 | 3.94 | 18.49 | 0 | 296 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1086.26 | +8.63% | 16.14% | 0.245 | 1511.50 | 930.18 | 156.08 | 5.68 | 13.00 | 0 | 225 | FALSE |
| 8 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1079.43 | +7.94% | 16.51% | 0.218 | 1379.26 | 925.11 | 154.32 | 12.41 | 12.67 | 0 | 319 | FALSE |
| 9 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1077.90 | +7.79% | 13.38% | 0.291 | 1409.79 | 922.42 | 155.47 | 4.52 | 10.58 | 0 | 261 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1020.61 | +2.06% | 19.17% | 1.000 | 408.02 | 1020.61 | 0.00 | 19.78 | 16.77 | 0 | 223 | FALSE |
| 11 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1015.52 | +1.55% | 18.84% | 1.000 | 0.00 | 1015.52 | 0.00 | 8.45 | 11.52 | 0 | 0 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1014.96 | +1.50% | 17.13% | 1.000 | 1077.17 | 959.34 | 55.62 | 10.05 | 15.88 | 2 | 320 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1009.81 | +0.98% | 18.83% | 1.000 | 398.40 | 1009.81 | 0.00 | 11.67 | 15.51 | 0 | 186 | FALSE |
| 14 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 997.30 | -0.27% | 1.54% | 1.000 | 399.90 | 997.30 | 0.00 | 3.38 | 4.38 | 0 | 167 | FALSE |
| 15 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 996.53 | -0.35% | 12.47% | 1.000 | 3085.27 | 996.53 | 0.00 | 30.66 | 8.98 | 0 | 72 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 983.00 | -1.70% | 19.44% | 1.000 | 391.04 | 983.00 | 0.00 | 20.66 | 14.89 | 0 | 219 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 953.33 | -4.67% | 25.34% | 1.000 | 323.66 | 953.33 | 0.00 | 10.09 | 14.52 | 0 | 225 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 877.29 | -12.27% | 31.67% | 1.000 | 287.74 | 877.29 | 0.00 | 9.04 | 11.78 | 0 | 238 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 848.73 | -15.13% | 26.06% | 1.000 | 278.55 | 848.73 | 0.00 | 7.22 | 11.35 | 0 | 226 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 768.41 | -23.16% | 26.67% | 1.000 | 0.00 | 768.41 | 0.00 | 12.81 | 5.01 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 753.18 | -24.68% | 27.14% | 1.000 | 0.00 | 753.18 | 0.00 | 5.25 | 6.12 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 294 | `2026-12-20T02:07:24Z` | 382 | `1fa0dbe99a6d53cd820636158e8877ee85582567f8f2861ff8725eb38ac7df4f` | 0.232 / 2.149 | [980863](https://mempool.space/block/0000000000000000000202e117929890e4e8046bc5455df50b0c7fb0d8bb8c9e) | `0000000000000000000202e117929890e4e8046bc5455df50b0c7fb0d8bb8c9e` |
| 295 | `2026-12-20T03:07:16Z` | 383 | `864aa3dc14f274947c7a8ed1f00e38ab60079cbc49e443827b6f1acb5c7255d7` | 2.507 / 2.149 | [980871](https://mempool.space/block/0000000000000000000043360986b7c340921748c430c8ee729ddfee4ace166c) | `0000000000000000000043360986b7c340921748c430c8ee729ddfee4ace166c` |
| 296 | `2026-12-20T04:07:12Z` | 384 | `c3084729f0433e4703e1b87cf640989b0250dbbff166c45589d8aa34cff63140` | 4.902 / 2.149 | [980876](https://mempool.space/block/0000000000000000000137020ef15a27941faa76486cfbf5a28d78d5ed6a71b3) | `0000000000000000000137020ef15a27941faa76486cfbf5a28d78d5ed6a71b3` |
| 297 | `2026-12-20T05:06:56Z` | 385 | `57a64a47850b21a4598089e0582f2ad79ebb00bc3f75a748dcd144e71ca24857` | 0.521 / 2.149 | [980881](https://mempool.space/block/0000000000000000000106dbfc4b07a1933c84567912af28c8b1df6ad1cd040e) | `0000000000000000000106dbfc4b07a1933c84567912af28c8b1df6ad1cd040e` |
| 298 | `2026-12-20T06:07:14Z` | 386 | `cf90b4bfd510cb04f325e294cfa5bd006378987f250cb5bae7f60f50a52e7d92` | 1.436 / 2.149 | [980892](https://mempool.space/block/00000000000000000000372ca9a37d03aa0630d4d7d0bae6689d0e0dff82a764) | `00000000000000000000372ca9a37d03aa0630d4d7d0bae6689d0e0dff82a764` |
| 299 | `2026-12-20T07:07:15Z` | 387 | `70fe44126ee28b5fd357cd58ecf58a01e45d98df7c3a5e07774a86035f4eac10` | 0.967 / 2.149 | [980896](https://mempool.space/block/00000000000000000001b10583aac42a3c0f58f5db6ed50b935ed898ba3cba79) | `00000000000000000001b10583aac42a3c0f58f5db6ed50b935ed898ba3cba79` |
| 300 | `2026-12-20T08:07:14Z` | 388 | `4c5a88ea2f8ae51f8327ec7df4338c75c661d3642259feeb3047d158d675174e` | 0.799 / 2.149 | [980903](https://mempool.space/block/00000000000000000000e97a0e12244c01af22a86fd268f2c73c71f1ee25473b) | `00000000000000000000e97a0e12244c01af22a86fd268f2c73c71f1ee25473b` |
| 301 | `2026-12-20T10:13:30Z` | 389 | `07ea32ccebe605dfba3cdee6dd735f2334ed5487950ba2e3c2ea4c460a3a4424` | 0.701 / 2.149 | [980910](https://mempool.space/block/0000000000000000000032a69144e3836872c2f5628388b4c8263038bdac7d67) | `0000000000000000000032a69144e3836872c2f5628388b4c8263038bdac7d67` |
| 302 | `2026-12-20T11:07:06Z` | 390 | `dcbb2fc893def2ae6b4c1d825426ec740977dac3b582cd28c5629da932e8e291` | 1.549 / 2.149 | [980916](https://mempool.space/block/000000000000000000014ae60e8de27286668bcecaf4849c0768e175230dc83d) | `000000000000000000014ae60e8de27286668bcecaf4849c0768e175230dc83d` |
| 303 | `2026-12-20T13:06:58Z` | 391 | `c4e12b5ca96b1129f5cf1cc791dd1d259dde8b06d63421517c65ce19b0574db1` | 0.643 / 2.149 | [980933](https://mempool.space/block/00000000000000000000ddc8ce194de66dd1a2ea01b998e54acb027bccdcaddf) | `00000000000000000000ddc8ce194de66dd1a2ea01b998e54acb027bccdcaddf` |
| 304 | `2026-12-20T14:07:10Z` | 392 | `aea653f2b9671a77f874cd8d058893f92dc144fbfa8993038c91343f9767e2c2` | 2.236 / 2.149 | [980939](https://mempool.space/block/000000000000000000000226ca59e69f29177d760065ce9f9a4e4d20980bfcf9) | `000000000000000000000226ca59e69f29177d760065ce9f9a4e4d20980bfcf9` |
| 305 | `2026-12-20T15:06:56Z` | 393 | `abd06a825629276ee5df7bcff9029fef379a5756baff71555db57d0baab49cc9` | 1.554 / 2.149 | [980943](https://mempool.space/block/0000000000000000000041798e1280edbe08de1b515a7090b14cd785b4aae2a0) | `0000000000000000000041798e1280edbe08de1b515a7090b14cd785b4aae2a0` |
| 306 | `2026-12-20T16:07:07Z` | 394 | `c8c002f8823ca23ca34fa0fad3c03f9b3b93fa9decd10479ab3813013fb01150` | 0.562 / 2.149 | [980952](https://mempool.space/block/00000000000000000000c81276e5eadf28c3a0e06761091811f578b690acaba5) | `00000000000000000000c81276e5eadf28c3a0e06761091811f578b690acaba5` |
| 307 | `2026-12-20T17:07:16Z` | 395 | `77b6cc550f7bf4bcce6b31545e0d604e907dd81fe719bf69734f158eabd97d6d` | 4.49 / 2.149 | [980959](https://mempool.space/block/00000000000000000001cf61ef7b2c03ef8ab5c1ce13712a3af6139b7ef2a23f) | `00000000000000000001cf61ef7b2c03ef8ab5c1ce13712a3af6139b7ef2a23f` |
| 308 | `2026-12-20T18:07:08Z` | 396 | `9743ec0ecc7b11925cd8cf7200b95077194cf4da199529a785b60f34c72a0011` | 3.799 / 2.149 | [980967](https://mempool.space/block/00000000000000000001574bdee24f5743b96a75943ec6498a1516a7e7a3675c) | `00000000000000000001574bdee24f5743b96a75943ec6498a1516a7e7a3675c` |
| 309 | `2026-12-20T20:10:17Z` | 397 | `f791caff94b3e3f872d0eb61efc9914a8b6a2b304a7fa94506183f0672e96d65` | 1.122 / 2.149 | [980979](https://mempool.space/block/0000000000000000000084c29879c148b28a27eaec27a1a9178274d0fd71a40d) | `0000000000000000000084c29879c148b28a27eaec27a1a9178274d0fd71a40d` |
| 310 | `2026-12-20T21:06:56Z` | 398 | `4554d6f3791c15a7806e08295e2d861b7ea59a505f193e84e4aadfd9037108e8` | 1.497 / 2.149 | [980983](https://mempool.space/block/000000000000000000000e0d921a3c6f639acc2df20fd7a735a6fa901e28f19c) | `000000000000000000000e0d921a3c6f639acc2df20fd7a735a6fa901e28f19c` |
| 311 | `2026-12-20T22:07:12Z` | 399 | `77f5e9e5124cbf9d878d3d5e94f2f26da2fde44538bd4d0015067e0f1209944f` | 2.522 / 0.0 | [980988](https://mempool.space/block/0000000000000000000183bc5e85cc77d73eac855291e56037b927ac72f2b328) | `0000000000000000000183bc5e85cc77d73eac855291e56037b927ac72f2b328` |
| 312 | `2026-12-20T23:07:02Z` | 400 | `fe714bdf40926e11d80c8d5d848787f9aa603dff0819822b6b8c5d5b0d4c32ff` | 3.301 / 0.094 | [980991](https://mempool.space/block/00000000000000000001f8dbeccca6da06e55ce25d061e5807731c3aa692464e) | `00000000000000000001f8dbeccca6da06e55ce25d061e5807731c3aa692464e` |
| 313 | `2026-12-21T00:09:16Z` | 401 | `a069c1425df38793ce5aab018908baeffb26c08ab2c30aaf300eb583eadc7f1c` | 0.21 / 0.23 | [980999](https://mempool.space/block/0000000000000000000153a53c6919373bf838bb56fa6b09a4b26184301b6083) | `0000000000000000000153a53c6919373bf838bb56fa6b09a4b26184301b6083` |
| 314 | `2026-12-21T01:07:15Z` | 402 | `76f36fb80b5527354c6e88db182f7c389e3abc99a38e18c577581cf4916e723d` | 0.78 / 0.216 | [981000](https://mempool.space/block/00000000000000000000da6603cdb93f3df64a6f64b6ad46f33cbe93bc743d10) | `00000000000000000000da6603cdb93f3df64a6f64b6ad46f33cbe93bc743d10` |
| 315 | `2026-12-21T02:07:10Z` | 403 | `a36cb99863013c0a304c3158b1680df273c2b61ad85edcceb085f0335a70679c` | 3.76 / 0.216 | [981009](https://mempool.space/block/000000000000000000000c7289901334504c02ed3768bba3dae1d890b6e9d3e0) | `000000000000000000000c7289901334504c02ed3768bba3dae1d890b6e9d3e0` |
| 316 | `2026-12-21T03:07:07Z` | 404 | `f72b7e409302d6a32a0b5703de3e01d77a0decac4cfc98decce70b10e6e7a968` | 3.218 / 0.104 | [981011](https://mempool.space/block/000000000000000000012944c480705e2ae34250b4c4f5d7bcd91277fe17f769) | `000000000000000000012944c480705e2ae34250b4c4f5d7bcd91277fe17f769` |
| 317 | `2026-12-21T04:06:57Z` | 405 | `90bc3e858986ff39fafa8c2f85070267a4373c6ec23032deb913539abdf6faa8` | 0.574 / 0.0 | [981017](https://mempool.space/block/0000000000000000000034ef613f2bae6d71ef57e20dbb4b66dae1dcb8dcfcd7) | `0000000000000000000034ef613f2bae6d71ef57e20dbb4b66dae1dcb8dcfcd7` |
| 318 | `2026-12-21T05:07:19Z` | 406 | `e5c0e09dce18d4da449d7ce8bfe6d1d2b7284513a242298f02daedf5f7d9b95c` | 1.171 / 0.115 | [981022](https://mempool.space/block/000000000000000000010ebf66037341a08da8e8e6b4d7a7f0e7cc8ef299d3f1) | `000000000000000000010ebf66037341a08da8e8e6b4d7a7f0e7cc8ef299d3f1` |


