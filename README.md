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
| Seals & Decisions Anchored | `230` Merkle seals (`227` BTC-confirmed), `318` hourly decisions, `16` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=227`) | Merkle `c266955a8d1a5107302b6217f14558666f510f9da25cf5231fefbbe8de9c7c38` -> BTC Block [980530](https://mempool.space/block/00000000000000000000e52948d5c940c00d5e9e78e7466c45d94f5b79f27c77) (`00000000000000000000e52948d5c940c00d5e9e78e7466c45d94f5b79f27c77`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `318` (`2026-12-17T10:07:10+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1234.17 | +23.42% | 14.49% | 1.000 | 0.14 | 1234.17 | 0.00 | 6.83 | 21.78 | 0 | 277 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1226.71 | +22.67% | 13.77% | 1.000 | 660.89 | 1171.29 | 55.41 | 6.91 | 21.26 | 0 | 206 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1219.68 | +21.97% | 13.54% | 1.000 | 655.78 | 1164.69 | 54.99 | 12.82 | 20.12 | 0 | 165 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1130.53 | +13.05% | 13.17% | 0.348 | 726.36 | 1130.53 | 0.00 | 3.52 | 11.22 | 0 | 222 | FALSE |
| 5 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1120.91 | +12.09% | 13.96% | 0.420 | 1788.73 | 964.75 | 156.16 | 4.93 | 12.49 | 0 | 172 | FALSE |
| 6 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1112.05 | +11.21% | 14.20% | 0.383 | 1643.98 | 957.46 | 154.59 | 10.81 | 12.20 | 0 | 252 | FALSE |
| 7 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1110.80 | +11.08% | 11.41% | 0.544 | 1712.14 | 955.29 | 155.51 | 3.82 | 10.11 | 0 | 205 | FALSE |
| 8 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1108.30 | +10.83% | 7.45% | 1.000 | 13215.10 | 0.00 | 1108.30 | 7.55 | 10.49 | 0 | 0 | FALSE |
| 9 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1103.15 | +10.32% | 12.68% | 1.000 | 660.94 | 1047.74 | 55.41 | 3.10 | 18.45 | 0 | 272 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1025.29 | +2.53% | 19.17% | 1.000 | 437.06 | 1025.29 | 0.00 | 17.55 | 16.48 | 0 | 178 | FALSE |
| 11 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1024.78 | +2.48% | 17.13% | 1.000 | 660.92 | 969.36 | 55.41 | 9.22 | 15.84 | 2 | 291 | FALSE |
| 12 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1021.46 | +2.15% | 18.84% | 1.000 | 0.00 | 1021.46 | 0.00 | 7.64 | 11.66 | 0 | 0 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1014.92 | +1.49% | 18.83% | 1.000 | 439.64 | 1014.92 | 0.00 | 10.15 | 15.29 | 0 | 140 | FALSE |
| 14 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1002.47 | +0.25% | 11.98% | 1.000 | 3348.37 | 1002.47 | 0.00 | 23.82 | 7.58 | 0 | 38 | FALSE |
| 15 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 996.04 | -0.40% | 1.35% | 1.000 | 435.46 | 994.91 | 0.00 | 2.67 | 4.03 | 0 | 120 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 987.45 | -1.25% | 19.44% | 1.000 | 415.69 | 987.45 | 0.00 | 18.50 | 14.62 | 0 | 173 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 957.19 | -4.28% | 25.34% | 1.000 | 398.29 | 957.19 | 0.00 | 8.64 | 14.32 | 0 | 169 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 882.10 | -11.79% | 31.67% | 1.000 | 376.21 | 882.10 | 0.00 | 7.71 | 11.60 | 0 | 168 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 853.34 | -14.67% | 26.06% | 1.000 | 363.56 | 853.34 | 0.00 | 5.93 | 11.19 | 0 | 163 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 771.89 | -22.81% | 26.67% | 1.000 | 0.00 | 771.89 | 0.00 | 12.00 | 5.08 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 755.20 | -24.48% | 27.14% | 1.000 | 0.00 | 755.20 | 0.00 | 4.97 | 6.17 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 206 | `2026-12-16T11:07:07Z` | 295 | `1dd4e23d48a9daaace8199d32d081d9ca0fa45fc5401ef43f48ac3df36999505` | 0.915 / 1.033 | [980400](https://mempool.space/block/00000000000000000000056b08bdaaabebb6d6874256fdb227865b7d587fea60) | `00000000000000000000056b08bdaaabebb6d6874256fdb227865b7d587fea60` |
| 207 | `2026-12-16T12:06:52Z` | 296 | `fc0ae90eba872845f44f2624f6ac90e867d7eee61aaffe5caf3a4deb0dfdce6a` | 1.538 / 0.919 | [980407](https://mempool.space/block/00000000000000000000d6028f0d4d259ef78212415e797638bd40bfd81c1c29) | `00000000000000000000d6028f0d4d259ef78212415e797638bd40bfd81c1c29` |
| 208 | `2026-12-16T13:07:13Z` | 297 | `ab0a560a08c406a4c73348c33aa02e36005a3309f517082b0cdf7a7adeefe80c` | 1.292 / 0.093 | [980415](https://mempool.space/block/00000000000000000000ba1c55a97420954f8139d578f07d3d3f88d493bb60b2) | `00000000000000000000ba1c55a97420954f8139d578f07d3d3f88d493bb60b2` |
| 209 | `2026-12-16T14:06:56Z` | 298 | `b6a0e505a4a391b8dd6923f80ac7c424aee1a79d967e5452b166dc38e117471f` | 1.033 / 0.214 | [980420](https://mempool.space/block/000000000000000000014932999d1489b71d39ebd58e6824e49ac5709fa3c03e) | `000000000000000000014932999d1489b71d39ebd58e6824e49ac5709fa3c03e` |
| 210 | `2026-12-16T15:07:12Z` | 299 | `9456ddd137783e5fd569cf3c6b5780a48079bab1ec9b6a520f6df1fbebea16db` | 1.608 / 0.371 | [980433](https://mempool.space/block/000000000000000000013dbaa3efc95c55e00e85974eb87e35b541f4f169c80b) | `000000000000000000013dbaa3efc95c55e00e85974eb87e35b541f4f169c80b` |
| 211 | `2026-12-16T16:06:57Z` | 300 | `03a2d118ce4fd7955136a42d42e4bd41182a3f66c4d85b41a738c2c408d63851` | 1.722 / 0.215 | [980433](https://mempool.space/block/000000000000000000013dbaa3efc95c55e00e85974eb87e35b541f4f169c80b) | `000000000000000000013dbaa3efc95c55e00e85974eb87e35b541f4f169c80b` |
| 212 | `2026-12-16T17:07:14Z` | 301 | `aaa538dcfebe3c226a7822860672ec48931af719bc21ec9c84f9ec1470ad69ab` | 1.948 / 0.59 | [980441](https://mempool.space/block/000000000000000000017c35e5030fa7601f1ec29081b929a7f6fd4509ffb64d) | `000000000000000000017c35e5030fa7601f1ec29081b929a7f6fd4509ffb64d` |
| 213 | `2026-12-16T18:06:56Z` | 302 | `477ff634a614fc342e16671579d6198cb539e71c5d48f21912cd0027e411003b` | 1.692 / 0.234 | [980455](https://mempool.space/block/000000000000000000012ceb88b80f6547b182a3fe01fb2c693f50a6f8be960f) | `000000000000000000012ceb88b80f6547b182a3fe01fb2c693f50a6f8be960f` |
| 214 | `2026-12-16T19:07:20Z` | 303 | `683919311bf6a8168fd28a73df9ba88fc85109c1443caf354c17712969a8a6c2` | 2.52 / 0.322 | [980455](https://mempool.space/block/000000000000000000012ceb88b80f6547b182a3fe01fb2c693f50a6f8be960f) | `000000000000000000012ceb88b80f6547b182a3fe01fb2c693f50a6f8be960f` |
| 215 | `2026-12-16T20:07:11Z` | 304 | `b3c4801bc141581660a4349c54f63a53126afced93a059b960067db1bc1f3fb9` | 9.003 / 0.114 | [980455](https://mempool.space/block/000000000000000000012ceb88b80f6547b182a3fe01fb2c693f50a6f8be960f) | `000000000000000000012ceb88b80f6547b182a3fe01fb2c693f50a6f8be960f` |
| 216 | `2026-12-16T21:07:01Z` | 305 | `76591b3afe65dc84971904231fab9898039b2ee162c20cb530b6d51dcdb31b02` | 1.574 / 0.06 | [980459](https://mempool.space/block/00000000000000000000e8e50c2f92029f1e5a20b39694615707ce88e9ea442d) | `00000000000000000000e8e50c2f92029f1e5a20b39694615707ce88e9ea442d` |
| 217 | `2026-12-16T22:07:15Z` | 306 | `51a2b8b60077c14a52513112ea0661a42714001d61dadbb42571f5d4351017fc` | 3.365 / 0.123 | [980464](https://mempool.space/block/0000000000000000000011f45ed129c2543f8ae50fa8760edfe7db8bf65c59b4) | `0000000000000000000011f45ed129c2543f8ae50fa8760edfe7db8bf65c59b4` |
| 218 | `2026-12-16T23:07:02Z` | 307 | `96067a196f84f159a7eac7f0cc4bafedd7411fc9af903ebc4815ef2cf68ff9e3` | 0.588 / 0.054 | [980472](https://mempool.space/block/00000000000000000000d377a063c4d4dc5c25722c3bbed25d4bd9d891b0df0e) | `00000000000000000000d377a063c4d4dc5c25722c3bbed25d4bd9d891b0df0e` |
| 219 | `2026-12-17T00:09:00Z` | 308 | `fa8e16629c7673ed6f10b99b74defd0f7fe72c3f3b471e8b71afdf5078850e97` | 1.039 / 0.123 | [980484](https://mempool.space/block/00000000000000000001e6c0b46cf7145fd52d25a88ca01c73ab1822e142d0dc) | `00000000000000000001e6c0b46cf7145fd52d25a88ca01c73ab1822e142d0dc` |
| 220 | `2026-12-17T01:07:17Z` | 309 | `66a515b97dff06267bfa28702799af9d5405e2c59c5ff516b5da3d91c0b7d7e4` | 0.948 / 0.12 | [980503](https://mempool.space/block/000000000000000000012a2a6dd368b5fb58243cac2205eba609b4c9f069a2a0) | `000000000000000000012a2a6dd368b5fb58243cac2205eba609b4c9f069a2a0` |
| 221 | `2026-12-17T02:07:09Z` | 310 | `f0a2824a85c82946991cec944030cfe559ff61c230c8e27d62fe26f5972dba2f` | 1.699 / 0.702 | [980503](https://mempool.space/block/000000000000000000012a2a6dd368b5fb58243cac2205eba609b4c9f069a2a0) | `000000000000000000012a2a6dd368b5fb58243cac2205eba609b4c9f069a2a0` |
| 222 | `2026-12-17T03:07:07Z` | 311 | `2a3b3f10f67b874712c37af11ad361d8865e088d713fcdd59f975832cd5e205d` | 1.229 / 0.234 | [980508](https://mempool.space/block/000000000000000000011e7a197401f948740a0a7fd96d0b1a87a58a8dc10868) | `000000000000000000011e7a197401f948740a0a7fd96d0b1a87a58a8dc10868` |
| 223 | `2026-12-17T04:07:05Z` | 312 | `28be4f5bccfceb7acb6b76d6e06a35fe0b09bc74efbd7757f4c8f54b30d3264d` | 4.824 / 0.717 | [980515](https://mempool.space/block/00000000000000000001f8f96650e4a75c3bfd39e2a0d0866726467270f6c628) | `00000000000000000001f8f96650e4a75c3bfd39e2a0d0866726467270f6c628` |
| 224 | `2026-12-17T05:06:56Z` | 313 | `561fdf7d0f5f20e0e9fa92c79aec1da75ce48722dbbd1b4c9936c0ef558140a6` | 1.229 / 0.093 | [980521](https://mempool.space/block/000000000000000000010398f02d0bdedd744647c5ed02590ec650b1f06adf9b) | `000000000000000000010398f02d0bdedd744647c5ed02590ec650b1f06adf9b` |
| 225 | `2026-12-17T06:07:22Z` | 314 | `a6a76fc21ebd6364efd492f6ee2dea97837242fb37769114b24f5f6d18a8a77c` | 1.047 / 0.107 | [980523](https://mempool.space/block/00000000000000000001043c73ac5a46c0b1577eddce5ac3d1a3a8eae0592fda) | `00000000000000000001043c73ac5a46c0b1577eddce5ac3d1a3a8eae0592fda` |
| 226 | `2026-12-17T07:06:58Z` | 315 | `3ac65f3a898cf06698917fd26694f8d994cb45d8d478c506ea8352edc9796f3c` | 0.826 / 0.483 | [980530](https://mempool.space/block/00000000000000000000e52948d5c940c00d5e9e78e7466c45d94f5b79f27c77) | `00000000000000000000e52948d5c940c00d5e9e78e7466c45d94f5b79f27c77` |
| 227 | `2026-12-17T08:07:20Z` | 316 | `c266955a8d1a5107302b6217f14558666f510f9da25cf5231fefbbe8de9c7c38` | 1.727 / 0.458 | [980530](https://mempool.space/block/00000000000000000000e52948d5c940c00d5e9e78e7466c45d94f5b79f27c77) | `00000000000000000000e52948d5c940c00d5e9e78e7466c45d94f5b79f27c77` |
| 228 | `2026-12-17T09:07:13Z` | 317 | `3a37ceed61580bedd6d92f251eaf0dbf0d1e18675f142ede1cbd3560e837fd79` | 2.323 / 0.28 | pending | `stamped_to_ots_calendars_pending_block` |
| 229 | `2026-12-17T10:07:13Z` | 318 | `e88aa2a0ae0105d69fddeb62f8bd5a3be3d9c267195182b4371eca420ebcd172` | 0.684 / 0.358 | pending | `stamped_to_ots_calendars_pending_block` |
| 230 | `2026-12-17T10:32:32Z` | 318 | `20c6211f03c805e71b7b31c3283bf5d799b07627e23c8f82aaeb34fbff847670` | 67.437 / 4.159 | pending | `stamped_to_ots_calendars_pending_block` |


