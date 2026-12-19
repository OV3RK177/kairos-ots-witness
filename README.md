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
| Seals & Decisions Anchored | `274` Merkle seals (`274` BTC-confirmed), `362` hourly decisions, `16` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=274`) | Merkle `cb791d3bab00bd700a36d8146d838128495528d3353f04c479899a570d529a43` -> BTC Block [980757](https://mempool.space/block/00000000000000000001322e47a1f7110b59e193470f71d96bee1cb8364ca528) (`00000000000000000001322e47a1f7110b59e193470f71d96bee1cb8364ca528`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `362` (`2026-12-19T06:06:57+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1232.60 | +23.26% | 14.49% | 1.000 | 329.38 | 1232.60 | 0.00 | 6.96 | 21.76 | 0 | 285 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1225.63 | +22.56% | 13.77% | 1.000 | 1073.19 | 1169.80 | 55.84 | 7.07 | 21.32 | 0 | 216 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1218.38 | +21.84% | 13.54% | 1.000 | 1065.32 | 1163.01 | 55.37 | 13.15 | 20.17 | 0 | 173 | FALSE |
| 4 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1116.75 | +11.67% | 7.45% | 1.000 | 15211.34 | 0.00 | 1116.75 | 8.41 | 11.81 | 0 | 0 | FALSE |
| 5 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1105.09 | +10.51% | 15.13% | 0.217 | 414.79 | 1105.09 | 0.00 | 3.79 | 11.43 | 0 | 248 | FALSE |
| 6 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1102.56 | +10.26% | 12.68% | 1.000 | 1040.30 | 1046.72 | 55.84 | 3.25 | 18.51 | 0 | 282 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1085.61 | +8.56% | 15.74% | 0.246 | 1373.62 | 929.19 | 156.42 | 5.31 | 12.81 | 0 | 195 | FALSE |
| 8 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1079.46 | +7.95% | 16.12% | 0.222 | 1266.57 | 924.68 | 154.79 | 11.64 | 12.49 | 0 | 287 | FALSE |
| 9 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1077.22 | +7.72% | 12.98% | 0.292 | 1260.60 | 921.44 | 155.78 | 4.19 | 10.41 | 0 | 231 | FALSE |
| 10 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1028.62 | +2.86% | 12.47% | 1.000 | 2701.01 | 1028.62 | 0.00 | 27.71 | 8.06 | 0 | 51 | FALSE |
| 11 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1024.28 | +2.43% | 17.13% | 1.000 | 1020.15 | 968.44 | 55.84 | 9.37 | 15.90 | 2 | 302 | FALSE |
| 12 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1023.08 | +2.31% | 19.17% | 1.000 | 365.02 | 1023.08 | 0.00 | 18.34 | 16.59 | 0 | 202 | FALSE |
| 13 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1021.46 | +2.15% | 18.84% | 1.000 | 0.00 | 1021.46 | 0.00 | 7.64 | 11.66 | 0 | 0 | FALSE |
| 14 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1013.68 | +1.37% | 18.83% | 1.000 | 362.74 | 1013.68 | 0.00 | 10.55 | 15.40 | 0 | 161 | FALSE |
| 15 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 994.79 | -0.52% | 1.54% | 1.000 | 356.86 | 994.79 | 0.00 | 3.07 | 4.13 | 0 | 141 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 984.95 | -1.50% | 19.44% | 1.000 | 352.03 | 984.95 | 0.00 | 19.26 | 14.71 | 0 | 196 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 955.96 | -4.40% | 25.34% | 1.000 | 343.97 | 955.96 | 0.00 | 9.01 | 14.42 | 0 | 192 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 880.56 | -11.94% | 31.67% | 1.000 | 298.22 | 880.56 | 0.00 | 8.02 | 11.69 | 0 | 200 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 851.89 | -14.81% | 26.06% | 1.000 | 288.40 | 851.89 | 0.00 | 6.23 | 11.27 | 0 | 192 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 771.89 | -22.81% | 26.67% | 1.000 | 0.00 | 771.89 | 0.00 | 12.00 | 5.08 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 755.20 | -24.48% | 27.14% | 1.000 | 0.00 | 755.20 | 0.00 | 4.97 | 6.17 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 250 | `2026-12-18T06:07:20Z` | 338 | `0535c60f8c218cf2c6288a90b2ea882592442277dab045531f023034b0b021b8` | 0.767 / 0.06 | [980638](https://mempool.space/block/00000000000000000001d558a220012e3f6aa34d20a90a6b154a040f7ec42e6a) | `00000000000000000001d558a220012e3f6aa34d20a90a6b154a040f7ec42e6a` |
| 251 | `2026-12-18T07:07:13Z` | 339 | `80d365035626397043a394783ba55406fa19d207c0f31eb69994df82026b776c` | 0.302 / 0.59 | [980645](https://mempool.space/block/0000000000000000000173edbd55cd1c6aa7b2e002fae57a22262c0df77198ea) | `0000000000000000000173edbd55cd1c6aa7b2e002fae57a22262c0df77198ea` |
| 252 | `2026-12-18T08:06:56Z` | 340 | `e9d26a43fb49fbbd8a79107c13033eb131517f5e42a933b9d61f1fcbbb0e2af8` | 1.447 / 0.239 | [980645](https://mempool.space/block/0000000000000000000173edbd55cd1c6aa7b2e002fae57a22262c0df77198ea) | `0000000000000000000173edbd55cd1c6aa7b2e002fae57a22262c0df77198ea` |
| 253 | `2026-12-18T09:19:56Z` | 341 | `f775d6c289a5b148aea70a3701edbd32a6aaca6106639bd8cb32e8131196a728` | 0.273 / 0.173 | [980656](https://mempool.space/block/00000000000000000000aa273aa7339b99d2e96a7cd655bd6227738b511437da) | `00000000000000000000aa273aa7339b99d2e96a7cd655bd6227738b511437da` |
| 254 | `2026-12-18T10:06:56Z` | 342 | `b19de2471cf994167fabfab34ff9fb25d7fef520fed583d3bd436f863a3b2e93` | 1.763 / 0.327 | [980667](https://mempool.space/block/0000000000000000000191b5bcf5996026d8ceab84250d3e7f3eb3bba02ce27c) | `0000000000000000000191b5bcf5996026d8ceab84250d3e7f3eb3bba02ce27c` |
| 255 | `2026-12-18T11:10:36Z` | 343 | `c5b96acf7c0171ce7a9dafbd807e246f41841a0805d9dd1ce160cd70d23cf58e` | 4.866 / 0.233 | [980667](https://mempool.space/block/0000000000000000000191b5bcf5996026d8ceab84250d3e7f3eb3bba02ce27c) | `0000000000000000000191b5bcf5996026d8ceab84250d3e7f3eb3bba02ce27c` |
| 256 | `2026-12-18T12:07:16Z` | 344 | `04786e2d1f4ad47576c407ed755d4ad70752549545241596198f16d90a0f417a` | 3.394 / 0.138 | [980672](https://mempool.space/block/0000000000000000000018306ecd9f135686bc7bcfed0d1254d176c8ab59fd6a) | `0000000000000000000018306ecd9f135686bc7bcfed0d1254d176c8ab59fd6a` |
| 257 | `2026-12-18T13:07:11Z` | 345 | `bbf3e012ebe3e5c02c780702a07e3183bb50d9e3b959af8a16f547410894fb60` | 1.57 / 0.299 | [980676](https://mempool.space/block/00000000000000000000b1000d33a240351939b487b4983fdcab3eeb66c230b1) | `00000000000000000000b1000d33a240351939b487b4983fdcab3eeb66c230b1` |
| 258 | `2026-12-18T14:06:55Z` | 346 | `c83bc4e710237379bf03739c51c1f69f50bcb78ffaa6bb624bc9ff9a77072cae` | 2.138 / 0.269 | [980676](https://mempool.space/block/00000000000000000000b1000d33a240351939b487b4983fdcab3eeb66c230b1) | `00000000000000000000b1000d33a240351939b487b4983fdcab3eeb66c230b1` |
| 259 | `2026-12-18T15:06:48Z` | 347 | `45da22936f09037da14b04baa8e166fb72164a75ce589df273b9f23c97dd33ec` | 2.161 / 0.402 | [980684](https://mempool.space/block/000000000000000000001ae5e288607ab7deba45d7767952b36824eae3626d70) | `000000000000000000001ae5e288607ab7deba45d7767952b36824eae3626d70` |
| 260 | `2026-12-18T16:07:09Z` | 348 | `b4af3819f70f0e595a10b4b1be8a36b1ce7af9e68e49cb6181354c8b7b4b0bff` | 1.122 / 0.278 | [980689](https://mempool.space/block/00000000000000000000d75bee944dd7433f9028898a00c899b0a24ec648e1f1) | `00000000000000000000d75bee944dd7433f9028898a00c899b0a24ec648e1f1` |
| 261 | `2026-12-18T17:06:56Z` | 349 | `98e980512bcc4e5ffb2cd0815e606d3ae042a4ae425a1892d36c98a6ace21182` | 2.402 / 0.12 | [980696](https://mempool.space/block/00000000000000000001cc2ef1a416fc87dbdbbb130667b802a9467ff4429f13) | `00000000000000000001cc2ef1a416fc87dbdbbb130667b802a9467ff4429f13` |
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


