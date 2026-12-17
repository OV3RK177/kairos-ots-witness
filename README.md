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
| Seals & Decisions Anchored | `242` Merkle seals (`241` BTC-confirmed), `330` hourly decisions, `16` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=241`) | Merkle `893ac6c9df07b9c063a684d06d47bd034078940ccb305ca8df57d92ebff8953a` -> BTC Block [980590](https://mempool.space/block/00000000000000000001309c950745043653c199cb85c0acfe0034538deab172) (`00000000000000000001309c950745043653c199cb85c0acfe0034538deab172`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `330` (`2026-12-17T22:07:02+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1234.17 | +23.42% | 14.49% | 1.000 | 0.15 | 1234.17 | 0.00 | 6.83 | 21.78 | 0 | 277 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1225.48 | +22.55% | 13.77% | 1.000 | 660.89 | 1171.29 | 54.19 | 6.91 | 21.27 | 0 | 206 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1218.47 | +21.85% | 13.54% | 1.000 | 655.78 | 1164.69 | 53.78 | 12.82 | 20.12 | 0 | 165 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1121.18 | +12.12% | 14.26% | 0.281 | 601.25 | 1121.18 | 0.00 | 3.56 | 11.30 | 0 | 224 | FALSE |
| 5 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1101.93 | +10.19% | 12.68% | 1.000 | 660.94 | 1047.74 | 54.19 | 3.10 | 18.45 | 0 | 272 | FALSE |
| 6 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1101.56 | +10.16% | 14.92% | 0.307 | 1576.26 | 947.07 | 154.49 | 4.98 | 12.57 | 0 | 174 | FALSE |
| 7 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1094.41 | +9.44% | 15.33% | 0.279 | 1452.94 | 941.37 | 153.04 | 10.94 | 12.28 | 0 | 258 | FALSE |
| 8 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1092.22 | +9.22% | 12.18% | 0.358 | 1420.98 | 938.18 | 154.04 | 3.89 | 10.19 | 0 | 209 | FALSE |
| 9 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1083.87 | +8.39% | 7.45% | 1.000 | 13215.10 | 0.00 | 1083.87 | 7.55 | 10.49 | 0 | 0 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1026.16 | +2.62% | 19.17% | 1.000 | 448.71 | 1026.16 | 0.00 | 17.55 | 16.55 | 0 | 178 | FALSE |
| 11 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1023.55 | +2.36% | 17.13% | 1.000 | 660.92 | 969.36 | 54.19 | 9.22 | 15.84 | 2 | 291 | FALSE |
| 12 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1021.46 | +2.15% | 18.84% | 1.000 | 0.00 | 1021.46 | 0.00 | 7.64 | 11.66 | 0 | 0 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1015.55 | +1.56% | 18.83% | 1.000 | 451.14 | 1015.55 | 0.00 | 10.15 | 15.35 | 0 | 140 | FALSE |
| 14 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1001.12 | +0.11% | 11.98% | 1.000 | 3446.87 | 1001.12 | 0.00 | 23.82 | 7.96 | 0 | 38 | FALSE |
| 15 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 996.64 | -0.34% | 1.54% | 1.000 | 444.23 | 996.64 | 0.00 | 2.67 | 4.09 | 0 | 120 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 987.93 | -1.21% | 19.44% | 1.000 | 426.60 | 987.93 | 0.00 | 18.50 | 14.68 | 0 | 173 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 958.23 | -4.18% | 25.34% | 1.000 | 408.65 | 958.23 | 0.00 | 8.64 | 14.38 | 0 | 169 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 883.23 | -11.68% | 31.67% | 1.000 | 385.96 | 883.23 | 0.00 | 7.71 | 11.65 | 0 | 168 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 854.43 | -14.56% | 26.06% | 1.000 | 372.99 | 854.43 | 0.00 | 5.93 | 11.24 | 0 | 163 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 771.89 | -22.81% | 26.67% | 1.000 | 0.00 | 771.89 | 0.00 | 12.00 | 5.08 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 755.20 | -24.48% | 27.14% | 1.000 | 0.00 | 755.20 | 0.00 | 4.97 | 6.17 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 218 | `2026-12-16T23:07:02Z` | 307 | `96067a196f84f159a7eac7f0cc4bafedd7411fc9af903ebc4815ef2cf68ff9e3` | 0.588 / 0.054 | [980472](https://mempool.space/block/00000000000000000000d377a063c4d4dc5c25722c3bbed25d4bd9d891b0df0e) | `00000000000000000000d377a063c4d4dc5c25722c3bbed25d4bd9d891b0df0e` |
| 219 | `2026-12-17T00:09:00Z` | 308 | `fa8e16629c7673ed6f10b99b74defd0f7fe72c3f3b471e8b71afdf5078850e97` | 1.039 / 0.123 | [980484](https://mempool.space/block/00000000000000000001e6c0b46cf7145fd52d25a88ca01c73ab1822e142d0dc) | `00000000000000000001e6c0b46cf7145fd52d25a88ca01c73ab1822e142d0dc` |
| 220 | `2026-12-17T01:07:17Z` | 309 | `66a515b97dff06267bfa28702799af9d5405e2c59c5ff516b5da3d91c0b7d7e4` | 0.948 / 0.12 | [980503](https://mempool.space/block/000000000000000000012a2a6dd368b5fb58243cac2205eba609b4c9f069a2a0) | `000000000000000000012a2a6dd368b5fb58243cac2205eba609b4c9f069a2a0` |
| 221 | `2026-12-17T02:07:09Z` | 310 | `f0a2824a85c82946991cec944030cfe559ff61c230c8e27d62fe26f5972dba2f` | 1.699 / 0.702 | [980503](https://mempool.space/block/000000000000000000012a2a6dd368b5fb58243cac2205eba609b4c9f069a2a0) | `000000000000000000012a2a6dd368b5fb58243cac2205eba609b4c9f069a2a0` |
| 222 | `2026-12-17T03:07:07Z` | 311 | `2a3b3f10f67b874712c37af11ad361d8865e088d713fcdd59f975832cd5e205d` | 1.229 / 0.234 | [980508](https://mempool.space/block/000000000000000000011e7a197401f948740a0a7fd96d0b1a87a58a8dc10868) | `000000000000000000011e7a197401f948740a0a7fd96d0b1a87a58a8dc10868` |
| 223 | `2026-12-17T04:07:05Z` | 312 | `28be4f5bccfceb7acb6b76d6e06a35fe0b09bc74efbd7757f4c8f54b30d3264d` | 4.824 / 0.717 | [980515](https://mempool.space/block/00000000000000000001f8f96650e4a75c3bfd39e2a0d0866726467270f6c628) | `00000000000000000001f8f96650e4a75c3bfd39e2a0d0866726467270f6c628` |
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
| 242 | `2026-12-17T22:07:08Z` | 330 | `c3fb357615241a8aba2138c7655c14ab822e8f855bf9b0786ad4b167ee60074e` | 1.426 / 0.047 | pending | `stamped_to_ots_calendars_pending_block` |


