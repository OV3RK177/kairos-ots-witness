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
| Seals & Decisions Anchored | `58` Merkle seals (`57` BTC-confirmed), `148` hourly decisions, `14` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=57`) | Merkle `af8cd23b6c54d3b8d6133f4fe08021831e96cb9f0e8c854da824fa543e7a689b` -> BTC Block [979521](https://mempool.space/block/00000000000000000000cfacf267e45ea7c28995ee5104aaab19f6205c67bbee) (`00000000000000000000cfacf267e45ea7c28995ee5104aaab19f6205c67bbee`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `148` (`2026-12-10T08:07:15+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1195.61 | +19.56% | 14.49% | 1.000 | 319.08 | 1195.61 | 0.00 | 5.06 | 21.64 | 0 | 26 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1184.87 | +18.49% | 13.77% | 1.000 | 872.86 | 1134.43 | 50.44 | 5.09 | 20.84 | 0 | 27 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1180.33 | +18.03% | 13.54% | 1.000 | 866.98 | 1130.15 | 50.19 | 9.21 | 19.70 | 0 | 26 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1141.63 | +14.16% | 13.17% | 0.400 | 576.92 | 1141.63 | 0.00 | 2.01 | 9.76 | 0 | 83 | FALSE |
| 5 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1118.68 | +11.87% | 13.96% | 0.405 | 1281.56 | 968.70 | 149.97 | 3.07 | 10.44 | 0 | 74 | FALSE |
| 6 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1113.27 | +11.33% | 14.20% | 0.386 | 1228.36 | 964.36 | 148.92 | 6.66 | 10.37 | 0 | 92 | FALSE |
| 7 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1106.89 | +10.69% | 11.41% | 0.456 | 1150.64 | 956.81 | 150.08 | 2.32 | 8.40 | 0 | 93 | FALSE |
| 8 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1096.60 | +9.66% | 12.68% | 1.000 | 847.05 | 1046.16 | 50.44 | 2.72 | 18.02 | 0 | 29 | FALSE |
| 9 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1021.91 | +2.19% | 9.20% | 1.000 | 3346.49 | 1021.91 | 0.00 | 12.16 | 3.93 | 0 | 5 | FALSE |
| 10 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1008.78 | +0.88% | 4.99% | 1.000 | 11554.57 | 0.00 | 1008.78 | 4.85 | 4.45 | 0 | 0 | FALSE |
| 11 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 996.83 | -0.32% | 1.19% | 1.000 | 383.36 | 996.83 | 0.00 | 1.33 | 3.02 | 0 | 51 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 988.88 | -1.11% | 17.13% | 1.000 | 810.11 | 938.44 | 50.44 | 7.71 | 15.43 | 2 | 37 | FALSE |
| 13 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 980.34 | -1.97% | 18.84% | 1.000 | 0.00 | 980.34 | 0.00 | 6.52 | 11.73 | 0 | 0 | FALSE |
| 14 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 974.59 | -2.54% | 18.83% | 1.000 | 376.19 | 974.59 | 0.00 | 7.70 | 14.38 | 0 | 69 | FALSE |
| 15 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 958.00 | -4.20% | 19.17% | 1.000 | 352.77 | 958.00 | 0.00 | 11.20 | 15.57 | 0 | 83 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 949.79 | -5.02% | 19.44% | 1.000 | 321.44 | 949.79 | 0.00 | 14.05 | 13.68 | 0 | 79 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 900.51 | -9.95% | 25.34% | 1.000 | 324.42 | 900.51 | 0.00 | 5.96 | 13.51 | 0 | 72 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 852.55 | -14.74% | 31.67% | 1.000 | 299.37 | 852.55 | 0.00 | 5.84 | 10.79 | 0 | 74 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 824.82 | -17.52% | 26.06% | 1.000 | 292.38 | 824.82 | 0.00 | 4.12 | 10.40 | 0 | 73 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 760.17 | -23.98% | 26.67% | 1.000 | 0.00 | 760.17 | 0.00 | 11.34 | 5.10 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 747.02 | -25.30% | 27.14% | 1.000 | 0.00 | 747.02 | 0.00 | 4.75 | 6.18 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 34 | `2026-12-09T08:07:27Z` | 124 | `5970e0289999741a901a41cddb59b6aa3dc352c0d8285e9017aa28a8a3ed8fad` | 1.132 / 0.599 | [979398](https://mempool.space/block/00000000000000000000649bff139d9604118107fb5d252bf5871f259e02e7b7) | `00000000000000000000649bff139d9604118107fb5d252bf5871f259e02e7b7` |
| 35 | `2026-12-09T09:07:19Z` | 125 | `40dbabb3aaa2823800a81d0844b7149ce98b68b5c452813094d9733ead925a0a` | 1.9 / 0.409 | [979407](https://mempool.space/block/000000000000000000008ce07c081e2b4c83bc00c85ec49c0001dc6a2bf9574a) | `000000000000000000008ce07c081e2b4c83bc00c85ec49c0001dc6a2bf9574a` |
| 36 | `2026-12-09T10:07:05Z` | 126 | `21969dc4bd04ec2bda215ba8649680b3d361615f52a0022cdd5abd814960f1ba` | 4.137 / 0.479 | [979410](https://mempool.space/block/000000000000000000017ae9e4c9ce4f69d4a7ede1c884b00624ab835973cda7) | `000000000000000000017ae9e4c9ce4f69d4a7ede1c884b00624ab835973cda7` |
| 37 | `2026-12-09T11:07:13Z` | 127 | `455b003103bb369401a3e4f89267b7f6c2e329032b9e95db47c1a45ef3bdf6fd` | 9.95 / 0.598 | [979414](https://mempool.space/block/000000000000000000012d1d44bd40bc7fc014a9081d52ca075d536aeec86f13) | `000000000000000000012d1d44bd40bc7fc014a9081d52ca075d536aeec86f13` |
| 38 | `2026-12-09T12:07:44Z` | 128 | `303f40be92282b49a22c7d3a53fe9441e77f7f280d988dc57c472583c319fa0b` | 1.931 / 0.403 | [979425](https://mempool.space/block/00000000000000000000cffbdafe7b0960e887cfcfe07e581a844be8983d933a) | `00000000000000000000cffbdafe7b0960e887cfcfe07e581a844be8983d933a` |
| 39 | `2026-12-09T13:07:16Z` | 129 | `b7f82c5c812319f4890ef23acdce025c8e26a2f88c88a12a95d8df57ddefddbb` | 2.469 / 0.643 | [979432](https://mempool.space/block/00000000000000000000f152d460ee0332077255f35691275b372e99eebb9a23) | `00000000000000000000f152d460ee0332077255f35691275b372e99eebb9a23` |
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
| 58 | `2026-12-10T08:07:18Z` | 148 | `80e29603344922b21d01a9046c95dee362971411c58ae373ef85b3de740f07cf` | 6.067 / 1.427 | pending | `stamped_to_ots_calendars_pending_block` |


