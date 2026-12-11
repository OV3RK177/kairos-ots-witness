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
| Seals & Decisions Anchored | `80` Merkle seals (`79` BTC-confirmed), `170` hourly decisions, `14` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=79`) | Merkle `7a531137a6107b3cb1962ecd4e66a35c084fd5bf013f19d7374e8a9cc19790ad` -> BTC Block [979647](https://mempool.space/block/000000000000000000008decb15fa565d8018c2cd00ab6ab178a866e6c0091a0) (`000000000000000000008decb15fa565d8018c2cd00ab6ab178a866e6c0091a0`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `170` (`2026-12-11T06:07:06+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1198.21 | +19.82% | 14.49% | 1.000 | 0.38 | 1198.21 | 0.00 | 5.11 | 21.72 | 0 | 98 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1190.73 | +19.07% | 13.77% | 1.000 | 629.26 | 1137.12 | 53.62 | 5.14 | 20.96 | 0 | 69 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1186.03 | +18.60% | 13.54% | 1.000 | 627.14 | 1132.68 | 53.34 | 9.31 | 19.82 | 0 | 82 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1166.25 | +16.63% | 13.17% | 0.520 | 894.40 | 1166.25 | 0.00 | 2.17 | 10.03 | 0 | 110 | FALSE |
| 5 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1149.03 | +14.90% | 13.96% | 0.551 | 1841.44 | 995.35 | 153.67 | 3.28 | 10.81 | 0 | 98 | FALSE |
| 6 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1141.62 | +14.16% | 14.20% | 0.522 | 1738.19 | 989.15 | 152.47 | 7.12 | 10.70 | 0 | 122 | FALSE |
| 7 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1134.15 | +13.41% | 11.41% | 0.606 | 1604.95 | 980.77 | 153.38 | 2.49 | 8.71 | 0 | 123 | FALSE |
| 8 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1102.28 | +10.23% | 12.68% | 1.000 | 629.10 | 1048.66 | 53.62 | 2.77 | 18.14 | 0 | 86 | FALSE |
| 9 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1072.39 | +7.24% | 4.99% | 1.000 | 12577.05 | 0.00 | 1072.39 | 4.97 | 5.54 | 0 | 0 | FALSE |
| 10 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1058.46 | +5.85% | 9.52% | 1.000 | 3001.14 | 1058.46 | 0.00 | 14.20 | 5.58 | 0 | 7 | FALSE |
| 11 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1001.05 | +0.10% | 1.19% | 1.000 | 410.37 | 1001.05 | 0.00 | 1.53 | 3.29 | 0 | 56 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 994.59 | -0.54% | 17.13% | 1.000 | 629.08 | 940.97 | 53.62 | 7.75 | 15.54 | 2 | 93 | FALSE |
| 13 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 980.34 | -1.97% | 18.84% | 1.000 | 0.00 | 980.34 | 0.00 | 6.52 | 11.73 | 0 | 0 | FALSE |
| 14 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 978.81 | -2.12% | 18.83% | 1.000 | 400.47 | 978.81 | 0.00 | 7.91 | 14.63 | 0 | 76 | FALSE |
| 15 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 961.41 | -3.86% | 19.17% | 1.000 | 347.39 | 961.41 | 0.00 | 11.55 | 15.81 | 0 | 96 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 954.36 | -4.56% | 19.44% | 1.000 | 316.05 | 954.36 | 0.00 | 14.36 | 13.92 | 0 | 93 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 905.59 | -9.44% | 25.34% | 1.000 | 343.70 | 905.59 | 0.00 | 6.14 | 13.74 | 0 | 82 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 856.92 | -14.31% | 31.67% | 1.000 | 326.36 | 856.92 | 0.00 | 6.01 | 11.01 | 0 | 82 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 829.06 | -17.09% | 26.06% | 1.000 | 316.09 | 829.06 | 0.00 | 4.28 | 10.61 | 0 | 82 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 760.17 | -23.98% | 26.67% | 1.000 | 0.00 | 760.17 | 0.00 | 11.34 | 5.10 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 747.02 | -25.30% | 27.14% | 1.000 | 0.00 | 747.02 | 0.00 | 4.75 | 6.18 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 56 | `2026-12-10T06:07:16Z` | 146 | `490bcd5fdc384356a561fcfaebf83f50eff918e8d3ab02e53318a38f6af4e468` | 3.225 / 1.079 | [979521](https://mempool.space/block/00000000000000000000cfacf267e45ea7c28995ee5104aaab19f6205c67bbee) | `00000000000000000000cfacf267e45ea7c28995ee5104aaab19f6205c67bbee` |
| 57 | `2026-12-10T07:06:55Z` | 147 | `af8cd23b6c54d3b8d6133f4fe08021831e96cb9f0e8c854da824fa543e7a689b` | 1.405 / 0.965 | [979521](https://mempool.space/block/00000000000000000000cfacf267e45ea7c28995ee5104aaab19f6205c67bbee) | `00000000000000000000cfacf267e45ea7c28995ee5104aaab19f6205c67bbee` |
| 58 | `2026-12-10T08:07:18Z` | 148 | `80e29603344922b21d01a9046c95dee362971411c58ae373ef85b3de740f07cf` | 6.067 / 1.427 | [979525](https://mempool.space/block/000000000000000000009d8dfea8dd140b5018a9247042a90d6d090e19d27e51) | `000000000000000000009d8dfea8dd140b5018a9247042a90d6d090e19d27e51` |
| 59 | `2026-12-10T09:06:54Z` | 149 | `d80467bbe1d90805ae954afce2c2f4927f57ca244f02e692eed4a2cfd2e7b977` | 2.327 / 0.525 | [979531](https://mempool.space/block/000000000000000000007b70772ffb63091b4d8e30391f11f70d7cf0e5641dfa) | `000000000000000000007b70772ffb63091b4d8e30391f11f70d7cf0e5641dfa` |
| 60 | `2026-12-10T10:07:11Z` | 150 | `b6a0e3099e3c1136c894037c9a2a9c70888596677aff55c8438636e47747798e` | 3.191 / 0.804 | [979531](https://mempool.space/block/000000000000000000007b70772ffb63091b4d8e30391f11f70d7cf0e5641dfa) | `000000000000000000007b70772ffb63091b4d8e30391f11f70d7cf0e5641dfa` |
| 61 | `2026-12-10T11:06:53Z` | 151 | `81f787e4180a46902affd12bf34ac2507ead8ebab8e6ef94c04d9dcb509b4e20` | 1.6 / 1.553 | [979539](https://mempool.space/block/00000000000000000000f505d5882cbda765b7f00ac9e1801501b9541f93fc99) | `00000000000000000000f505d5882cbda765b7f00ac9e1801501b9541f93fc99` |
| 62 | `2026-12-10T12:07:09Z` | 152 | `78257efea61a6640c4325908d75a8280e2066c9020e5072217b31426814a1d9b` | 1.345 / 1.013 | [979545](https://mempool.space/block/00000000000000000001a9a30ec9db698ada647f1b0cbc2c2172efa2b79d0970) | `00000000000000000001a9a30ec9db698ada647f1b0cbc2c2172efa2b79d0970` |
| 63 | `2026-12-10T13:07:49Z` | 153 | `a7e435171285a5d89a92b43f7cf883ace2fac54b4eb90bf3b496a9d9be537e63` | 1.687 / 0.582 | [979550](https://mempool.space/block/0000000000000000000109eb76c0f126945bce36aee2a42a25f659100486d630) | `0000000000000000000109eb76c0f126945bce36aee2a42a25f659100486d630` |
| 64 | `2026-12-10T14:07:15Z` | 154 | `2c6e5012b072e8f76c0bbd6f7a036d09808caf0b7095ae4b1b31e45c75134db4` | 6.984 / 0.987 | [979557](https://mempool.space/block/0000000000000000000065bef5bfaa567a20a0ca553d3f220977af64d4036059) | `0000000000000000000065bef5bfaa567a20a0ca553d3f220977af64d4036059` |
| 65 | `2026-12-10T15:08:16Z` | 155 | `32f10741b49b68e30deafd01f2f416818734b45f4059153366115a2b5b51663c` | 6.876 / 1.714 | [979569](https://mempool.space/block/00000000000000000001b880c052b44de442c08c9fbe384dcfca59837bcb9d9b) | `00000000000000000001b880c052b44de442c08c9fbe384dcfca59837bcb9d9b` |
| 66 | `2026-12-10T16:07:46Z` | 156 | `eec95b3acd2caaa15fdbc7c95dc942ef3e6b0e116342d5776d9a62c249aac179` | 3.72 / 2.595 | [979579](https://mempool.space/block/000000000000000000001d170ec4a55e4d302f69dd7c131d34edf8811a5c35d3) | `000000000000000000001d170ec4a55e4d302f69dd7c131d34edf8811a5c35d3` |
| 67 | `2026-12-10T17:07:19Z` | 157 | `10563a4324cc4220432d5ee9eae80e8c3b04d1375b7e1147b9d589ee728a63c0` | 2.004 / 0.463 | [979579](https://mempool.space/block/000000000000000000001d170ec4a55e4d302f69dd7c131d34edf8811a5c35d3) | `000000000000000000001d170ec4a55e4d302f69dd7c131d34edf8811a5c35d3` |
| 68 | `2026-12-10T18:07:25Z` | 158 | `b3dc41b8afc4d5a1d4c28bc7ca55ab47e5939b90d3a3dd2fff864980b1be884b` | 7.91 / 0.405 | [979583](https://mempool.space/block/000000000000000000019b4a98e3eccf91fd83a3f05011bb095c368cc9f27254) | `000000000000000000019b4a98e3eccf91fd83a3f05011bb095c368cc9f27254` |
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
| 80 | `2026-12-11T06:07:11Z` | 170 | `4e83919b1efa4549d8dcc526819d5f5ab4031376700a86811d8b072d284d4d47` | 1.201 / 0.347 | pending | `stamped_to_ots_calendars_pending_block` |


