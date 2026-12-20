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
| Seals & Decisions Anchored | `306` Merkle seals (`305` BTC-confirmed), `394` hourly decisions, `16` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=305`) | Merkle `abd06a825629276ee5df7bcff9029fef379a5756baff71555db57d0baab49cc9` -> BTC Block [980943](https://mempool.space/block/0000000000000000000041798e1280edbe08de1b515a7090b14cd785b4aae2a0) (`0000000000000000000041798e1280edbe08de1b515a7090b14cd785b4aae2a0`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `394` (`2026-12-20T16:07:02+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1225.30 | +22.53% | 14.49% | 1.000 | 1117.48 | 1225.30 | 0.00 | 7.43 | 21.69 | 0 | 291 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1218.43 | +21.84% | 13.77% | 1.000 | 1866.62 | 1162.59 | 55.84 | 7.53 | 21.24 | 0 | 223 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1213.57 | +21.36% | 13.54% | 1.000 | 1412.96 | 1158.20 | 55.37 | 13.67 | 20.16 | 0 | 179 | FALSE |
| 4 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1116.75 | +11.67% | 7.45% | 1.000 | 15211.34 | 0.00 | 1116.75 | 8.41 | 11.81 | 0 | 0 | FALSE |
| 5 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1106.93 | +10.69% | 15.46% | 0.218 | 664.45 | 1106.93 | 0.00 | 3.93 | 11.59 | 0 | 258 | FALSE |
| 6 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1095.53 | +9.55% | 12.68% | 1.000 | 1843.38 | 1039.70 | 55.84 | 3.71 | 18.43 | 0 | 288 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1087.67 | +8.77% | 16.14% | 0.247 | 1657.28 | 931.24 | 156.42 | 5.47 | 12.99 | 0 | 206 | FALSE |
| 8 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1080.97 | +8.10% | 16.51% | 0.222 | 1521.33 | 926.18 | 154.79 | 12.00 | 12.66 | 0 | 299 | FALSE |
| 9 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1079.20 | +7.92% | 13.38% | 0.293 | 1530.44 | 923.42 | 155.78 | 4.34 | 10.58 | 0 | 241 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1021.63 | +2.16% | 19.17% | 1.000 | 747.11 | 1021.63 | 0.00 | 19.07 | 16.61 | 0 | 211 | FALSE |
| 11 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1019.98 | +2.00% | 12.47% | 1.000 | 2787.09 | 1019.98 | 0.00 | 29.34 | 8.39 | 0 | 62 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1017.39 | +1.74% | 17.13% | 1.000 | 1830.08 | 961.55 | 55.84 | 9.82 | 15.82 | 2 | 309 | FALSE |
| 13 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1016.07 | +1.61% | 18.84% | 1.000 | 893.83 | 1016.07 | 0.00 | 8.05 | 11.53 | 0 | 0 | FALSE |
| 14 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1010.34 | +1.03% | 18.83% | 1.000 | 1205.61 | 1010.34 | 0.00 | 11.12 | 15.36 | 0 | 171 | FALSE |
| 15 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 997.19 | -0.28% | 1.54% | 1.000 | 313.74 | 997.19 | 0.00 | 3.23 | 4.23 | 0 | 152 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 983.81 | -1.62% | 19.44% | 1.000 | 727.55 | 983.81 | 0.00 | 19.96 | 14.74 | 0 | 206 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 953.08 | -4.69% | 25.34% | 1.000 | 1158.62 | 953.08 | 0.00 | 9.56 | 14.38 | 0 | 206 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 877.08 | -12.29% | 31.67% | 1.000 | 1110.43 | 877.08 | 0.00 | 8.53 | 11.65 | 0 | 216 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 848.52 | -15.15% | 26.06% | 1.000 | 1073.83 | 848.52 | 0.00 | 6.73 | 11.23 | 0 | 207 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 768.96 | -23.10% | 26.67% | 1.000 | 446.87 | 768.96 | 0.00 | 12.41 | 5.02 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 753.37 | -24.66% | 27.14% | 1.000 | 315.24 | 753.37 | 0.00 | 5.11 | 6.13 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 282 | `2026-12-19T14:06:55Z` | 370 | `45d8a1a2f67e98b80b4e47ea87d7d250cb5f66bde20cda01326a55d0af0675d3` | 0.48 / 2.149 | [980806](https://mempool.space/block/00000000000000000000c3304f1e8012554fad858613344db62b1fd7906386fd) | `00000000000000000000c3304f1e8012554fad858613344db62b1fd7906386fd` |
| 283 | `2026-12-19T15:07:11Z` | 371 | `0fae09d0ac84fdb1cd5a2b55b0499bb2455bd140b28ff0ddaa9f3514b86bfa92` | 1.479 / 2.149 | [980815](https://mempool.space/block/00000000000000000001ed486050ea892a5f2a48a851a8748f707fb586b27b31) | `00000000000000000001ed486050ea892a5f2a48a851a8748f707fb586b27b31` |
| 284 | `2026-12-19T16:06:51Z` | 372 | `c47300890e79dd8014d601a388a8912899cd171f43b8e2a7c6a5d46bd5af0f78` | 1.213 / 2.149 | [980817](https://mempool.space/block/00000000000000000001f7bd49694b00e080440b50e7da2c06a2535d8413a1f3) | `00000000000000000001f7bd49694b00e080440b50e7da2c06a2535d8413a1f3` |
| 285 | `2026-12-19T17:16:39Z` | 373 | `5c9706b30158260a5594a482f354512fbe093d45116c61819b992ec89d26ef07` | 0.429 / 2.149 | [980822](https://mempool.space/block/00000000000000000001c042bd833e830dd510a6bfa41491f526915c56e97f34) | `00000000000000000001c042bd833e830dd510a6bfa41491f526915c56e97f34` |
| 286 | `2026-12-19T18:07:13Z` | 374 | `650249938eaa1be0db95c603c8cfc895aea19b653b475a7c70dcd9dcdf121262` | 2.233 / 2.149 | [980827](https://mempool.space/block/000000000000000000017e37cd8060a62c0b555bb0b2e46c01b8f160ad05b0ff) | `000000000000000000017e37cd8060a62c0b555bb0b2e46c01b8f160ad05b0ff` |
| 287 | `2026-12-19T19:13:20Z` | 375 | `9e7709e4e343c5ad310177f1776591dc9a476ea826efce3f673689d95714609f` | 0.51 / 2.149 | [980835](https://mempool.space/block/00000000000000000000368cfd1d71fd4e1bc6ffecfda0c1807cdf3541223cd4) | `00000000000000000000368cfd1d71fd4e1bc6ffecfda0c1807cdf3541223cd4` |
| 288 | `2026-12-19T20:16:41Z` | 376 | `1ac6af2acdb5e9c7ef1e344cdfb99e3e180de9a780549785f79177dc9dde2636` | 2.545 / 2.149 | [980842](https://mempool.space/block/000000000000000000006baafb6b980d178412acad0089e3fdcb0668bbde6d63) | `000000000000000000006baafb6b980d178412acad0089e3fdcb0668bbde6d63` |
| 289 | `2026-12-19T21:07:17Z` | 377 | `2c659c609b34e38f2f3e47b395bc06d5c3947625e19d9e0dbba22999b5370aba` | 1.337 / 2.149 | [980846](https://mempool.space/block/000000000000000000011ae2eb70a60d1bd37afdd11f677f54bd8dc2513cc16d) | `000000000000000000011ae2eb70a60d1bd37afdd11f677f54bd8dc2513cc16d` |
| 290 | `2026-12-19T22:06:57Z` | 378 | `99ec48d979c900cdfd6f6ec101145c6045b13bc1eb86acc3fd06434b973ae9da` | 0.444 / 2.149 | [980852](https://mempool.space/block/000000000000000000018add03ab95a803d5ea5c2c252e0c5b5fd67b36ab80ff) | `000000000000000000018add03ab95a803d5ea5c2c252e0c5b5fd67b36ab80ff` |
| 291 | `2026-12-19T23:07:13Z` | 379 | `8a44e1ab006953315ef790f30e8b2fbed5a11e67abf16c517b0d9233b85fade5` | 1.074 / 2.149 | [980858](https://mempool.space/block/000000000000000000001b27521b7ef64207dc553bf547b15b40133b13e13164) | `000000000000000000001b27521b7ef64207dc553bf547b15b40133b13e13164` |
| 292 | `2026-12-20T00:09:46Z` | 380 | `d9386fb308eb232ebc7161f672718b281672f5ad1083b8cd7a10a834d98f1099` | 1.258 / 2.149 | [980863](https://mempool.space/block/0000000000000000000202e117929890e4e8046bc5455df50b0c7fb0d8bb8c9e) | `0000000000000000000202e117929890e4e8046bc5455df50b0c7fb0d8bb8c9e` |
| 293 | `2026-12-20T01:07:12Z` | 381 | `48db54b01e6555a5dfacf6c18c053e76bee470d562c28ac035ef44ab42886628` | 1.267 / 2.149 | [980863](https://mempool.space/block/0000000000000000000202e117929890e4e8046bc5455df50b0c7fb0d8bb8c9e) | `0000000000000000000202e117929890e4e8046bc5455df50b0c7fb0d8bb8c9e` |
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
| 306 | `2026-12-20T16:07:07Z` | 394 | `c8c002f8823ca23ca34fa0fad3c03f9b3b93fa9decd10479ab3813013fb01150` | 0.562 / 2.149 | pending | `stamped_to_ots_calendars_pending_block` |


