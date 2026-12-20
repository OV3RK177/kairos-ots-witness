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
| Seals & Decisions Anchored | `296` Merkle seals (`295` BTC-confirmed), `384` hourly decisions, `16` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=295`) | Merkle `864aa3dc14f274947c7a8ed1f00e38ab60079cbc49e443827b6f1acb5c7255d7` -> BTC Block [980871](https://mempool.space/block/0000000000000000000043360986b7c340921748c430c8ee729ddfee4ace166c) (`0000000000000000000043360986b7c340921748c430c8ee729ddfee4ace166c`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `384` (`2026-12-20T04:07:06+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1231.66 | +23.17% | 14.49% | 1.000 | 238.01 | 1231.66 | 0.00 | 7.02 | 21.81 | 0 | 291 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1224.74 | +22.47% | 13.77% | 1.000 | 986.54 | 1168.91 | 55.84 | 7.13 | 21.36 | 0 | 223 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1217.41 | +21.74% | 13.54% | 1.000 | 979.65 | 1162.04 | 55.37 | 13.27 | 20.22 | 0 | 179 | FALSE |
| 4 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1116.75 | +11.67% | 7.45% | 1.000 | 15211.34 | 0.00 | 1116.75 | 8.41 | 11.81 | 0 | 0 | FALSE |
| 5 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1103.82 | +10.38% | 15.28% | 0.218 | 667.51 | 1103.82 | 0.00 | 3.93 | 11.55 | 0 | 258 | FALSE |
| 6 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1101.75 | +10.18% | 12.68% | 1.000 | 961.74 | 1045.92 | 55.84 | 3.30 | 18.54 | 0 | 288 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1084.13 | +8.41% | 15.89% | 0.247 | 1660.76 | 927.70 | 156.42 | 5.47 | 12.94 | 0 | 206 | FALSE |
| 8 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1077.80 | +7.78% | 16.30% | 0.222 | 1524.45 | 923.01 | 154.79 | 12.00 | 12.61 | 0 | 299 | FALSE |
| 9 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1075.82 | +7.58% | 13.13% | 0.293 | 1533.76 | 920.04 | 155.78 | 4.34 | 10.53 | 0 | 241 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1024.05 | +2.40% | 19.17% | 1.000 | 321.26 | 1024.05 | 0.00 | 18.66 | 16.65 | 0 | 211 | FALSE |
| 11 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1023.54 | +2.35% | 17.13% | 1.000 | 947.64 | 967.70 | 55.84 | 9.41 | 15.93 | 2 | 309 | FALSE |
| 12 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1021.46 | +2.15% | 18.84% | 1.000 | 0.00 | 1021.46 | 0.00 | 7.64 | 11.66 | 0 | 0 | FALSE |
| 13 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1019.60 | +1.96% | 12.47% | 1.000 | 2822.50 | 1019.60 | 0.00 | 29.34 | 8.28 | 0 | 62 | FALSE |
| 14 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1015.01 | +1.50% | 18.83% | 1.000 | 332.97 | 1015.01 | 0.00 | 10.71 | 15.46 | 0 | 171 | FALSE |
| 15 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 996.16 | -0.38% | 1.54% | 1.000 | 317.56 | 996.16 | 0.00 | 3.23 | 4.20 | 0 | 152 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 985.92 | -1.41% | 19.44% | 1.000 | 300.74 | 985.92 | 0.00 | 19.56 | 14.78 | 0 | 206 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 957.49 | -4.25% | 25.34% | 1.000 | 284.43 | 957.49 | 0.00 | 9.15 | 14.48 | 0 | 206 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 881.67 | -11.83% | 31.67% | 1.000 | 250.91 | 881.67 | 0.00 | 8.14 | 11.75 | 0 | 216 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 852.97 | -14.70% | 26.06% | 1.000 | 242.41 | 852.97 | 0.00 | 6.34 | 11.33 | 0 | 207 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 771.89 | -22.81% | 26.67% | 1.000 | 0.00 | 771.89 | 0.00 | 12.00 | 5.08 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 755.20 | -24.48% | 27.14% | 1.000 | 0.00 | 755.20 | 0.00 | 4.97 | 6.17 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 272 | `2026-12-19T04:07:24Z` | 360 | `3b854d9767f6b2c736c297ae822f86c3b70871c443d37c92d95438fe180718f5` | 6.518 / 2.149 | [980746](https://mempool.space/block/00000000000000000000f014795a6c4071921bad769ffa4eaa56667f6640743e) | `00000000000000000000f014795a6c4071921bad769ffa4eaa56667f6640743e` |
| 273 | `2026-12-19T05:07:12Z` | 361 | `ce897e02771cf9ad8f7fcdf61ad7df0cc242bd0e91360c8274987512446c8b69` | 2.858 / 2.149 | [980754](https://mempool.space/block/000000000000000000019fd3265ae3643f0db55c4f65a5acb57d09296b59aa22) | `000000000000000000019fd3265ae3643f0db55c4f65a5acb57d09296b59aa22` |
| 274 | `2026-12-19T06:06:59Z` | 362 | `cb791d3bab00bd700a36d8146d838128495528d3353f04c479899a570d529a43` | 0.886 / 2.149 | [980757](https://mempool.space/block/00000000000000000001322e47a1f7110b59e193470f71d96bee1cb8364ca528) | `00000000000000000001322e47a1f7110b59e193470f71d96bee1cb8364ca528` |
| 275 | `2026-12-19T07:06:51Z` | 363 | `ccfaeb8f4a73e2819f42729afc39a8f9842e08ab766bcefc25471f5343f5b03b` | 0.265 / 2.149 | [980767](https://mempool.space/block/000000000000000000010b37e107cf5f449aef000fcb7b506c8cfad52290dcb2) | `000000000000000000010b37e107cf5f449aef000fcb7b506c8cfad52290dcb2` |
| 276 | `2026-12-19T08:07:09Z` | 364 | `eab1ee8d0b59b011171c07e92a36c941131c6d4fbf30246cf871d9952f66b323` | 2.494 / 2.149 | [980775](https://mempool.space/block/00000000000000000001666c4ee0e801005fc92a8cf60052b5edd681322bacb7) | `00000000000000000001666c4ee0e801005fc92a8cf60052b5edd681322bacb7` |
| 277 | `2026-12-19T09:06:52Z` | 365 | `77784d3922b4d0cf46dd52011643af73a69efeaa7c87ed22ed750e3797bb8b79` | 0.763 / 2.149 | [980775](https://mempool.space/block/00000000000000000001666c4ee0e801005fc92a8cf60052b5edd681322bacb7) | `00000000000000000001666c4ee0e801005fc92a8cf60052b5edd681322bacb7` |
| 278 | `2026-12-19T10:06:56Z` | 366 | `cbc202afdbf5d2dd584b7e4b5cf4d2dd36dbe7cd6d10f037e61981ed1948ca8f` | 1.001 / 2.149 | [980783](https://mempool.space/block/000000000000000000001b9afffb0a4d4c848f0b30da98da16d70ed6f0f87879) | `000000000000000000001b9afffb0a4d4c848f0b30da98da16d70ed6f0f87879` |
| 279 | `2026-12-19T11:07:07Z` | 367 | `15ceef9193e138b9a7cb9b37eba3f1e3fbf996aae4d747e07b4c144212b6c301` | 0.195 / 2.149 | [980790](https://mempool.space/block/000000000000000000020507fd14f0d397c01057dbc5322cb29ec48643602869) | `000000000000000000020507fd14f0d397c01057dbc5322cb29ec48643602869` |
| 280 | `2026-12-19T12:06:47Z` | 368 | `4010fbaabbc5b4f760665d5f78c08e280f503cd5590912c153c377cd33bd2108` | 0.505 / 2.149 | [980796](https://mempool.space/block/00000000000000000001be65a2889a576052aa36e3363853f16d79727c9f34c2) | `00000000000000000001be65a2889a576052aa36e3363853f16d79727c9f34c2` |
| 281 | `2026-12-19T13:23:13Z` | 369 | `08a918571359cee966f9dc8a557f395b5b07a8a15525051fe8fecd824fb2f503` | 1.686 / 2.149 | [980806](https://mempool.space/block/00000000000000000000c3304f1e8012554fad858613344db62b1fd7906386fd) | `00000000000000000000c3304f1e8012554fad858613344db62b1fd7906386fd` |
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
| 296 | `2026-12-20T04:07:12Z` | 384 | `c3084729f0433e4703e1b87cf640989b0250dbbff166c45589d8aa34cff63140` | 4.902 / 2.149 | pending | `stamped_to_ots_calendars_pending_block` |


