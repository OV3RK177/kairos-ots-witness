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
| Seals & Decisions Anchored | `260` Merkle seals (`259` BTC-confirmed), `348` hourly decisions, `16` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=259`) | Merkle `45da22936f09037da14b04baa8e166fb72164a75ce589df273b9f23c97dd33ec` -> BTC Block [980684](https://mempool.space/block/000000000000000000001ae5e288607ab7deba45d7767952b36824eae3626d70) (`000000000000000000001ae5e288607ab7deba45d7767952b36824eae3626d70`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `348` (`2026-12-18T16:07:04+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1230.33 | +23.03% | 14.49% | 1.000 | 441.04 | 1230.33 | 0.00 | 6.90 | 21.76 | 0 | 282 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1223.33 | +22.33% | 13.77% | 1.000 | 1178.54 | 1167.65 | 55.68 | 7.01 | 21.32 | 0 | 212 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1216.18 | +21.62% | 13.54% | 1.000 | 1170.77 | 1160.97 | 55.22 | 13.03 | 20.17 | 0 | 170 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1122.88 | +12.29% | 14.26% | 0.338 | 664.48 | 1122.88 | 0.00 | 3.67 | 11.39 | 0 | 231 | FALSE |
| 5 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1113.68 | +11.37% | 7.45% | 1.000 | 15211.34 | 0.00 | 1113.68 | 8.41 | 11.81 | 0 | 0 | FALSE |
| 6 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1105.33 | +10.53% | 14.92% | 0.366 | 1629.60 | 949.09 | 156.24 | 5.17 | 12.76 | 0 | 181 | FALSE |
| 7 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1100.18 | +10.02% | 12.68% | 1.000 | 1125.52 | 1044.50 | 55.68 | 3.20 | 18.50 | 0 | 279 | FALSE |
| 8 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1097.53 | +9.75% | 15.33% | 0.332 | 1500.83 | 942.91 | 154.62 | 11.33 | 12.45 | 0 | 265 | FALSE |
| 9 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1095.68 | +9.57% | 12.18% | 0.421 | 1484.02 | 940.06 | 155.62 | 4.06 | 10.36 | 0 | 216 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1024.74 | +2.47% | 19.17% | 1.000 | 421.42 | 1024.74 | 0.00 | 18.03 | 16.57 | 0 | 192 | FALSE |
| 11 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1022.06 | +2.21% | 17.13% | 1.000 | 1098.12 | 966.38 | 55.68 | 9.32 | 15.90 | 2 | 298 | FALSE |
| 12 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1021.46 | +2.15% | 18.84% | 1.000 | 0.00 | 1021.46 | 0.00 | 7.64 | 11.66 | 0 | 0 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1015.06 | +1.51% | 18.83% | 1.000 | 441.36 | 1015.06 | 0.00 | 10.39 | 15.38 | 0 | 151 | FALSE |
| 14 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 996.16 | -0.38% | 1.54% | 1.000 | 433.71 | 996.16 | 0.00 | 2.92 | 4.12 | 0 | 131 | FALSE |
| 15 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 992.26 | -0.77% | 12.47% | 1.000 | 3649.65 | 992.26 | 0.00 | 26.19 | 7.92 | 0 | 40 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 986.61 | -1.34% | 19.44% | 1.000 | 408.17 | 986.61 | 0.00 | 18.95 | 14.70 | 0 | 186 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 957.44 | -4.26% | 25.34% | 1.000 | 404.50 | 957.44 | 0.00 | 8.87 | 14.40 | 0 | 181 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 882.37 | -11.76% | 31.67% | 1.000 | 344.36 | 882.37 | 0.00 | 7.90 | 11.68 | 0 | 186 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 853.61 | -14.64% | 26.06% | 1.000 | 331.73 | 853.61 | 0.00 | 6.12 | 11.26 | 0 | 180 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 771.89 | -22.81% | 26.67% | 1.000 | 0.00 | 771.89 | 0.00 | 12.00 | 5.08 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 755.20 | -24.48% | 27.14% | 1.000 | 0.00 | 755.20 | 0.00 | 4.97 | 6.17 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 236 | `2026-12-17T16:07:03Z` | 324 | `859d6c0dd6d8a17149ea669d87d9a5d0932118b555c25d02ad80a2d5151692a8` | 5.207 / 0.115 | [980565](https://mempool.space/block/000000000000000000000357adfdea46506e2ce8f8bc0b0c49055099cf711fca) | `000000000000000000000357adfdea46506e2ce8f8bc0b0c49055099cf711fca` |
| 237 | `2026-12-17T17:07:22Z` | 325 | `a2c57dade484fd875b2c5d999156d340e294f32c39567ec2f5fc2d5f9e3a5855` | 2.337 / 0.716 | [980577](https://mempool.space/block/00000000000000000001e62897b7ce5b168ed1afd3459713eaf6c6c0b08c80b4) | `00000000000000000001e62897b7ce5b168ed1afd3459713eaf6c6c0b08c80b4` |
| 238 | `2026-12-17T18:07:24Z` | 326 | `03f889f04c6f63adf60c0e96116bd9aafa2f008d152b52787c29c70f5070bc77` | 3.146 / 0.346 | [980577](https://mempool.space/block/00000000000000000001e62897b7ce5b168ed1afd3459713eaf6c6c0b08c80b4) | `00000000000000000001e62897b7ce5b168ed1afd3459713eaf6c6c0b08c80b4` |
| 239 | `2026-12-17T19:07:19Z` | 327 | `6cc2147641fccc7a9e7f439b8cb74e0f288422b9636d3cf1c4ca988078159398` | 1.554 / 0.062 | [980577](https://mempool.space/block/00000000000000000001e62897b7ce5b168ed1afd3459713eaf6c6c0b08c80b4) | `00000000000000000001e62897b7ce5b168ed1afd3459713eaf6c6c0b08c80b4` |
| 240 | `2026-12-17T20:07:08Z` | 328 | `16d464a3f14310a7d59e9b1fb056ee1482ba444658a02aabb2ced55778a90c40` | 1.194 / 0.358 | [980581](https://mempool.space/block/000000000000000000010009d219061ae6bbe62983da13101d90981c6843aff1) | `000000000000000000010009d219061ae6bbe62983da13101d90981c6843aff1` |
| 241 | `2026-12-17T21:07:02Z` | 329 | `893ac6c9df07b9c063a684d06d47bd034078940ccb305ca8df57d92ebff8953a` | 1.05 / 0.288 | [980590](https://mempool.space/block/00000000000000000001309c950745043653c199cb85c0acfe0034538deab172) | `00000000000000000001309c950745043653c199cb85c0acfe0034538deab172` |
| 242 | `2026-12-17T22:07:08Z` | 330 | `c3fb357615241a8aba2138c7655c14ab822e8f855bf9b0786ad4b167ee60074e` | 1.426 / 0.047 | [980604](https://mempool.space/block/000000000000000000007c9f7815a9b54624b83fb7538120e417cde605124a1a) | `000000000000000000007c9f7815a9b54624b83fb7538120e417cde605124a1a` |
| 243 | `2026-12-17T23:07:08Z` | 331 | `ba414055b041b95e9b88eadebcfbd22989c998c5d38892f3bca3033aa5a2be83` | 2.884 / 0.466 | [980604](https://mempool.space/block/000000000000000000007c9f7815a9b54624b83fb7538120e417cde605124a1a) | `000000000000000000007c9f7815a9b54624b83fb7538120e417cde605124a1a` |
| 244 | `2026-12-18T00:09:17Z` | 332 | `2865efcf4e07bafa6e36c0f9499fcb37751f1569e3b0bde0bf4180e017d0ca53` | 6.868 / 0.28 | [980615](https://mempool.space/block/000000000000000000005f2224a91ff4e790955da9c1582414e4445bd0e15c69) | `000000000000000000005f2224a91ff4e790955da9c1582414e4445bd0e15c69` |
| 245 | `2026-12-18T01:06:57Z` | 333 | `d7d483cfbe16fa1342c56f8a48cbcc1c05911fcbd0afdee48a97629641aee1c2` | 2.21 / 0.06 | [980615](https://mempool.space/block/000000000000000000005f2224a91ff4e790955da9c1582414e4445bd0e15c69) | `000000000000000000005f2224a91ff4e790955da9c1582414e4445bd0e15c69` |
| 246 | `2026-12-18T02:07:19Z` | 334 | `4a006fb79ea8632fe85363592eaa29e4202bb37d9601bc9d93e2f5a96defdc14` | 3.041 / 0.231 | [980615](https://mempool.space/block/000000000000000000005f2224a91ff4e790955da9c1582414e4445bd0e15c69) | `000000000000000000005f2224a91ff4e790955da9c1582414e4445bd0e15c69` |
| 247 | `2026-12-18T03:07:18Z` | 335 | `b7b6aa8c5cb8393054a81174a33ffd87be82bd25435b2b985d93155ae80ef912` | 1.931 / 0.652 | [980623](https://mempool.space/block/000000000000000000019c0c07a795cda536880feb2fc49525ca6e99dc9105ee) | `000000000000000000019c0c07a795cda536880feb2fc49525ca6e99dc9105ee` |
| 248 | `2026-12-18T04:07:15Z` | 336 | `9670a3ada5d0810f437136e7abe1355c7f1f566dc77f36db4ddf4cffb24397e3` | 1.776 / 0.119 | [980627](https://mempool.space/block/00000000000000000002111838fdd8c26f264913bb0a8cd17ad65853fc7ca5ab) | `00000000000000000002111838fdd8c26f264913bb0a8cd17ad65853fc7ca5ab` |
| 249 | `2026-12-18T05:06:47Z` | 337 | `f6b63fdc2969ef7f7c91dd19238fe758f14e848515166c187cc1a749ecf6363f` | 0.679 / 0.047 | [980638](https://mempool.space/block/00000000000000000001d558a220012e3f6aa34d20a90a6b154a040f7ec42e6a) | `00000000000000000001d558a220012e3f6aa34d20a90a6b154a040f7ec42e6a` |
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
| 260 | `2026-12-18T16:07:09Z` | 348 | `b4af3819f70f0e595a10b4b1be8a36b1ce7af9e68e49cb6181354c8b7b4b0bff` | 1.122 / 0.278 | pending | `stamped_to_ots_calendars_pending_block` |


