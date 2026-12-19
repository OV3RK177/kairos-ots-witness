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
| Seals & Decisions Anchored | `286` Merkle seals (`285` BTC-confirmed), `374` hourly decisions, `16` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=285`) | Merkle `5c9706b30158260a5594a482f354512fbe093d45116c61819b992ec89d26ef07` -> BTC Block [980822](https://mempool.space/block/00000000000000000001c042bd833e830dd510a6bfa41491f526915c56e97f34) (`00000000000000000001c042bd833e830dd510a6bfa41491f526915c56e97f34`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `374` (`2026-12-19T18:07:10+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1232.82 | +23.28% | 14.49% | 1.000 | 325.33 | 1232.82 | 0.00 | 6.96 | 21.78 | 0 | 285 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1225.83 | +22.58% | 13.77% | 1.000 | 1069.34 | 1170.00 | 55.84 | 7.07 | 21.33 | 0 | 216 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1218.58 | +21.86% | 13.54% | 1.000 | 1061.50 | 1163.21 | 55.37 | 13.15 | 20.19 | 0 | 173 | FALSE |
| 4 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1116.75 | +11.67% | 7.45% | 1.000 | 15211.34 | 0.00 | 1116.75 | 8.41 | 11.81 | 0 | 0 | FALSE |
| 5 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1108.41 | +10.84% | 15.28% | 0.217 | 410.14 | 1108.41 | 0.00 | 3.79 | 11.47 | 0 | 248 | FALSE |
| 6 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1102.74 | +10.27% | 12.68% | 1.000 | 1036.86 | 1046.90 | 55.84 | 3.25 | 18.52 | 0 | 282 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1089.39 | +8.94% | 15.89% | 0.246 | 1368.33 | 932.97 | 156.42 | 5.31 | 12.86 | 0 | 195 | FALSE |
| 8 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1082.85 | +8.28% | 16.24% | 0.222 | 1261.83 | 928.06 | 154.79 | 11.64 | 12.54 | 0 | 287 | FALSE |
| 9 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1080.83 | +8.08% | 13.13% | 0.292 | 1255.54 | 925.05 | 155.78 | 4.19 | 10.45 | 0 | 231 | FALSE |
| 10 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1030.76 | +3.08% | 12.47% | 1.000 | 2666.23 | 1030.76 | 0.00 | 27.71 | 8.17 | 0 | 51 | FALSE |
| 11 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1024.44 | +2.44% | 17.13% | 1.000 | 1016.95 | 968.60 | 55.84 | 9.37 | 15.91 | 2 | 302 | FALSE |
| 12 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1024.40 | +2.44% | 19.17% | 1.000 | 359.97 | 1024.40 | 0.00 | 18.34 | 16.61 | 0 | 202 | FALSE |
| 13 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1021.46 | +2.15% | 18.84% | 1.000 | 0.00 | 1021.46 | 0.00 | 7.64 | 11.66 | 0 | 0 | FALSE |
| 14 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1015.02 | +1.50% | 18.83% | 1.000 | 357.75 | 1015.02 | 0.00 | 10.55 | 15.42 | 0 | 161 | FALSE |
| 15 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 996.11 | -0.39% | 1.54% | 1.000 | 351.94 | 996.11 | 0.00 | 3.07 | 4.16 | 0 | 141 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 986.22 | -1.38% | 19.44% | 1.000 | 347.17 | 986.22 | 0.00 | 19.26 | 14.74 | 0 | 196 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 957.21 | -4.28% | 25.34% | 1.000 | 339.23 | 957.21 | 0.00 | 9.01 | 14.44 | 0 | 192 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 881.95 | -11.81% | 31.67% | 1.000 | 294.09 | 881.95 | 0.00 | 8.02 | 11.71 | 0 | 200 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 853.23 | -14.68% | 26.06% | 1.000 | 284.41 | 853.23 | 0.00 | 6.23 | 11.30 | 0 | 192 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 771.89 | -22.81% | 26.67% | 1.000 | 0.00 | 771.89 | 0.00 | 12.00 | 5.08 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 755.20 | -24.48% | 27.14% | 1.000 | 0.00 | 755.20 | 0.00 | 4.97 | 6.17 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 262 | `2026-12-18T18:30:52Z` | 350 | `3e26361899fbce26f28ef50969682b8520fc299d541591c2e9a16d34db298d58` | 0.427 / 0.288 | [980710](https://mempool.space/block/00000000000000000000076d7e8bf117fb6da45aeca1426fdf07f531080b2029) | `00000000000000000000076d7e8bf117fb6da45aeca1426fdf07f531080b2029` |
| 263 | `2026-12-18T19:07:07Z` | 351 | `b0bcfa96522be3f68b209bd58821fd3e6f5157c913428386f4667fac6ff20ae0` | 0.664 / 0.094 | [980705](https://mempool.space/block/00000000000000000000a59f8ba0c6c976eba95adc32685782847b91ba614337) | `00000000000000000000a59f8ba0c6c976eba95adc32685782847b91ba614337` |
| 264 | `2026-12-18T20:06:51Z` | 352 | `f2ea262bae6196da53270cf0bac45aefe6ac517574f82e58ae41945e66422c44` | 1.437 / 0.069 | [980711](https://mempool.space/block/0000000000000000000151bc5eaed8a37e87606c90ecbc88d46d35ca6a16b42f) | `0000000000000000000151bc5eaed8a37e87606c90ecbc88d46d35ca6a16b42f` |
| 265 | `2026-12-18T21:07:12Z` | 353 | `f2a9f7576be463dcc2a4694d2921aa3340f3b995cfb8e29f2ed3ed0abecb05f2` | 1.454 / 0.255 | [980715](https://mempool.space/block/000000000000000000019e2e8baf6b5d170ed3d146c1b0b163f8595f3716a19b) | `000000000000000000019e2e8baf6b5d170ed3d146c1b0b163f8595f3716a19b` |
| 266 | `2026-12-18T22:06:50Z` | 354 | `01f4bf33a19f19c84cfb4bea17991f3af36e61da27d24aa5aa79a356e8f1e733` | 1.944 / 2.149 | [980717](https://mempool.space/block/000000000000000000002ba28ea0835bfc9989710f96bb93943f401f89e74ff7) | `000000000000000000002ba28ea0835bfc9989710f96bb93943f401f89e74ff7` |
| 267 | `2026-12-18T23:07:03Z` | 355 | `3c2744ed7036779b45cfe2944b29ead40068c77ae5eb4d98cb63e689e47342bf` | 0.8 / 2.149 | [980726](https://mempool.space/block/00000000000000000000c8271b17a9e179df75ae90a816718c60ed3f52e0beab) | `00000000000000000000c8271b17a9e179df75ae90a816718c60ed3f52e0beab` |
| 268 | `2026-12-19T00:09:25Z` | 356 | `c30307524be6758a4267a769adbce9a1e0f948791297d86c5cd5a2ecc28fa429` | 2.651 / 2.149 | [980731](https://mempool.space/block/00000000000000000001319f1e0b3739be81d2de3e8e3561493caf11a3c05265) | `00000000000000000001319f1e0b3739be81d2de3e8e3561493caf11a3c05265` |
| 269 | `2026-12-19T01:07:18Z` | 357 | `1c48b7b78b2eeba41636db9a4fae52ebe2a8ff5b7f8375861316d57bf8d1e43c` | 6.904 / 2.149 | [980731](https://mempool.space/block/00000000000000000001319f1e0b3739be81d2de3e8e3561493caf11a3c05265) | `00000000000000000001319f1e0b3739be81d2de3e8e3561493caf11a3c05265` |
| 270 | `2026-12-19T02:07:02Z` | 358 | `60dd16ea41736d236cba5195bfa77275af7ea0e9cc70113a70ee69e985ebfc55` | 13.915 / 2.149 | [980735](https://mempool.space/block/00000000000000000001d2a9356e968a0d6a0eed42c9decc7104208d739070a3) | `00000000000000000001d2a9356e968a0d6a0eed42c9decc7104208d739070a3` |
| 271 | `2026-12-19T03:06:51Z` | 359 | `a43942a97510d548c18bab6fd4d084f37015ee78cf5b75d9aa3fd3b430ba6670` | 1.879 / 2.149 | [980740](https://mempool.space/block/00000000000000000000219c79638c347c4e2150d84128abc6fb08f27772c9d1) | `00000000000000000000219c79638c347c4e2150d84128abc6fb08f27772c9d1` |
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
| 286 | `2026-12-19T18:07:13Z` | 374 | `650249938eaa1be0db95c603c8cfc895aea19b653b475a7c70dcd9dcdf121262` | 2.233 / 2.149 | pending | `stamped_to_ots_calendars_pending_block` |


