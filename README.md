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
| Seals & Decisions Anchored | `248` Merkle seals (`247` BTC-confirmed), `336` hourly decisions, `16` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=247`) | Merkle `b7b6aa8c5cb8393054a81174a33ffd87be82bd25435b2b985d93155ae80ef912` -> BTC Block [980623](https://mempool.space/block/000000000000000000019c0c07a795cda536880feb2fc49525ca6e99dc9105ee) (`000000000000000000019c0c07a795cda536880feb2fc49525ca6e99dc9105ee`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `336` (`2026-12-18T04:07:12+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1232.00 | +23.20% | 14.49% | 1.000 | 436.66 | 1232.00 | 0.00 | 6.90 | 21.78 | 0 | 282 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1223.21 | +22.32% | 13.77% | 1.000 | 1174.39 | 1169.24 | 53.97 | 7.01 | 21.34 | 0 | 212 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1216.07 | +21.61% | 13.54% | 1.000 | 1166.64 | 1162.55 | 53.52 | 13.03 | 20.19 | 0 | 170 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1129.60 | +12.96% | 14.26% | 0.338 | 657.86 | 1129.60 | 0.00 | 3.67 | 11.33 | 0 | 231 | FALSE |
| 5 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1110.66 | +11.07% | 14.92% | 0.366 | 1622.32 | 956.45 | 154.21 | 5.17 | 12.70 | 0 | 181 | FALSE |
| 6 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1102.27 | +10.23% | 15.33% | 0.332 | 1494.28 | 949.55 | 152.71 | 11.33 | 12.39 | 0 | 265 | FALSE |
| 7 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1100.74 | +10.07% | 12.18% | 0.421 | 1477.32 | 946.94 | 153.79 | 4.06 | 10.30 | 0 | 216 | FALSE |
| 8 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1099.72 | +9.97% | 12.68% | 1.000 | 1121.63 | 1045.75 | 53.97 | 3.20 | 18.52 | 0 | 279 | FALSE |
| 9 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1079.36 | +7.94% | 7.45% | 1.000 | 15211.34 | 0.00 | 1079.36 | 8.41 | 11.81 | 0 | 0 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1025.78 | +2.58% | 19.17% | 1.000 | 418.52 | 1025.78 | 0.00 | 18.03 | 16.57 | 0 | 192 | FALSE |
| 11 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1021.50 | +2.15% | 17.13% | 1.000 | 1094.52 | 967.53 | 53.97 | 9.32 | 15.91 | 2 | 298 | FALSE |
| 12 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1021.46 | +2.15% | 18.84% | 1.000 | 0.00 | 1021.46 | 0.00 | 7.64 | 11.66 | 0 | 0 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1015.61 | +1.56% | 18.83% | 1.000 | 438.73 | 1015.61 | 0.00 | 10.39 | 15.38 | 0 | 151 | FALSE |
| 14 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 996.72 | -0.33% | 1.54% | 1.000 | 431.14 | 996.72 | 0.00 | 2.92 | 4.12 | 0 | 131 | FALSE |
| 15 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 995.96 | -0.40% | 11.98% | 1.000 | 3615.63 | 995.96 | 0.00 | 26.19 | 8.10 | 0 | 40 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 987.61 | -1.24% | 19.44% | 1.000 | 405.40 | 987.61 | 0.00 | 18.95 | 14.70 | 0 | 186 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 958.01 | -4.20% | 25.34% | 1.000 | 402.17 | 958.01 | 0.00 | 8.87 | 14.40 | 0 | 181 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 882.92 | -11.71% | 31.67% | 1.000 | 342.53 | 882.92 | 0.00 | 7.90 | 11.68 | 0 | 186 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 854.13 | -14.59% | 26.06% | 1.000 | 329.97 | 854.13 | 0.00 | 6.12 | 11.26 | 0 | 180 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 771.89 | -22.81% | 26.67% | 1.000 | 0.00 | 771.89 | 0.00 | 12.00 | 5.08 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 755.20 | -24.48% | 27.14% | 1.000 | 0.00 | 755.20 | 0.00 | 4.97 | 6.17 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 224 | `2026-12-17T05:06:56Z` | 313 | `561fdf7d0f5f20e0e9fa92c79aec1da75ce48722dbbd1b4c9936c0ef558140a6` | 1.229 / 0.093 | [980521](https://mempool.space/block/000000000000000000010398f02d0bdedd744647c5ed02590ec650b1f06adf9b) | `000000000000000000010398f02d0bdedd744647c5ed02590ec650b1f06adf9b` |
| 225 | `2026-12-17T06:07:22Z` | 314 | `a6a76fc21ebd6364efd492f6ee2dea97837242fb37769114b24f5f6d18a8a77c` | 1.047 / 0.107 | [980523](https://mempool.space/block/00000000000000000001043c73ac5a46c0b1577eddce5ac3d1a3a8eae0592fda) | `00000000000000000001043c73ac5a46c0b1577eddce5ac3d1a3a8eae0592fda` |
| 226 | `2026-12-17T07:06:58Z` | 315 | `3ac65f3a898cf06698917fd26694f8d994cb45d8d478c506ea8352edc9796f3c` | 0.826 / 0.483 | [980530](https://mempool.space/block/00000000000000000000e52948d5c940c00d5e9e78e7466c45d94f5b79f27c77) | `00000000000000000000e52948d5c940c00d5e9e78e7466c45d94f5b79f27c77` |
| 227 | `2026-12-17T08:07:20Z` | 316 | `c266955a8d1a5107302b6217f14558666f510f9da25cf5231fefbbe8de9c7c38` | 1.727 / 0.458 | [980530](https://mempool.space/block/00000000000000000000e52948d5c940c00d5e9e78e7466c45d94f5b79f27c77) | `00000000000000000000e52948d5c940c00d5e9e78e7466c45d94f5b79f27c77` |
| 228 | `2026-12-17T09:07:13Z` | 317 | `3a37ceed61580bedd6d92f251eaf0dbf0d1e18675f142ede1cbd3560e837fd79` | 2.323 / 0.28 | [980534](https://mempool.space/block/00000000000000000001d728cfcd2cef77179c705ce651485666fbfc16348dce) | `00000000000000000001d728cfcd2cef77179c705ce651485666fbfc16348dce` |
| 229 | `2026-12-17T10:07:13Z` | 318 | `e88aa2a0ae0105d69fddeb62f8bd5a3be3d9c267195182b4371eca420ebcd172` | 0.684 / 0.358 | [980546](https://mempool.space/block/00000000000000000000eb9153f20231442663e32fe5ac1434baed83c3a5ff6b) | `00000000000000000000eb9153f20231442663e32fe5ac1434baed83c3a5ff6b` |
| 230 | `2026-12-17T10:32:32Z` | 318 | `20c6211f03c805e71b7b31c3283bf5d799b07627e23c8f82aaeb34fbff847670` | 67.437 / 4.159 | [980546](https://mempool.space/block/00000000000000000000eb9153f20231442663e32fe5ac1434baed83c3a5ff6b) | `00000000000000000000eb9153f20231442663e32fe5ac1434baed83c3a5ff6b` |
| 231 | `2026-12-17T11:07:13Z` | 319 | `3e9a98ce27bccaa3ddee2abdef5ceacd53c15f678eaa537e09836cc951366083` | 1.932 / 0.92 | [980546](https://mempool.space/block/00000000000000000000eb9153f20231442663e32fe5ac1434baed83c3a5ff6b) | `00000000000000000000eb9153f20231442663e32fe5ac1434baed83c3a5ff6b` |
| 232 | `2026-12-17T12:07:06Z` | 320 | `39e5df813a976688c3acec4637d8a3ef4d4bf7035ebb9feb81aa30218644a7a9` | 0.367 / 0.752 | [980546](https://mempool.space/block/00000000000000000000eb9153f20231442663e32fe5ac1434baed83c3a5ff6b) | `00000000000000000000eb9153f20231442663e32fe5ac1434baed83c3a5ff6b` |
| 233 | `2026-12-17T13:06:58Z` | 321 | `017ffb1ec3b14a7defef2c3c03af540b9962a95c801a2202ea089b094ad75b58` | 1.535 / 0.7 | [980547](https://mempool.space/block/0000000000000000000105cd0fe04d50442015c9d5110ee4aac6cf6a88e23f61) | `0000000000000000000105cd0fe04d50442015c9d5110ee4aac6cf6a88e23f61` |
| 234 | `2026-12-17T14:07:23Z` | 322 | `121b3b3bfeef2cbb09588500b9d00c3c2a7a8d1d29314ed4a836be9bf3f39968` | 1.483 / 1.543 | [980558](https://mempool.space/block/00000000000000000000b42a5caed9ba9a5755844c9ef88f133b387f09a49a88) | `00000000000000000000b42a5caed9ba9a5755844c9ef88f133b387f09a49a88` |
| 235 | `2026-12-17T15:07:12Z` | 323 | `fec983daa1a2337cb9feddb9c34c4cab046d354e5b4475534561beb23900cef4` | 7.25 / 0.459 | [980558](https://mempool.space/block/00000000000000000000b42a5caed9ba9a5755844c9ef88f133b387f09a49a88) | `00000000000000000000b42a5caed9ba9a5755844c9ef88f133b387f09a49a88` |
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
| 248 | `2026-12-18T04:07:15Z` | 336 | `9670a3ada5d0810f437136e7abe1355c7f1f566dc77f36db4ddf4cffb24397e3` | 1.776 / 0.119 | pending | `stamped_to_ots_calendars_pending_block` |


