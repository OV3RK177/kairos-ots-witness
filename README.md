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
| Seals & Decisions Anchored | `93` Merkle seals (`91` BTC-confirmed), `183` hourly decisions, `14` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=91`) | Merkle `f697559530af0796c7ae537494ac545acf4246d2b4e6623b2bf67ee36af259e7` -> BTC Block [979708](https://mempool.space/block/0000000000000000000032473eae326fd38849e0c286a90cc7d0ce158aeb2792) (`0000000000000000000032473eae326fd38849e0c286a90cc7d0ce158aeb2792`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `183` (`2026-12-11T19:07:16+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1198.22 | +19.82% | 14.49% | 1.000 | 0.38 | 1198.22 | 0.00 | 5.11 | 21.72 | 0 | 113 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1190.06 | +19.01% | 13.77% | 1.000 | 629.26 | 1137.11 | 52.94 | 5.14 | 20.96 | 0 | 78 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1185.36 | +18.54% | 13.54% | 1.000 | 627.14 | 1132.69 | 52.67 | 9.31 | 19.82 | 0 | 94 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1170.20 | +17.02% | 13.17% | 0.520 | 899.36 | 1170.20 | 0.00 | 2.17 | 10.24 | 0 | 110 | FALSE |
| 5 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1152.88 | +15.29% | 13.96% | 0.551 | 1847.35 | 1000.14 | 152.75 | 3.28 | 11.07 | 0 | 98 | FALSE |
| 6 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1144.49 | +14.45% | 14.20% | 0.522 | 1743.14 | 992.90 | 151.58 | 7.12 | 10.90 | 0 | 122 | FALSE |
| 7 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1136.89 | +13.69% | 11.41% | 0.606 | 1609.55 | 984.32 | 152.57 | 2.49 | 8.90 | 0 | 123 | FALSE |
| 8 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1101.61 | +10.16% | 12.68% | 1.000 | 629.11 | 1048.67 | 52.94 | 2.77 | 18.14 | 0 | 98 | FALSE |
| 9 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1096.55 | +9.66% | 9.52% | 1.000 | 3061.76 | 1096.55 | 0.00 | 14.20 | 6.79 | 0 | 7 | FALSE |
| 10 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1058.87 | +5.89% | 7.45% | 1.000 | 12577.05 | 0.00 | 1058.87 | 4.97 | 5.54 | 0 | 0 | FALSE |
| 11 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1006.95 | +0.70% | 1.19% | 1.000 | 415.52 | 1006.95 | 0.00 | 1.53 | 3.49 | 0 | 56 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 993.90 | -0.61% | 17.13% | 1.000 | 629.09 | 940.96 | 52.94 | 7.75 | 15.54 | 2 | 105 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 984.63 | -1.54% | 18.83% | 1.000 | 405.50 | 984.63 | 0.00 | 7.91 | 14.83 | 0 | 76 | FALSE |
| 14 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 980.34 | -1.97% | 18.84% | 1.000 | 0.00 | 980.34 | 0.00 | 6.52 | 11.73 | 0 | 0 | FALSE |
| 15 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 966.64 | -3.34% | 19.17% | 1.000 | 351.76 | 966.64 | 0.00 | 11.55 | 15.99 | 0 | 96 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 959.23 | -4.08% | 19.44% | 1.000 | 320.08 | 959.23 | 0.00 | 14.36 | 14.09 | 0 | 93 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 910.38 | -8.96% | 25.34% | 1.000 | 347.76 | 910.38 | 0.00 | 6.14 | 13.92 | 0 | 82 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 861.44 | -13.86% | 31.67% | 1.000 | 330.21 | 861.44 | 0.00 | 6.01 | 11.18 | 0 | 82 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 833.41 | -16.66% | 26.06% | 1.000 | 319.81 | 833.41 | 0.00 | 4.28 | 10.78 | 0 | 82 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 760.17 | -23.98% | 26.67% | 1.000 | 0.00 | 760.17 | 0.00 | 11.34 | 5.10 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 747.02 | -25.30% | 27.14% | 1.000 | 0.00 | 747.02 | 0.00 | 4.75 | 6.18 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 69 | `2026-12-10T19:07:21Z` | 159 | `7adf49395bd73251cdf8b43473910bc9f9189de643094aff521e4854c28ba6a1` | 0.983 / 0.578 | [979591](https://mempool.space/block/00000000000000000000fb83e437412377c95310ccce4e1df5a1ecea2b561e59) | `00000000000000000000fb83e437412377c95310ccce4e1df5a1ecea2b561e59` |
| 70 | `2026-12-10T20:07:09Z` | 160 | `00a8d8003d2e8e8b9b9d25eeed260f1e946c38ac5521d53c1f416b3d22c06cda` | 3.571 / 0.215 | [979600](https://mempool.space/block/00000000000000000000110fabfd1bb0ac2bf0e9933bc2b054a425f13670a3fc) | `00000000000000000000110fabfd1bb0ac2bf0e9933bc2b054a425f13670a3fc` |
| 71 | `2026-12-10T21:07:13Z` | 161 | `9a705a3b65ba17cf8ead913046db6af42e84a9c69b087f49bfe9b23026d67f0b` | 4.936 / 0.462 | [979608](https://mempool.space/block/000000000000000000019caa70efc7ad335ef243e774924d23308892f7f65f27) | `000000000000000000019caa70efc7ad335ef243e774924d23308892f7f65f27` |
| 72 | `2026-12-10T22:07:09Z` | 162 | `8b88a91962ea2c38f5332e8050dbe96d31388af6869d12286be723dc76f0c6f5` | 2.929 / 0.06 | [979608](https://mempool.space/block/000000000000000000019caa70efc7ad335ef243e774924d23308892f7f65f27) | `000000000000000000019caa70efc7ad335ef243e774924d23308892f7f65f27` |
| 73 | `2026-12-10T23:06:57Z` | 163 | `52ae61b3a9e3fe672aa2fed9f19c7e886e2ae86807d19dcc66fbcb0cab641db5` | 2.225 / 0.809 | [979614](https://mempool.space/block/0000000000000000000115b15b724db400f8c19772e8ee6b8ba4e739fcd164f3) | `0000000000000000000115b15b724db400f8c19772e8ee6b8ba4e739fcd164f3` |
| 74 | `2026-12-11T00:09:25Z` | 164 | `8d1a02500b36f4a0e821e43199eb5933cf84be39842cdb9dc6e4a7c09354bbe4` | 3.191 / 0.371 | [979624](https://mempool.space/block/00000000000000000000a7b36c1584d5165df1808c4056365534f6b327065e3e) | `00000000000000000000a7b36c1584d5165df1808c4056365534f6b327065e3e` |
| 75 | `2026-12-11T01:07:28Z` | 165 | `6e2c7a21d1eccff57cf0820d5f18d9b6e1dd6deeb0735905bcf8061cf96fa1bd` | 1.831 / 0.371 | [979624](https://mempool.space/block/00000000000000000000a7b36c1584d5165df1808c4056365534f6b327065e3e) | `00000000000000000000a7b36c1584d5165df1808c4056365534f6b327065e3e` |
| 76 | `2026-12-11T02:07:13Z` | 166 | `4a4eb74effd17eac1ecda9f8587faa1c397a18d24ad8a74070a4782ba85fd1df` | 5.913 / 1.067 | [979630](https://mempool.space/block/0000000000000000000079f8f426a841392b8047d92750b2dc46bed151c71853) | `0000000000000000000079f8f426a841392b8047d92750b2dc46bed151c71853` |
| 77 | `2026-12-11T03:07:19Z` | 167 | `2829dec80f683cc2e272cc68e91a5f0a91701a361a0a2ea2b5782c484c34c2ff` | 7.535 / 0.217 | [979636](https://mempool.space/block/000000000000000000011cd7ada136129bb4f7f36d0ee354fe64ac645663e1d8) | `000000000000000000011cd7ada136129bb4f7f36d0ee354fe64ac645663e1d8` |
| 78 | `2026-12-11T04:06:59Z` | 168 | `3e602a66113ccca83e528a0693eff5e4e07fb74ad3ae660ca6488483c324b45b` | 7.488 / 0.289 | [979643](https://mempool.space/block/0000000000000000000073853079338460ffde47b91dd282a86df65d9ba528b1) | `0000000000000000000073853079338460ffde47b91dd282a86df65d9ba528b1` |
| 79 | `2026-12-11T05:07:27Z` | 169 | `7a531137a6107b3cb1962ecd4e66a35c084fd5bf013f19d7374e8a9cc19790ad` | 1.999 / 0.464 | [979647](https://mempool.space/block/000000000000000000008decb15fa565d8018c2cd00ab6ab178a866e6c0091a0) | `000000000000000000008decb15fa565d8018c2cd00ab6ab178a866e6c0091a0` |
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
| 92 | `2026-12-11T18:06:59Z` | 182 | `58723053c5954a872af36b1d875e2d6ed37157d0516662565a5bd9145983dead` | 5.292 / 0.186 | pending | `stamped_to_ots_calendars_pending_block` |
| 93 | `2026-12-11T19:07:21Z` | 183 | `394671f349b4a0a3cd24d536f710fb3f96e7a0b30c0c8a0d2d38dbf29c5a8df8` | 5.027 / 0.06 | pending | `stamped_to_ots_calendars_pending_block` |


