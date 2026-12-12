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
| Seals & Decisions Anchored | `104` Merkle seals (`103` BTC-confirmed), `194` hourly decisions, `14` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=103`) | Merkle `8ac3918fa27e7620e76726a12a6cc6684b7c018c6414a5fece8a29fe2044372c` -> BTC Block [979757](https://mempool.space/block/0000000000000000000047502c71a80b6caf08129be99e4f375b2c61c7264335) (`0000000000000000000047502c71a80b6caf08129be99e4f375b2c61c7264335`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `194` (`2026-12-12T06:07:34+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1198.55 | +19.86% | 14.49% | 1.000 | 244.94 | 1198.55 | 0.00 | 5.14 | 21.75 | 0 | 125 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1190.54 | +19.05% | 13.77% | 1.000 | 861.08 | 1137.44 | 53.10 | 5.18 | 20.99 | 0 | 90 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1185.77 | +18.58% | 13.54% | 1.000 | 856.36 | 1132.94 | 52.83 | 9.38 | 19.85 | 0 | 104 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1162.08 | +16.21% | 13.17% | 0.516 | 894.37 | 1162.08 | 0.00 | 2.26 | 10.35 | 0 | 125 | FALSE |
| 5 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1144.10 | +14.41% | 13.96% | 0.542 | 1828.38 | 991.13 | 152.97 | 3.37 | 11.19 | 0 | 110 | FALSE |
| 6 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1136.05 | +13.61% | 14.20% | 0.510 | 1722.62 | 984.26 | 151.79 | 7.33 | 11.00 | 0 | 139 | FALSE |
| 7 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1129.20 | +12.92% | 11.41% | 0.596 | 1592.90 | 976.43 | 152.77 | 2.57 | 8.99 | 0 | 139 | FALSE |
| 8 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1102.05 | +10.21% | 12.68% | 1.000 | 843.25 | 1048.95 | 53.10 | 2.80 | 18.17 | 0 | 109 | FALSE |
| 9 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1062.08 | +6.21% | 7.45% | 1.000 | 12577.05 | 0.00 | 1062.08 | 4.97 | 5.54 | 0 | 0 | FALSE |
| 10 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1042.13 | +4.21% | 9.52% | 1.000 | 2419.65 | 1042.13 | 0.00 | 15.42 | 7.25 | 0 | 12 | FALSE |
| 11 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1002.02 | +0.20% | 1.19% | 1.000 | 402.32 | 1002.02 | 0.00 | 1.69 | 3.60 | 0 | 64 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 994.32 | -0.57% | 17.13% | 1.000 | 821.05 | 941.22 | 53.10 | 7.78 | 15.56 | 2 | 117 | FALSE |
| 13 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 980.34 | -1.97% | 18.84% | 1.000 | 0.00 | 980.34 | 0.00 | 6.52 | 11.73 | 0 | 0 | FALSE |
| 14 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 979.92 | -2.01% | 18.83% | 1.000 | 383.15 | 979.92 | 0.00 | 8.05 | 14.94 | 0 | 86 | FALSE |
| 15 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 961.67 | -3.83% | 19.17% | 1.000 | 352.95 | 961.67 | 0.00 | 11.84 | 16.10 | 0 | 109 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 954.42 | -4.56% | 19.44% | 1.000 | 360.13 | 954.42 | 0.00 | 14.64 | 14.20 | 0 | 103 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 906.20 | -9.38% | 25.34% | 1.000 | 354.36 | 906.20 | 0.00 | 6.28 | 14.02 | 0 | 92 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 857.50 | -14.25% | 31.67% | 1.000 | 336.00 | 857.50 | 0.00 | 6.14 | 11.27 | 0 | 91 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 829.59 | -17.04% | 26.06% | 1.000 | 323.87 | 829.59 | 0.00 | 4.41 | 10.87 | 0 | 91 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 760.17 | -23.98% | 26.67% | 1.000 | 0.00 | 760.17 | 0.00 | 11.34 | 5.10 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 747.02 | -25.30% | 27.14% | 1.000 | 0.00 | 747.02 | 0.00 | 4.75 | 6.18 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 80 | `2026-12-11T06:07:11Z` | 170 | `4e83919b1efa4549d8dcc526819d5f5ab4031376700a86811d8b072d284d4d47` | 1.201 / 0.347 | [979651](https://mempool.space/block/000000000000000000005be9ced05af5d70bd71cb25cd0b0a7d64033f79f603e) | `000000000000000000005be9ced05af5d70bd71cb25cd0b0a7d64033f79f603e` |
| 81 | `2026-12-11T07:06:55Z` | 171 | `784c331a0dfeace221e064f1441202fec5a46352e98dca9657a4efa5ca0cca8f` | 0.895 / 0.805 | [979660](https://mempool.space/block/000000000000000000019f6cd89dbc30ef8851d67ff77f63e3ae4dc5021d6e2b) | `000000000000000000019f6cd89dbc30ef8851d67ff77f63e3ae4dc5021d6e2b` |
| 82 | `2026-12-11T08:07:22Z` | 172 | `edacd4875a89b60c53b39e44206c968a41a8df6164a760c9df91b3bdd8b7545d` | 3.259 / 0.989 | [979661](https://mempool.space/block/000000000000000000015b62473c08cccf32837466494555e319e164b2b18914) | `000000000000000000015b62473c08cccf32837466494555e319e164b2b18914` |
| 83 | `2026-12-11T09:07:27Z` | 173 | `5cca3756e0407dce89c74a80f6bd9931e4a8c9590a944e556bab6007fbd90015` | 1.94 / 0.525 | [979676](https://mempool.space/block/0000000000000000000140ad6d8f56790e122553169e46fd5e281e2ff98ab2b1) | `0000000000000000000140ad6d8f56790e122553169e46fd5e281e2ff98ab2b1` |
| 84 | `2026-12-11T10:07:25Z` | 174 | `c81d8c87377ce7b1fe34f02c306e588f6d3378e5c42d0e76bb3d5cfeedda653d` | 10.681 / 1.131 | [979680](https://mempool.space/block/0000000000000000000063b7738b9c4150819bd233fb88f2637945a9831862fd) | `0000000000000000000063b7738b9c4150819bd233fb88f2637945a9831862fd` |
| 85 | `2026-12-11T11:07:10Z` | 175 | `845ea14324be3acf38d2596ee92d0fb5230683223a48fb34edb52dbd05a1415e` | 3.858 / 1.375 | [979680](https://mempool.space/block/0000000000000000000063b7738b9c4150819bd233fb88f2637945a9831862fd) | `0000000000000000000063b7738b9c4150819bd233fb88f2637945a9831862fd` |
| 86 | `2026-12-11T12:07:29Z` | 176 | `32001d22973e2f29d4fd9b4575def3384746fb887d7118509b26810468f9d698` | 1.271 / 0.419 | [979684](https://mempool.space/block/0000000000000000000058d46eb25b6f32b51a533aad74f61546e0596154031a) | `0000000000000000000058d46eb25b6f32b51a533aad74f61546e0596154031a` |
| 87 | `2026-12-11T13:06:58Z` | 177 | `f6974693c4d179d4705f2e857aaae8230634462e68965e8aaa6f110e92aef2d1` | 0.815 / 0.878 | [979697](https://mempool.space/block/00000000000000000001b5ff23a070f8af5e167bb90898a0c8a3c93fb3e81b4f) | `00000000000000000001b5ff23a070f8af5e167bb90898a0c8a3c93fb3e81b4f` |
| 88 | `2026-12-11T14:07:07Z` | 178 | `daf32b97e2bb2e4fcb7a4b2f3eff1be0583c86d63ac05e57b291545e649ba48e` | 7.051 / 0.555 | [979697](https://mempool.space/block/00000000000000000001b5ff23a070f8af5e167bb90898a0c8a3c93fb3e81b4f) | `00000000000000000001b5ff23a070f8af5e167bb90898a0c8a3c93fb3e81b4f` |
| 89 | `2026-12-11T15:07:26Z` | 179 | `8f1832244d22eae90b54c286fe7eb4a1f1b218945b13c9ed150cc5ed2a1c8666` | 2.47 / 0.43 | [979697](https://mempool.space/block/00000000000000000001b5ff23a070f8af5e167bb90898a0c8a3c93fb3e81b4f) | `00000000000000000001b5ff23a070f8af5e167bb90898a0c8a3c93fb3e81b4f` |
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
| 104 | `2026-12-12T06:07:39Z` | 194 | `5890a6b3ac7c8dd9d99f2a67c3a04c103590f6b195c5d87e5350a73c4e2878dd` | 1.053 / 4.352 | pending | `stamped_to_ots_calendars_pending_block` |


