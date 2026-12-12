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
| Seals & Decisions Anchored | `114` Merkle seals (`114` BTC-confirmed), `204` hourly decisions, `14` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=114`) | Merkle `78802dd7ad1d5699fe626e69867eb00174dd4666daa6828e195f5781b4812047` -> BTC Block [979840](https://mempool.space/block/000000000000000000010f71c22dce71e0854bff689cf2cb2add7e58f0924720) (`000000000000000000010f71c22dce71e0854bff689cf2cb2add7e58f0924720`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `204` (`2026-12-12T16:07:02+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1199.21 | +19.92% | 14.49% | 1.000 | 0.14 | 1199.21 | 0.00 | 5.18 | 21.76 | 0 | 127 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1191.15 | +19.12% | 13.77% | 1.000 | 629.00 | 1138.05 | 53.10 | 5.21 | 21.01 | 0 | 92 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1186.36 | +18.64% | 13.54% | 1.000 | 625.70 | 1133.53 | 52.83 | 9.45 | 19.87 | 0 | 104 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1156.65 | +15.66% | 13.17% | 0.516 | 901.00 | 1156.65 | 0.00 | 2.26 | 10.40 | 0 | 125 | FALSE |
| 5 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1138.28 | +13.83% | 13.96% | 0.542 | 1835.48 | 985.31 | 152.97 | 3.37 | 11.25 | 0 | 110 | FALSE |
| 6 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1130.72 | +13.07% | 14.20% | 0.510 | 1729.15 | 978.92 | 151.79 | 7.33 | 11.05 | 0 | 139 | FALSE |
| 7 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1124.22 | +12.42% | 11.41% | 0.596 | 1599.01 | 971.45 | 152.77 | 2.57 | 9.05 | 0 | 139 | FALSE |
| 8 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1102.65 | +10.26% | 12.68% | 1.000 | 629.05 | 1049.54 | 53.10 | 2.83 | 18.18 | 0 | 110 | FALSE |
| 9 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1062.08 | +6.21% | 7.45% | 1.000 | 12577.05 | 0.00 | 1062.08 | 4.97 | 5.54 | 0 | 0 | FALSE |
| 10 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1054.51 | +5.45% | 9.52% | 1.000 | 2422.50 | 1054.51 | 0.00 | 15.42 | 7.31 | 0 | 12 | FALSE |
| 11 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1003.47 | +0.35% | 1.19% | 1.000 | 403.35 | 1003.47 | 0.00 | 1.69 | 3.64 | 0 | 64 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 994.85 | -0.52% | 17.13% | 1.000 | 629.08 | 941.74 | 53.10 | 7.81 | 15.58 | 2 | 119 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 981.31 | -1.87% | 18.83% | 1.000 | 384.15 | 981.31 | 0.00 | 8.05 | 14.97 | 0 | 86 | FALSE |
| 14 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 980.34 | -1.97% | 18.84% | 1.000 | 0.00 | 980.34 | 0.00 | 6.52 | 11.73 | 0 | 0 | FALSE |
| 15 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 963.29 | -3.67% | 19.17% | 1.000 | 353.64 | 963.29 | 0.00 | 11.84 | 16.14 | 0 | 109 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 956.06 | -4.39% | 19.44% | 1.000 | 360.85 | 956.06 | 0.00 | 14.64 | 14.24 | 0 | 103 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 907.48 | -9.25% | 25.34% | 1.000 | 355.29 | 907.48 | 0.00 | 6.28 | 14.06 | 0 | 92 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 858.70 | -14.13% | 31.67% | 1.000 | 336.87 | 858.70 | 0.00 | 6.14 | 11.31 | 0 | 91 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 830.77 | -16.92% | 26.06% | 1.000 | 324.69 | 830.77 | 0.00 | 4.41 | 10.90 | 0 | 91 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 760.17 | -23.98% | 26.67% | 1.000 | 0.00 | 760.17 | 0.00 | 11.34 | 5.10 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 747.02 | -25.30% | 27.14% | 1.000 | 0.00 | 747.02 | 0.00 | 4.75 | 6.18 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 90 | `2026-12-11T16:07:15Z` | 180 | `5fce3ffb52748bbc0556e29a7ec051fc480e16a592b0fefef05562751b388725` | 9.262 / 0.417 | [979697](https://mempool.space/block/00000000000000000001b5ff23a070f8af5e167bb90898a0c8a3c93fb3e81b4f) | `00000000000000000001b5ff23a070f8af5e167bb90898a0c8a3c93fb3e81b4f` |
| 91 | `2026-12-11T17:06:50Z` | 181 | `f697559530af0796c7ae537494ac545acf4246d2b4e6623b2bf67ee36af259e7` | 2.483 / 0.12 | [979708](https://mempool.space/block/0000000000000000000032473eae326fd38849e0c286a90cc7d0ce158aeb2792) | `0000000000000000000032473eae326fd38849e0c286a90cc7d0ce158aeb2792` |
| 92 | `2026-12-11T18:06:59Z` | 182 | `58723053c5954a872af36b1d875e2d6ed37157d0516662565a5bd9145983dead` | 5.292 / 0.186 | [979718](https://mempool.space/block/00000000000000000000e7c1d4a9f327cd2df7d4546c042ef8770bf15c8086ea) | `00000000000000000000e7c1d4a9f327cd2df7d4546c042ef8770bf15c8086ea` |
| 93 | `2026-12-11T19:07:21Z` | 183 | `394671f349b4a0a3cd24d536f710fb3f96e7a0b30c0c8a0d2d38dbf29c5a8df8` | 5.027 / 0.06 | [979718](https://mempool.space/block/00000000000000000000e7c1d4a9f327cd2df7d4546c042ef8770bf15c8086ea) | `00000000000000000000e7c1d4a9f327cd2df7d4546c042ef8770bf15c8086ea` |
| 94 | `2026-12-11T20:06:59Z` | 184 | `7890fb6614b94ee7242e9965556dd60b689929ed2018587234ddafbfb09d5991` | 1.485 / 0.24 | [979731](https://mempool.space/block/000000000000000000016369adcafa064c0dc61f234896d5f0c4edf88a3f17f7) | `000000000000000000016369adcafa064c0dc61f234896d5f0c4edf88a3f17f7` |
| 95 | `2026-12-11T21:07:14Z` | 185 | `168c098f309ae122ce8db290d45df0a9a492f24b7299f7426ffd585e2eac992c` | 5.342 / 0.185 | [979731](https://mempool.space/block/000000000000000000016369adcafa064c0dc61f234896d5f0c4edf88a3f17f7) | `000000000000000000016369adcafa064c0dc61f234896d5f0c4edf88a3f17f7` |
| 96 | `2026-12-11T22:07:23Z` | 186 | `3c2397edaaf2e840771e5193b7bacd493da742d33c00c0709918b22037293d0d` | 8.176 / 4.352 | [979731](https://mempool.space/block/000000000000000000016369adcafa064c0dc61f234896d5f0c4edf88a3f17f7) | `000000000000000000016369adcafa064c0dc61f234896d5f0c4edf88a3f17f7` |
| 97 | `2026-12-11T23:07:25Z` | 187 | `d7f50cd8f284fcfe4bfab04931d4e8a9df2a42d7606bde60494fc62b9e272263` | 0.578 / 4.352 | [979741](https://mempool.space/block/0000000000000000000181ab326605069ae2b383d8ba14e5c58df92522c435de) | `0000000000000000000181ab326605069ae2b383d8ba14e5c58df92522c435de` |
| 98 | `2026-12-12T00:09:42Z` | 188 | `e6de20f6b64d760009d34ea0ddb71026ffca6245a53574b56b28f3f771e6af5f` | 1.244 / 4.352 | [979741](https://mempool.space/block/0000000000000000000181ab326605069ae2b383d8ba14e5c58df92522c435de) | `0000000000000000000181ab326605069ae2b383d8ba14e5c58df92522c435de` |
| 99 | `2026-12-12T01:07:00Z` | 189 | `15d70dcd47066a5fd49f226755625e62005045b64cc73bdd0b7730baf740127b` | 4.071 / 4.352 | [979741](https://mempool.space/block/0000000000000000000181ab326605069ae2b383d8ba14e5c58df92522c435de) | `0000000000000000000181ab326605069ae2b383d8ba14e5c58df92522c435de` |
| 100 | `2026-12-12T02:07:25Z` | 190 | `383a385872db50ee9e472f2a6d4130358c3afc65e45f8171fd38864358677bd1` | 0.933 / 4.352 | [979748](https://mempool.space/block/000000000000000000002f4d845186e6bf1b122b40e4510e173fca014d873dbd) | `000000000000000000002f4d845186e6bf1b122b40e4510e173fca014d873dbd` |
| 101 | `2026-12-12T03:07:25Z` | 191 | `4c38215d8307fb21e15d90d86a193faa8b724665407585610482f01ced905e0e` | 2.749 / 4.352 | [979748](https://mempool.space/block/000000000000000000002f4d845186e6bf1b122b40e4510e173fca014d873dbd) | `000000000000000000002f4d845186e6bf1b122b40e4510e173fca014d873dbd` |
| 102 | `2026-12-12T04:07:15Z` | 192 | `5af789e76310d56f11dc42fd51168aeb5b781992ca51df9a55107469099d5a13` | 3.77 / 4.352 | [979752](https://mempool.space/block/00000000000000000000fd4fb5b6755075077470dec79615cb3d37b569dd376b) | `00000000000000000000fd4fb5b6755075077470dec79615cb3d37b569dd376b` |
| 103 | `2026-12-12T05:07:33Z` | 193 | `8ac3918fa27e7620e76726a12a6cc6684b7c018c6414a5fece8a29fe2044372c` | 2.453 / 4.352 | [979757](https://mempool.space/block/0000000000000000000047502c71a80b6caf08129be99e4f375b2c61c7264335) | `0000000000000000000047502c71a80b6caf08129be99e4f375b2c61c7264335` |
| 104 | `2026-12-12T06:07:39Z` | 194 | `5890a6b3ac7c8dd9d99f2a67c3a04c103590f6b195c5d87e5350a73c4e2878dd` | 1.053 / 4.352 | [979768](https://mempool.space/block/00000000000000000000c694efb232ee8ec3dc11889954aee7f531dc77567b41) | `00000000000000000000c694efb232ee8ec3dc11889954aee7f531dc77567b41` |
| 105 | `2026-12-12T07:06:57Z` | 195 | `0f77dbc65d06616d1f29a631de04c882d3123896b7547add05144462c1fd50ce` | 0.533 / 4.352 | [979774](https://mempool.space/block/00000000000000000000faf8c2ca147ded35ab7e693d812a6110e11c51fdda78) | `00000000000000000000faf8c2ca147ded35ab7e693d812a6110e11c51fdda78` |
| 106 | `2026-12-12T08:19:16Z` | 196 | `93fe8954330486110c5fec6b91827c9b7cc906766b630d56cde9c33507038bbd` | 1.502 / 4.352 | [979792](https://mempool.space/block/00000000000000000001236021d98f37c050da3ca87743ff8e3a389a81b4fdcb) | `00000000000000000001236021d98f37c050da3ca87743ff8e3a389a81b4fdcb` |
| 107 | `2026-12-12T09:07:32Z` | 197 | `a449cdbb0eb278fd9f93b3005324b63fda43a44afcf06333f3d0e6a31513ed8f` | 0.934 / 4.352 | [979792](https://mempool.space/block/00000000000000000001236021d98f37c050da3ca87743ff8e3a389a81b4fdcb) | `00000000000000000001236021d98f37c050da3ca87743ff8e3a389a81b4fdcb` |
| 108 | `2026-12-12T10:07:15Z` | 198 | `5f3287d37d7a23e10d4d40ed5b24d285fd3acc47d1e4d5f8b2b11f2a83e54152` | 2.319 / 4.352 | [979800](https://mempool.space/block/000000000000000000008132d1072da178eb58b2dcb9adf9da1c60ce4734abc3) | `000000000000000000008132d1072da178eb58b2dcb9adf9da1c60ce4734abc3` |
| 109 | `2026-12-12T11:07:15Z` | 199 | `f4ef2b0e1ddd6097fc1c38fae17a6580eaeeb0960ddc5d78589961fa47abda50` | 3.289 / 4.352 | [979809](https://mempool.space/block/0000000000000000000176f0778fa9cb360cc306420dffaba12519e0aec8aa0e) | `0000000000000000000176f0778fa9cb360cc306420dffaba12519e0aec8aa0e` |
| 110 | `2026-12-12T12:07:47Z` | 200 | `dbc7da49c961f6570977cc1ec7f3d0521e669ec5c52a16a7d8d15039795e20a9` | 1.598 / 4.352 | [979812](https://mempool.space/block/000000000000000000005e82a5226313be8b699c93b83e2a4903541078a7bcd5) | `000000000000000000005e82a5226313be8b699c93b83e2a4903541078a7bcd5` |
| 111 | `2026-12-12T13:07:27Z` | 201 | `439f3a06c715accc5652df73b6f5eda4e9b8074d0cf38c1606e5a7b952cb5562` | 0.51 / 4.352 | [979818](https://mempool.space/block/00000000000000000001b7f5c648f57a167b7ccba10da351420674ad37ceab10) | `00000000000000000001b7f5c648f57a167b7ccba10da351420674ad37ceab10` |
| 112 | `2026-12-12T14:07:07Z` | 202 | `d8bb768176691a093d379aa33cda39b688148082aab8ff5122ba197b8cff1e4b` | 1.81 / 4.352 | [979831](https://mempool.space/block/0000000000000000000035f8c2b12f4b4b2000d824c61da276d0de6647cf03d1) | `0000000000000000000035f8c2b12f4b4b2000d824c61da276d0de6647cf03d1` |
| 113 | `2026-12-12T15:07:20Z` | 203 | `eb751c78afe742361e1c4348967ff9ce77590175856a9b2e3aca56e35db61de5` | 1.494 / 4.352 | [979836](https://mempool.space/block/000000000000000000015fb7d944c2b0d2422aac6509f528b86f1697faa81f97) | `000000000000000000015fb7d944c2b0d2422aac6509f528b86f1697faa81f97` |
| 114 | `2026-12-12T16:07:05Z` | 204 | `78802dd7ad1d5699fe626e69867eb00174dd4666daa6828e195f5781b4812047` | 3.177 / 4.352 | [979840](https://mempool.space/block/000000000000000000010f71c22dce71e0854bff689cf2cb2add7e58f0924720) | `000000000000000000010f71c22dce71e0854bff689cf2cb2add7e58f0924720` |


