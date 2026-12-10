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
| Seals & Decisions Anchored | `64` Merkle seals (`64` BTC-confirmed), `154` hourly decisions, `14` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=64`) | Merkle `2c6e5012b072e8f76c0bbd6f7a036d09808caf0b7095ae4b1b31e45c75134db4` -> BTC Block [979557](https://mempool.space/block/0000000000000000000065bef5bfaa567a20a0ca553d3f220977af64d4036059) (`0000000000000000000065bef5bfaa567a20a0ca553d3f220977af64d4036059`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `154` (`2026-12-10T14:07:12+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1198.16 | +19.82% | 14.49% | 1.000 | 317.96 | 1198.16 | 0.00 | 5.06 | 21.70 | 0 | 26 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1189.78 | +18.98% | 13.77% | 1.000 | 871.96 | 1137.01 | 52.77 | 5.09 | 20.89 | 0 | 27 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1185.21 | +18.52% | 13.54% | 1.000 | 866.06 | 1132.71 | 52.50 | 9.21 | 19.75 | 0 | 26 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1149.34 | +14.93% | 13.17% | 0.400 | 572.78 | 1149.34 | 0.00 | 2.01 | 9.82 | 0 | 83 | FALSE |
| 5 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1129.38 | +12.94% | 13.96% | 0.405 | 1277.25 | 976.65 | 152.73 | 3.07 | 10.50 | 0 | 74 | FALSE |
| 6 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1123.52 | +12.35% | 14.20% | 0.386 | 1224.25 | 971.94 | 151.58 | 6.66 | 10.43 | 0 | 92 | FALSE |
| 7 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1116.58 | +11.66% | 11.41% | 0.456 | 1146.70 | 964.04 | 152.53 | 2.32 | 8.46 | 0 | 93 | FALSE |
| 8 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1101.30 | +10.13% | 12.68% | 1.000 | 846.20 | 1048.53 | 52.77 | 2.72 | 18.07 | 0 | 29 | FALSE |
| 9 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1055.38 | +5.54% | 4.99% | 1.000 | 11554.57 | 0.00 | 1055.38 | 4.85 | 4.45 | 0 | 0 | FALSE |
| 10 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1048.29 | +4.83% | 9.52% | 1.000 | 3328.32 | 1048.29 | 0.00 | 12.16 | 4.26 | 0 | 5 | FALSE |
| 11 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 999.71 | -0.03% | 1.19% | 1.000 | 380.45 | 999.71 | 0.00 | 1.33 | 3.08 | 0 | 51 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 993.52 | -0.65% | 17.13% | 1.000 | 809.54 | 940.75 | 52.77 | 7.71 | 15.47 | 2 | 37 | FALSE |
| 13 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 980.34 | -1.97% | 18.84% | 1.000 | 0.00 | 980.34 | 0.00 | 6.52 | 11.73 | 0 | 0 | FALSE |
| 14 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 977.46 | -2.25% | 18.83% | 1.000 | 373.27 | 977.46 | 0.00 | 7.70 | 14.43 | 0 | 69 | FALSE |
| 15 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 960.64 | -3.94% | 19.17% | 1.000 | 349.96 | 960.64 | 0.00 | 11.20 | 15.62 | 0 | 83 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 952.96 | -4.70% | 19.44% | 1.000 | 319.19 | 952.96 | 0.00 | 14.05 | 13.74 | 0 | 79 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 903.73 | -9.63% | 25.34% | 1.000 | 322.16 | 903.73 | 0.00 | 5.96 | 13.56 | 0 | 72 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 855.40 | -14.46% | 31.67% | 1.000 | 297.42 | 855.40 | 0.00 | 5.84 | 10.84 | 0 | 74 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 827.60 | -17.24% | 26.06% | 1.000 | 290.46 | 827.60 | 0.00 | 4.12 | 10.45 | 0 | 73 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 760.17 | -23.98% | 26.67% | 1.000 | 0.00 | 760.17 | 0.00 | 11.34 | 5.10 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 747.02 | -25.30% | 27.14% | 1.000 | 0.00 | 747.02 | 0.00 | 4.75 | 6.18 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 40 | `2026-12-09T14:07:25Z` | 130 | `af13c19f989d958c6c99fcddc2c5c2bc44420cd474fa3c71c0bc43faf53fb29d` | 7.319 / 0.3 | [979441](https://mempool.space/block/000000000000000000003cfe64bcf0faec3fc5122e5a7ae9cc9985c0e1c4c81f) | `000000000000000000003cfe64bcf0faec3fc5122e5a7ae9cc9985c0e1c4c81f` |
| 41 | `2026-12-09T15:07:05Z` | 131 | `a3c89e469f542526a3ef63a6aeb1ff65dfeace3f6a569ad30185a7426b8d99cb` | 13.713 / 0.806 | [979441](https://mempool.space/block/000000000000000000003cfe64bcf0faec3fc5122e5a7ae9cc9985c0e1c4c81f) | `000000000000000000003cfe64bcf0faec3fc5122e5a7ae9cc9985c0e1c4c81f` |
| 42 | `2026-12-09T16:07:04Z` | 132 | `ec5eecb6296b3362fbe351bc84b537e3757a58bf1616895206b004eac0ac522b` | 3.215 / 0.323 | [979445](https://mempool.space/block/00000000000000000000537a0c2895401f0c21d307b635a672885c96c6de1318) | `00000000000000000000537a0c2895401f0c21d307b635a672885c96c6de1318` |
| 43 | `2026-12-09T17:06:59Z` | 133 | `451abc04cc1ec39affc9b1b2be95deec6252e9b4f2beae7acfe453eecdbe1c03` | 1.916 / 0.36 | [979452](https://mempool.space/block/00000000000000000001541d5e5f5b7815e1316acdf82f6aee6d916e2aef3cb3) | `00000000000000000001541d5e5f5b7815e1316acdf82f6aee6d916e2aef3cb3` |
| 44 | `2026-12-09T18:06:57Z` | 134 | `5e4630f190f41ff03b8a056d14ac38c68c9ef098b6a9fbf7449fbce17155813f` | 3.623 / 0.093 | [979460](https://mempool.space/block/0000000000000000000155a6f785baee03202e82c549fc6f51080b37e27ffba2) | `0000000000000000000155a6f785baee03202e82c549fc6f51080b37e27ffba2` |
| 45 | `2026-12-09T19:06:55Z` | 135 | `9c9f40e16ab7b588df6ffeddefe3b0a48ad2f8e915a04e7f04439639182d1b0f` | 10.629 / 1.339 | [979460](https://mempool.space/block/0000000000000000000155a6f785baee03202e82c549fc6f51080b37e27ffba2) | `0000000000000000000155a6f785baee03202e82c549fc6f51080b37e27ffba2` |
| 46 | `2026-12-09T20:07:10Z` | 136 | `41191ba2c43e2b1e468faa881ef2f63ab982c03d2e5f166c2a8757d1fca63d3a` | 7.126 / 3.217 | [979470](https://mempool.space/block/00000000000000000000d07991bac72fbd511e6ec7e5b7ad848abfb9e7b83339) | `00000000000000000000d07991bac72fbd511e6ec7e5b7ad848abfb9e7b83339` |
| 47 | `2026-12-09T21:07:24Z` | 137 | `fac3602bcbca8fe4473163d4ac9b8ccea462080e6a0637d52c8986860e5153d6` | 3.975 / 0.43 | [979470](https://mempool.space/block/00000000000000000000d07991bac72fbd511e6ec7e5b7ad848abfb9e7b83339) | `00000000000000000000d07991bac72fbd511e6ec7e5b7ad848abfb9e7b83339` |
| 48 | `2026-12-09T22:06:51Z` | 138 | `af68c2d49492593b2ef29f4633f71bc9584c1cfad62a0ad9de2a1ef58d5f4bfa` | 1.637 / 0.0 | [979477](https://mempool.space/block/0000000000000000000195efa776728839d7e9cdada769c6cbfdb2a1d866db3e) | `0000000000000000000195efa776728839d7e9cdada769c6cbfdb2a1d866db3e` |
| 49 | `2026-12-09T23:07:16Z` | 139 | `8c2177191f45025ae20b5ea34c904ad50d5158848070c31a36f6ce719bb3ed41` | 1.649 / 0.093 | [979483](https://mempool.space/block/00000000000000000001238a2011e80ef1bd55278d308b284eb8b994956111f3) | `00000000000000000001238a2011e80ef1bd55278d308b284eb8b994956111f3` |
| 50 | `2026-12-10T00:09:08Z` | 140 | `6aa860d9adedb598b54682e2e54a9586fb43f520afd6ec1f992625dd2a2dd1d5` | 3.922 / 0.351 | [979485](https://mempool.space/block/00000000000000000000e2a3542ead390f916be881250c061bb94e65da06e0c0) | `00000000000000000000e2a3542ead390f916be881250c061bb94e65da06e0c0` |
| 51 | `2026-12-10T01:07:10Z` | 141 | `a8266ba790b7a3f69db5a4283ae8d8cb43339f8ed91ec52bd91e84e71bb39e22` | 6.855 / 0.419 | [979497](https://mempool.space/block/00000000000000000000b5f885d875c1c7a00b6fcf4b4f988e1420bbe0e6a28e) | `00000000000000000000b5f885d875c1c7a00b6fcf4b4f988e1420bbe0e6a28e` |
| 52 | `2026-12-10T02:07:18Z` | 142 | `72ea3e825015eb2b497eb4b1441bd7607e35b4da95553bf316d71d6a94f29997` | 2.956 / 0.592 | [979500](https://mempool.space/block/00000000000000000000b88255c6445d177596c7ed793c196c0921431e69d24f) | `00000000000000000000b88255c6445d177596c7ed793c196c0921431e69d24f` |
| 53 | `2026-12-10T03:07:12Z` | 143 | `acff33e7fba0b915b26cb3bf3e672d08eeac292102c9e3a8b24bc798782ec379` | 3.45 / 0.138 | [979500](https://mempool.space/block/00000000000000000000b88255c6445d177596c7ed793c196c0921431e69d24f) | `00000000000000000000b88255c6445d177596c7ed793c196c0921431e69d24f` |
| 54 | `2026-12-10T04:07:10Z` | 144 | `4b0cb72a59e549ff1a28d22091867e28d24e992625b3bbd7b46b533a4746449e` | 1.842 / 0.186 | [979509](https://mempool.space/block/00000000000000000001874dc390e6f107ba350005f508697eda9cce8aeefde0) | `00000000000000000001874dc390e6f107ba350005f508697eda9cce8aeefde0` |
| 55 | `2026-12-10T05:07:21Z` | 145 | `680aeaa7746e4ea79e06e502bdbce5e915c34db2f090dfa3e95cfb385cc464a2` | 3.575 / 0.279 | [979513](https://mempool.space/block/00000000000000000000591f716f2b694dc9ff034f09c38c1283bdac8f41772c) | `00000000000000000000591f716f2b694dc9ff034f09c38c1283bdac8f41772c` |
| 56 | `2026-12-10T06:07:16Z` | 146 | `490bcd5fdc384356a561fcfaebf83f50eff918e8d3ab02e53318a38f6af4e468` | 3.225 / 1.079 | [979521](https://mempool.space/block/00000000000000000000cfacf267e45ea7c28995ee5104aaab19f6205c67bbee) | `00000000000000000000cfacf267e45ea7c28995ee5104aaab19f6205c67bbee` |
| 57 | `2026-12-10T07:06:55Z` | 147 | `af8cd23b6c54d3b8d6133f4fe08021831e96cb9f0e8c854da824fa543e7a689b` | 1.405 / 0.965 | [979521](https://mempool.space/block/00000000000000000000cfacf267e45ea7c28995ee5104aaab19f6205c67bbee) | `00000000000000000000cfacf267e45ea7c28995ee5104aaab19f6205c67bbee` |
| 58 | `2026-12-10T08:07:18Z` | 148 | `80e29603344922b21d01a9046c95dee362971411c58ae373ef85b3de740f07cf` | 6.067 / 1.427 | [979525](https://mempool.space/block/000000000000000000009d8dfea8dd140b5018a9247042a90d6d090e19d27e51) | `000000000000000000009d8dfea8dd140b5018a9247042a90d6d090e19d27e51` |
| 59 | `2026-12-10T09:06:54Z` | 149 | `d80467bbe1d90805ae954afce2c2f4927f57ca244f02e692eed4a2cfd2e7b977` | 2.327 / 0.525 | [979531](https://mempool.space/block/000000000000000000007b70772ffb63091b4d8e30391f11f70d7cf0e5641dfa) | `000000000000000000007b70772ffb63091b4d8e30391f11f70d7cf0e5641dfa` |
| 60 | `2026-12-10T10:07:11Z` | 150 | `b6a0e3099e3c1136c894037c9a2a9c70888596677aff55c8438636e47747798e` | 3.191 / 0.804 | [979531](https://mempool.space/block/000000000000000000007b70772ffb63091b4d8e30391f11f70d7cf0e5641dfa) | `000000000000000000007b70772ffb63091b4d8e30391f11f70d7cf0e5641dfa` |
| 61 | `2026-12-10T11:06:53Z` | 151 | `81f787e4180a46902affd12bf34ac2507ead8ebab8e6ef94c04d9dcb509b4e20` | 1.6 / 1.553 | [979539](https://mempool.space/block/00000000000000000000f505d5882cbda765b7f00ac9e1801501b9541f93fc99) | `00000000000000000000f505d5882cbda765b7f00ac9e1801501b9541f93fc99` |
| 62 | `2026-12-10T12:07:09Z` | 152 | `78257efea61a6640c4325908d75a8280e2066c9020e5072217b31426814a1d9b` | 1.345 / 1.013 | [979545](https://mempool.space/block/00000000000000000001a9a30ec9db698ada647f1b0cbc2c2172efa2b79d0970) | `00000000000000000001a9a30ec9db698ada647f1b0cbc2c2172efa2b79d0970` |
| 63 | `2026-12-10T13:07:49Z` | 153 | `a7e435171285a5d89a92b43f7cf883ace2fac54b4eb90bf3b496a9d9be537e63` | 1.687 / 0.582 | [979550](https://mempool.space/block/0000000000000000000109eb76c0f126945bce36aee2a42a25f659100486d630) | `0000000000000000000109eb76c0f126945bce36aee2a42a25f659100486d630` |
| 64 | `2026-12-10T14:07:15Z` | 154 | `2c6e5012b072e8f76c0bbd6f7a036d09808caf0b7095ae4b1b31e45c75134db4` | 6.984 / 0.987 | [979557](https://mempool.space/block/0000000000000000000065bef5bfaa567a20a0ca553d3f220977af64d4036059) | `0000000000000000000065bef5bfaa567a20a0ca553d3f220977af64d4036059` |


