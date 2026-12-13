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
| Seals & Decisions Anchored | `130` Merkle seals (`129` BTC-confirmed), `220` hourly decisions, `14` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=129`) | Merkle `378224b46b5a2f09421850319cdd87c00cbdac3cbba30326b6598b692331a738` -> BTC Block [979942](https://mempool.space/block/000000000000000000015304a11e150706f32b6f390b3d80be7e5149ecb335b6) (`000000000000000000015304a11e150706f32b6f390b3d80be7e5149ecb335b6`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `220` (`2026-12-13T08:06:55+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1199.21 | +19.92% | 14.49% | 1.000 | 0.14 | 1199.21 | 0.00 | 5.18 | 21.76 | 0 | 139 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1191.15 | +19.12% | 13.77% | 1.000 | 629.00 | 1138.05 | 53.10 | 5.21 | 21.01 | 0 | 100 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1186.36 | +18.64% | 13.54% | 1.000 | 625.70 | 1133.53 | 52.83 | 9.45 | 19.87 | 0 | 108 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1140.18 | +14.02% | 13.17% | 0.433 | 761.71 | 1140.18 | 0.00 | 2.43 | 10.47 | 0 | 137 | FALSE |
| 5 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1120.71 | +12.07% | 13.96% | 0.457 | 1681.96 | 967.74 | 152.97 | 3.56 | 11.31 | 0 | 116 | FALSE |
| 6 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1114.10 | +11.41% | 14.20% | 0.428 | 1588.50 | 962.31 | 151.79 | 7.77 | 11.11 | 0 | 154 | FALSE |
| 7 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1108.87 | +10.89% | 11.41% | 0.507 | 1478.90 | 956.10 | 152.77 | 2.73 | 9.10 | 0 | 150 | FALSE |
| 8 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1102.65 | +10.26% | 12.68% | 1.000 | 629.05 | 1049.55 | 53.10 | 2.83 | 18.18 | 0 | 122 | FALSE |
| 9 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1062.08 | +6.21% | 7.45% | 1.000 | 12577.05 | 0.00 | 1062.08 | 4.97 | 5.54 | 0 | 0 | FALSE |
| 10 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1044.60 | +4.46% | 9.52% | 1.000 | 3536.95 | 1044.60 | 0.00 | 17.10 | 7.19 | 0 | 18 | FALSE |
| 11 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1000.49 | +0.05% | 1.19% | 1.000 | 440.59 | 1000.49 | 0.00 | 1.84 | 3.66 | 0 | 74 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 994.85 | -0.52% | 17.13% | 1.000 | 629.09 | 941.74 | 53.10 | 7.81 | 15.58 | 2 | 135 | FALSE |
| 13 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 980.34 | -1.97% | 18.84% | 1.000 | 0.00 | 980.34 | 0.00 | 6.52 | 11.73 | 0 | 0 | FALSE |
| 14 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 978.38 | -2.16% | 18.83% | 1.000 | 430.98 | 978.38 | 0.00 | 8.20 | 14.99 | 0 | 97 | FALSE |
| 15 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 961.05 | -3.90% | 19.17% | 1.000 | 392.65 | 961.05 | 0.00 | 12.11 | 16.15 | 0 | 124 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 953.21 | -4.68% | 19.44% | 1.000 | 369.75 | 953.21 | 0.00 | 14.90 | 14.25 | 0 | 117 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 904.07 | -9.59% | 25.34% | 1.000 | 360.66 | 904.07 | 0.00 | 6.40 | 14.08 | 0 | 106 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 855.47 | -14.45% | 31.67% | 1.000 | 341.60 | 855.47 | 0.00 | 6.26 | 11.33 | 0 | 105 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 827.64 | -17.24% | 26.06% | 1.000 | 329.64 | 827.64 | 0.00 | 4.52 | 10.92 | 0 | 104 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 760.17 | -23.98% | 26.67% | 1.000 | 0.00 | 760.17 | 0.00 | 11.34 | 5.10 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 747.02 | -25.30% | 27.14% | 1.000 | 0.00 | 747.02 | 0.00 | 4.75 | 6.18 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 106 | `2026-12-12T08:19:16Z` | 196 | `93fe8954330486110c5fec6b91827c9b7cc906766b630d56cde9c33507038bbd` | 1.502 / 4.352 | [979792](https://mempool.space/block/00000000000000000001236021d98f37c050da3ca87743ff8e3a389a81b4fdcb) | `00000000000000000001236021d98f37c050da3ca87743ff8e3a389a81b4fdcb` |
| 107 | `2026-12-12T09:07:32Z` | 197 | `a449cdbb0eb278fd9f93b3005324b63fda43a44afcf06333f3d0e6a31513ed8f` | 0.934 / 4.352 | [979792](https://mempool.space/block/00000000000000000001236021d98f37c050da3ca87743ff8e3a389a81b4fdcb) | `00000000000000000001236021d98f37c050da3ca87743ff8e3a389a81b4fdcb` |
| 108 | `2026-12-12T10:07:15Z` | 198 | `5f3287d37d7a23e10d4d40ed5b24d285fd3acc47d1e4d5f8b2b11f2a83e54152` | 2.319 / 4.352 | [979800](https://mempool.space/block/000000000000000000008132d1072da178eb58b2dcb9adf9da1c60ce4734abc3) | `000000000000000000008132d1072da178eb58b2dcb9adf9da1c60ce4734abc3` |
| 109 | `2026-12-12T11:07:15Z` | 199 | `f4ef2b0e1ddd6097fc1c38fae17a6580eaeeb0960ddc5d78589961fa47abda50` | 3.289 / 4.352 | [979809](https://mempool.space/block/0000000000000000000176f0778fa9cb360cc306420dffaba12519e0aec8aa0e) | `0000000000000000000176f0778fa9cb360cc306420dffaba12519e0aec8aa0e` |
| 110 | `2026-12-12T12:07:47Z` | 200 | `dbc7da49c961f6570977cc1ec7f3d0521e669ec5c52a16a7d8d15039795e20a9` | 1.598 / 4.352 | [979812](https://mempool.space/block/000000000000000000005e82a5226313be8b699c93b83e2a4903541078a7bcd5) | `000000000000000000005e82a5226313be8b699c93b83e2a4903541078a7bcd5` |
| 111 | `2026-12-12T13:07:27Z` | 201 | `439f3a06c715accc5652df73b6f5eda4e9b8074d0cf38c1606e5a7b952cb5562` | 0.51 / 4.352 | [979818](https://mempool.space/block/00000000000000000001b7f5c648f57a167b7ccba10da351420674ad37ceab10) | `00000000000000000001b7f5c648f57a167b7ccba10da351420674ad37ceab10` |
| 112 | `2026-12-12T14:07:07Z` | 202 | `d8bb768176691a093d379aa33cda39b688148082aab8ff5122ba197b8cff1e4b` | 1.81 / 4.352 | [979831](https://mempool.space/block/0000000000000000000035f8c2b12f4b4b2000d824c61da276d0de6647cf03d1) | `0000000000000000000035f8c2b12f4b4b2000d824c61da276d0de6647cf03d1` |
| 113 | `2026-12-12T15:07:20Z` | 203 | `eb751c78afe742361e1c4348967ff9ce77590175856a9b2e3aca56e35db61de5` | 1.494 / 4.352 | [979836](https://mempool.space/block/000000000000000000015fb7d944c2b0d2422aac6509f528b86f1697faa81f97) | `000000000000000000015fb7d944c2b0d2422aac6509f528b86f1697faa81f97` |
| 114 | `2026-12-12T16:07:05Z` | 204 | `78802dd7ad1d5699fe626e69867eb00174dd4666daa6828e195f5781b4812047` | 3.177 / 4.352 | [979840](https://mempool.space/block/000000000000000000010f71c22dce71e0854bff689cf2cb2add7e58f0924720) | `000000000000000000010f71c22dce71e0854bff689cf2cb2add7e58f0924720` |
| 115 | `2026-12-12T17:07:12Z` | 205 | `a333dae5c94e5742bb7551bc9e2a622cb18dcaa107e6e1d3ef4e3669b6275402` | 0.525 / 4.352 | [979851](https://mempool.space/block/00000000000000000001982807a978f735a4ce7a7634672b6f77cde3367fb5de) | `00000000000000000001982807a978f735a4ce7a7634672b6f77cde3367fb5de` |
| 116 | `2026-12-12T18:06:52Z` | 206 | `397772fdd59b3d252c29563a9030f175bfa3a6bbc19fe51bf5127c7b9fdc8350` | 0.509 / 4.352 | [979862](https://mempool.space/block/00000000000000000001285fc4958a193ca90bb81a75e44292a7854630403ad4) | `00000000000000000001285fc4958a193ca90bb81a75e44292a7854630403ad4` |
| 117 | `2026-12-12T19:07:02Z` | 207 | `193d1abf586cf170e4a4b0d34f1acc03961a33e39e604cf1aca747ede80020e3` | 2.689 / 4.352 | [979864](https://mempool.space/block/00000000000000000001cbfeaf10eb08d8ae347eec17fdafae38dbb2bba74a26) | `00000000000000000001cbfeaf10eb08d8ae347eec17fdafae38dbb2bba74a26` |
| 118 | `2026-12-12T20:06:48Z` | 208 | `b249d3f8b07e30b4054ac93c72962fc7f95489161b34fb29124cd5b78976e3da` | 0.337 / 4.352 | [979871](https://mempool.space/block/00000000000000000000151ca1be3688ae746518714a569a81765e8ede73ac74) | `00000000000000000000151ca1be3688ae746518714a569a81765e8ede73ac74` |
| 119 | `2026-12-12T21:07:03Z` | 209 | `8b6acdb8979673fe58d80cb407effc4c1bbf46c7e09897a1741b4fb9c099e309` | 1.982 / 4.352 | [979874](https://mempool.space/block/000000000000000000008d62dbda145b0e2d9508de920b429cdd13c39ec1c354) | `000000000000000000008d62dbda145b0e2d9508de920b429cdd13c39ec1c354` |
| 120 | `2026-12-12T22:07:15Z` | 210 | `d613da239d88a29fee52f0a61a5166ae3b12ed825cb5db6db9872c48b5d73888` | 0.995 / 4.352 | [979880](https://mempool.space/block/000000000000000000015422dfb55c6daae5ece430ccc7bfc2be5a2440f43ce0) | `000000000000000000015422dfb55c6daae5ece430ccc7bfc2be5a2440f43ce0` |
| 121 | `2026-12-12T23:06:56Z` | 211 | `2e162a8ed56b0bc084d4c278e2483191bc84971af0cd22d6a5a757b437093ddb` | 1.537 / 4.352 | [979884](https://mempool.space/block/000000000000000000008075160a4a598e4a184d7627852bfbbeb61e230f640a) | `000000000000000000008075160a4a598e4a184d7627852bfbbeb61e230f640a` |
| 122 | `2026-12-13T00:09:09Z` | 212 | `d0db1699e1611da4e6a842931af51a30194dc43d99d8d1969cf85eb85c05ed0d` | 1.085 / 4.352 | [979896](https://mempool.space/block/000000000000000000010b346b044d396f34b639bd52b9e4087df0885fb59eb4) | `000000000000000000010b346b044d396f34b639bd52b9e4087df0885fb59eb4` |
| 123 | `2026-12-13T01:06:52Z` | 213 | `30384d47ba53c15d7e92a701de5df297dc8cbfb3821f906e00f1e43cc13372e2` | 0.969 / 4.352 | [979900](https://mempool.space/block/000000000000000000015054c41e2e77fa0e7906481ece3c2609f8c5cf99a7b5) | `000000000000000000015054c41e2e77fa0e7906481ece3c2609f8c5cf99a7b5` |
| 124 | `2026-12-13T02:07:11Z` | 214 | `54f12967b838572982d0f45cd19cfc0d2c11e9190f57c70a1cecac46058f7df1` | 0.259 / 4.352 | [979903](https://mempool.space/block/000000000000000000006868a78df06e47c358b8fff784768f54586b5149273a) | `000000000000000000006868a78df06e47c358b8fff784768f54586b5149273a` |
| 125 | `2026-12-13T03:07:21Z` | 215 | `33382ac928d3ed37c1577cb6324ef14a136e5269149ff2e85658dfec14ba78b2` | 0.485 / 4.352 | [979914](https://mempool.space/block/00000000000000000000a8ca0056930bcc8a380ff3190341040504787be881f0) | `00000000000000000000a8ca0056930bcc8a380ff3190341040504787be881f0` |
| 126 | `2026-12-13T04:07:08Z` | 216 | `3784264b135cdb49ab55340890528483884818683ec077d2f6818b84bfcfbd05` | 0.507 / 4.352 | [979920](https://mempool.space/block/000000000000000000000838d719aab0da527bc4618d4b63d683e8d7cac99b32) | `000000000000000000000838d719aab0da527bc4618d4b63d683e8d7cac99b32` |
| 127 | `2026-12-13T05:07:20Z` | 217 | `c6dbe45422e41122046c66443251d0ddbac36788657427b7a7f59db451a06850` | 8.18 / 4.352 | [979920](https://mempool.space/block/000000000000000000000838d719aab0da527bc4618d4b63d683e8d7cac99b32) | `000000000000000000000838d719aab0da527bc4618d4b63d683e8d7cac99b32` |
| 128 | `2026-12-13T06:07:05Z` | 218 | `367adde61917f587637b8b16ba21fe3b46bedeeb83cc2cb4a3deb879711fa145` | 1.004 / 4.352 | [979939](https://mempool.space/block/00000000000000000000ec0b7967197f2ae9aa2165f6e8949e5f3c9808832aa9) | `00000000000000000000ec0b7967197f2ae9aa2165f6e8949e5f3c9808832aa9` |
| 129 | `2026-12-13T07:07:22Z` | 219 | `378224b46b5a2f09421850319cdd87c00cbdac3cbba30326b6598b692331a738` | 0.483 / 4.352 | [979942](https://mempool.space/block/000000000000000000015304a11e150706f32b6f390b3d80be7e5149ecb335b6) | `000000000000000000015304a11e150706f32b6f390b3d80be7e5149ecb335b6` |
| 130 | `2026-12-13T08:07:02Z` | 220 | `54980a5fdd5f6399b15ec37c78a0fe39708666c6e0240efc98e4ac1e5dbcf10d` | 0.933 / 4.352 | pending | `stamped_to_ots_calendars_pending_block` |


