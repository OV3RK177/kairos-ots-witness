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
| Seals & Decisions Anchored | `40` Merkle seals (`38` BTC-confirmed), `130` hourly decisions, `14` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=38`) | Merkle `303f40be92282b49a22c7d3a53fe9441e77f7f280d988dc57c472583c319fa0b` -> BTC Block [979425](https://mempool.space/block/00000000000000000000cffbdafe7b0960e887cfcfe07e581a844be8983d933a) (`00000000000000000000cffbdafe7b0960e887cfcfe07e581a844be8983d933a`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `130` (`2026-12-09T14:07:21+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1146.58 | +14.66% | 12.21% | 0.430 | 825.96 | 1146.58 | 0.00 | 1.82 | 9.64 | 0 | 46 | FALSE |
| 2 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1130.13 | +13.01% | 14.49% | 1.000 | 2836.35 | 1130.13 | 0.00 | 4.60 | 19.54 | 0 | 21 | FALSE |
| 3 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1125.85 | +12.58% | 13.07% | 0.444 | 1704.91 | 975.21 | 150.64 | 2.83 | 10.24 | 0 | 46 | FALSE |
| 4 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1123.49 | +12.35% | 13.77% | 1.000 | 3269.93 | 1072.59 | 50.90 | 4.65 | 18.79 | 0 | 22 | FALSE |
| 5 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1120.33 | +12.03% | 13.35% | 0.424 | 1620.69 | 970.76 | 149.57 | 6.12 | 10.17 | 0 | 55 | FALSE |
| 6 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1120.09 | +12.01% | 13.54% | 1.000 | 3257.39 | 1069.44 | 50.65 | 8.34 | 17.66 | 0 | 21 | FALSE |
| 7 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1111.22 | +11.12% | 10.71% | 0.484 | 1447.43 | 960.58 | 150.64 | 2.14 | 8.22 | 0 | 54 | FALSE |
| 8 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1080.18 | +8.02% | 6.98% | 1.000 | 3287.31 | 1080.18 | 0.00 | 10.25 | 2.88 | 0 | 5 | FALSE |
| 9 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1036.15 | +3.61% | 12.68% | 1.000 | 3205.46 | 985.25 | 50.90 | 2.30 | 16.03 | 0 | 23 | FALSE |
| 10 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1017.96 | +1.80% | 4.99% | 1.000 | 11845.23 | 0.00 | 1017.96 | 4.81 | 3.33 | 0 | 0 | FALSE |
| 11 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1002.77 | +0.28% | 0.91% | 1.000 | 427.18 | 1002.77 | 0.00 | 1.09 | 2.75 | 0 | 47 | FALSE |
| 12 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 949.99 | -5.00% | 18.83% | 1.000 | 1526.50 | 949.99 | 0.00 | 6.93 | 13.27 | 0 | 63 | FALSE |
| 13 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 949.65 | -5.03% | 17.13% | 1.000 | 2395.68 | 898.76 | 50.90 | 7.42 | 14.05 | 2 | 31 | FALSE |
| 14 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 949.19 | -5.08% | 18.84% | 1.000 | 1175.10 | 949.19 | 0.00 | 5.98 | 10.83 | 0 | 0 | FALSE |
| 15 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 926.33 | -7.37% | 19.44% | 1.000 | 1483.95 | 926.33 | 0.00 | 12.62 | 12.60 | 0 | 68 | FALSE |
| 16 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 923.01 | -7.70% | 19.17% | 1.000 | 1938.53 | 923.01 | 0.00 | 9.32 | 14.13 | 0 | 73 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 874.56 | -12.54% | 25.34% | 1.000 | 1534.57 | 874.56 | 0.00 | 5.20 | 12.39 | 0 | 63 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 835.97 | -16.40% | 31.67% | 1.000 | 1142.44 | 835.97 | 0.00 | 5.27 | 9.98 | 0 | 64 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 808.83 | -19.12% | 26.06% | 1.000 | 1105.72 | 808.83 | 0.00 | 3.57 | 9.61 | 0 | 63 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 753.37 | -24.66% | 26.67% | 1.000 | 258.67 | 753.37 | 0.00 | 11.10 | 4.90 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 742.39 | -25.76% | 27.14% | 1.000 | 172.47 | 742.39 | 0.00 | 4.67 | 6.05 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 16 | `2026-12-08T14:07:03Z` | 106 | `ce9cc66be40f4bca0d856df34c3da40a021444b0b957a974a4288aa732d58159` | 9.136 / 0.643 | [979294](https://mempool.space/block/000000000000000000015a7c1531a8ded3b726591704cd3c56fae3c166425ef9) | `000000000000000000015a7c1531a8ded3b726591704cd3c56fae3c166425ef9` |
| 17 | `2026-12-08T15:07:00Z` | 107 | `133bc9b45e2e36d3f1ce2a5590768ecbc269f9097861d9035c0a8ea3faf6400e` | 4.071 / 1.337 | [979299](https://mempool.space/block/00000000000000000000f0dabc00b3f2d81b055f3164521680827151b24831b7) | `00000000000000000000f0dabc00b3f2d81b055f3164521680827151b24831b7` |
| 18 | `2026-12-08T16:07:04Z` | 108 | `7245d6aec676341fc32e906281b14ccef2a7e11f7c9de9c66fb0c9e4bc37116c` | 3.045 / 1.104 | [979304](https://mempool.space/block/000000000000000000014c8599a6a45701a3e5ee400c17e57d7ba66b39b1f5ca) | `000000000000000000014c8599a6a45701a3e5ee400c17e57d7ba66b39b1f5ca` |
| 19 | `2026-12-08T17:07:31Z` | 109 | `c1fae3868999cbf81ca0ecafd2c003d1393781e39de57ab4b5b16394fe543df8` | 2.385 / 0.322 | [979305](https://mempool.space/block/00000000000000000001ea915b68408de27783cdfef5f0f35072c7f15854ff87) | `00000000000000000001ea915b68408de27783cdfef5f0f35072c7f15854ff87` |
| 20 | `2026-12-08T18:07:22Z` | 110 | `e46c556e44c56be6332584e7edbab58e93da1934cb692aee743053f983869abc` | 10.417 / 0.597 | [979315](https://mempool.space/block/000000000000000000011a50f710eb9b6f49f92111afee788b0e89abf18ccb91) | `000000000000000000011a50f710eb9b6f49f92111afee788b0e89abf18ccb91` |
| 21 | `2026-12-08T19:07:07Z` | 111 | `1025aa6b8d2802a57b80cac3412eee017e04026ea02ab2fd61e71cbe60dc0e39` | 1.588 / 0.281 | [979320](https://mempool.space/block/000000000000000000016aea32a1584a965a30d35af0f341ebecd722e9f5c547) | `000000000000000000016aea32a1584a965a30d35af0f341ebecd722e9f5c547` |
| 22 | `2026-12-08T20:07:38Z` | 112 | `6f47323a451e522865a4bf4f2fdb9bf7b52023c914177e29573c3db1baf7de98` | 4.542 / 0.351 | [979327](https://mempool.space/block/000000000000000000006f8d1634c21bce9d577463b74f91288bcaccaed75f07) | `000000000000000000006f8d1634c21bce9d577463b74f91288bcaccaed75f07` |
| 23 | `2026-12-08T21:07:27Z` | 113 | `22023304c5409f718bfb788bdfe64239c723f2b1a21ae8211b74b3147fcebf4e` | 0.425 / 0.12 | [979334](https://mempool.space/block/00000000000000000000c1841ca3ce02cb9dda746e69fc782fb183d587901d6a) | `00000000000000000000c1841ca3ce02cb9dda746e69fc782fb183d587901d6a` |
| 24 | `2026-12-08T22:07:03Z` | 114 | `0759ab1b3ff801f486d6ecbd3ac54c954e6b288254922cc8653f71d49a215a8a` | 1.82 / 0.06 | [979344](https://mempool.space/block/0000000000000000000139aa4bd6d96e5bb58686894fd7264f5cc7acef368e2b) | `0000000000000000000139aa4bd6d96e5bb58686894fd7264f5cc7acef368e2b` |
| 25 | `2026-12-08T23:07:07Z` | 115 | `0ae15e22af2e50f3ca091a0ad555f5e373b013fa26eacc4075c1760a1066959d` | 2.814 / 0.276 | [979355](https://mempool.space/block/000000000000000000009e3bcb0d42bd3a678a2a4a2dc3527aab601ebbed9aa0) | `000000000000000000009e3bcb0d42bd3a678a2a4a2dc3527aab601ebbed9aa0` |
| 26 | `2026-12-09T00:09:38Z` | 116 | `7340c1a07ba75787a97bc3c20bee0ccce6d512ea5b7da092dc901d4f3ce51960` | 2.344 / 0.175 | [979355](https://mempool.space/block/000000000000000000009e3bcb0d42bd3a678a2a4a2dc3527aab601ebbed9aa0) | `000000000000000000009e3bcb0d42bd3a678a2a4a2dc3527aab601ebbed9aa0` |
| 27 | `2026-12-09T01:07:10Z` | 117 | `457ef3674e52a65b3dbf1431b45b9835410bb787361db63448eecfa6165372a9` | 2.352 / 0.24 | [979355](https://mempool.space/block/000000000000000000009e3bcb0d42bd3a678a2a4a2dc3527aab601ebbed9aa0) | `000000000000000000009e3bcb0d42bd3a678a2a4a2dc3527aab601ebbed9aa0` |
| 28 | `2026-12-09T02:07:25Z` | 118 | `01ab0f2e59c2dfffd357244366b0751e91257892594e346a018863085c6b3b65` | 1.306 / 0.18 | [979360](https://mempool.space/block/0000000000000000000179aaf335e607fbfca164ccf54f9e6f39b17d9ed3f1ce) | `0000000000000000000179aaf335e607fbfca164ccf54f9e6f39b17d9ed3f1ce` |
| 29 | `2026-12-09T03:07:11Z` | 119 | `51388d64a2fd0a511d33539d5e9d3cb9baaefe8f3ba687d878d75528c1d16ea5` | 1.471 / 0.538 | [979364](https://mempool.space/block/000000000000000000010d8f563b29870b3cef197a85539d3d5f6f0f65551262) | `000000000000000000010d8f563b29870b3cef197a85539d3d5f6f0f65551262` |
| 30 | `2026-12-09T04:07:25Z` | 120 | `ce72f2f01d6c4b69cff6119f69b47ae2e832276cf6919c8482f07faf892ea0cd` | 4.739 / 0.184 | [979364](https://mempool.space/block/000000000000000000010d8f563b29870b3cef197a85539d3d5f6f0f65551262) | `000000000000000000010d8f563b29870b3cef197a85539d3d5f6f0f65551262` |
| 31 | `2026-12-09T05:06:55Z` | 121 | `8b5d8f0da2028174d3e0e4ccd856c776090500172dc242936c88b1a297307ef0` | 1.263 / 0.175 | [979382](https://mempool.space/block/00000000000000000000eee3cca425dbd08fd65a88f0a277720e37e30984ea1e) | `00000000000000000000eee3cca425dbd08fd65a88f0a277720e37e30984ea1e` |
| 32 | `2026-12-09T06:07:00Z` | 122 | `e3abca4c2a37f3e505a35cd0384b9ee4c70e2ed8ae0e1ccceb6e563e1d25a8f6` | 0.746 / 0.419 | [979379](https://mempool.space/block/00000000000000000000323ba41ddea40992b00d8aebc61ed464b82182d8cd4f) | `00000000000000000000323ba41ddea40992b00d8aebc61ed464b82182d8cd4f` |
| 33 | `2026-12-09T07:07:00Z` | 123 | `ca324ea327d066db32de5d8debee8dbfc23492908d4436fb248ca6d86c833c77` | 1.48 / 0.269 | [979390](https://mempool.space/block/00000000000000000001a333833d5ed9de4dbe6778bd1a22935349ed14495bc8) | `00000000000000000001a333833d5ed9de4dbe6778bd1a22935349ed14495bc8` |
| 34 | `2026-12-09T08:07:27Z` | 124 | `5970e0289999741a901a41cddb59b6aa3dc352c0d8285e9017aa28a8a3ed8fad` | 1.132 / 0.599 | [979398](https://mempool.space/block/00000000000000000000649bff139d9604118107fb5d252bf5871f259e02e7b7) | `00000000000000000000649bff139d9604118107fb5d252bf5871f259e02e7b7` |
| 35 | `2026-12-09T09:07:19Z` | 125 | `40dbabb3aaa2823800a81d0844b7149ce98b68b5c452813094d9733ead925a0a` | 1.9 / 0.409 | [979407](https://mempool.space/block/000000000000000000008ce07c081e2b4c83bc00c85ec49c0001dc6a2bf9574a) | `000000000000000000008ce07c081e2b4c83bc00c85ec49c0001dc6a2bf9574a` |
| 36 | `2026-12-09T10:07:05Z` | 126 | `21969dc4bd04ec2bda215ba8649680b3d361615f52a0022cdd5abd814960f1ba` | 4.137 / 0.479 | [979410](https://mempool.space/block/000000000000000000017ae9e4c9ce4f69d4a7ede1c884b00624ab835973cda7) | `000000000000000000017ae9e4c9ce4f69d4a7ede1c884b00624ab835973cda7` |
| 37 | `2026-12-09T11:07:13Z` | 127 | `455b003103bb369401a3e4f89267b7f6c2e329032b9e95db47c1a45ef3bdf6fd` | 9.95 / 0.598 | [979414](https://mempool.space/block/000000000000000000012d1d44bd40bc7fc014a9081d52ca075d536aeec86f13) | `000000000000000000012d1d44bd40bc7fc014a9081d52ca075d536aeec86f13` |
| 38 | `2026-12-09T12:07:44Z` | 128 | `303f40be92282b49a22c7d3a53fe9441e77f7f280d988dc57c472583c319fa0b` | 1.931 / 0.403 | [979425](https://mempool.space/block/00000000000000000000cffbdafe7b0960e887cfcfe07e581a844be8983d933a) | `00000000000000000000cffbdafe7b0960e887cfcfe07e581a844be8983d933a` |
| 39 | `2026-12-09T13:07:16Z` | 129 | `b7f82c5c812319f4890ef23acdce025c8e26a2f88c88a12a95d8df57ddefddbb` | 2.469 / 0.643 | pending | `stamped_to_ots_calendars_pending_block` |
| 40 | `2026-12-09T14:07:25Z` | 130 | `af13c19f989d958c6c99fcddc2c5c2bc44420cd474fa3c71c0bc43faf53fb29d` | 7.319 / 0.3 | pending | `stamped_to_ots_calendars_pending_block` |


