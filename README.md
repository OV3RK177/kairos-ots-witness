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
| Seals & Decisions Anchored | `356` Merkle seals (`354` BTC-confirmed), `442` hourly decisions, `19` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=354`) | Merkle `02f6892731277d89967d6ec5cd31ed88cae81f8f0d2b141e352e51d11d594951` -> BTC Block [981229](https://mempool.space/block/000000000000000000013401ed400639473660f8a0b69121b1cd2b0e0f4b7349) (`000000000000000000013401ed400639473660f8a0b69121b1cd2b0e0f4b7349`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `442` (`2026-12-23T02:14:43+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1220.20 | +22.02% | 14.49% | 1.000 | 338.96 | 1220.20 | 0.00 | 7.74 | 21.68 | 0 | 329 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1212.29 | +21.23% | 13.77% | 1.000 | 1010.08 | 1157.75 | 54.54 | 7.97 | 21.42 | 0 | 265 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1207.07 | +20.71% | 13.54% | 1.000 | 995.94 | 1153.11 | 53.96 | 14.40 | 20.34 | 0 | 215 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1104.73 | +10.47% | 15.48% | 0.213 | 429.71 | 1104.73 | 0.00 | 4.25 | 11.05 | 0 | 311 | FALSE |
| 5 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1090.81 | +9.08% | 7.45% | 1.000 | 13769.92 | 0.00 | 1090.81 | 11.08 | 15.64 | 0 | 0 | FALSE |
| 6 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1089.69 | +8.97% | 12.68% | 1.000 | 968.21 | 1035.16 | 54.54 | 4.12 | 18.63 | 0 | 333 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1083.73 | +8.37% | 16.26% | 0.235 | 1099.72 | 928.66 | 155.08 | 6.04 | 12.56 | 0 | 255 | FALSE |
| 8 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1078.69 | +7.87% | 13.38% | 0.299 | 1081.74 | 924.11 | 154.57 | 4.82 | 10.17 | 0 | 295 | FALSE |
| 9 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1078.00 | +7.80% | 16.51% | 0.214 | 1022.16 | 924.66 | 153.34 | 13.16 | 12.28 | 0 | 353 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1018.62 | +1.86% | 19.17% | 1.000 | 409.08 | 1018.62 | 0.00 | 20.48 | 16.92 | 0 | 244 | FALSE |
| 11 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1015.52 | +1.55% | 18.84% | 1.000 | 0.00 | 1015.52 | 0.00 | 8.45 | 11.52 | 0 | 0 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1012.61 | +1.26% | 17.13% | 1.000 | 926.13 | 958.07 | 54.54 | 10.21 | 16.02 | 2 | 352 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1008.18 | +0.82% | 18.83% | 1.000 | 408.06 | 1008.18 | 0.00 | 12.05 | 15.65 | 0 | 205 | FALSE |
| 14 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 995.66 | -0.43% | 1.54% | 1.000 | 402.77 | 995.66 | 0.00 | 3.76 | 4.52 | 0 | 186 | FALSE |
| 15 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 981.20 | -1.88% | 19.44% | 1.000 | 394.48 | 981.20 | 0.00 | 21.34 | 15.03 | 0 | 239 | FALSE |
| 16 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 968.15 | -3.18% | 13.69% | 1.000 | 3006.31 | 968.15 | 0.00 | 33.78 | 10.33 | 0 | 84 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 952.68 | -4.73% | 25.34% | 1.000 | 345.27 | 952.68 | 0.00 | 10.40 | 14.66 | 0 | 250 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 876.43 | -12.36% | 31.67% | 1.000 | 308.71 | 876.43 | 0.00 | 9.31 | 11.89 | 0 | 270 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 847.90 | -15.21% | 26.06% | 1.000 | 298.72 | 847.90 | 0.00 | 7.48 | 11.47 | 0 | 253 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 768.41 | -23.16% | 26.67% | 1.000 | 0.00 | 768.41 | 0.00 | 12.81 | 5.01 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 753.18 | -24.68% | 27.14% | 1.000 | 0.00 | 753.18 | 0.00 | 5.25 | 6.12 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 332 | `2026-12-21T21:07:01Z` | 420 | `74d1c4a71bd4983beb22254d66ff4e7ddd23abfd673e359bd9b07faca156e7b0` | 4.547 / 0.124 | [981106](https://mempool.space/block/00000000000000000000482c81d923618fb17add703c0e8dbf3eeef760dbc992) | `00000000000000000000482c81d923618fb17add703c0e8dbf3eeef760dbc992` |
| 333 | `2026-12-21T22:06:55Z` | 421 | `ef13f74ed983cd1bbb1c4196e8d48d2c586647c0875e7467f1886c600a6f8b61` | 0.89 / 0.0 | [981112](https://mempool.space/block/0000000000000000000166aff06e51762b25e728b1b8ec59242369b3fe782a2c) | `0000000000000000000166aff06e51762b25e728b1b8ec59242369b3fe782a2c` |
| 334 | `2026-12-21T23:07:14Z` | 422 | `58752ee80365cece63aff820ef6ad6bd295ee01ecf9951569548045d40567f0d` | 1.166 / 0.0 | [981112](https://mempool.space/block/0000000000000000000166aff06e51762b25e728b1b8ec59242369b3fe782a2c) | `0000000000000000000166aff06e51762b25e728b1b8ec59242369b3fe782a2c` |
| 335 | `2026-12-22T00:09:13Z` | 423 | `cc6d150645ff6f8e9148f898999bb6dabb18d347d8098e707b7a107a0d36fc44` | 4.059 / 0.173 | [981116](https://mempool.space/block/0000000000000000000058687ae787baff75f8a9cc141d90edc0a5d2273caea0) | `0000000000000000000058687ae787baff75f8a9cc141d90edc0a5d2273caea0` |
| 336 | `2026-12-22T01:07:12Z` | 424 | `0e9b3804929a6383552a4c65c7df0802ec4d6fb9f3e012f38983b4120c91219f` | 1.469 / 0.181 | [981123](https://mempool.space/block/0000000000000000000041e8d60453454192f3742c7035473e9ba8ffff9951be) | `0000000000000000000041e8d60453454192f3742c7035473e9ba8ffff9951be` |
| 337 | `2026-12-22T02:06:58Z` | 425 | `8904d68e41acae9668bf47aec0547f8a6728352b33be611562971e422fb0d133` | 1.313 / 0.466 | [981129](https://mempool.space/block/000000000000000000019c50b32b357ed9d5db20848afc6714e8990eb66f4c72) | `000000000000000000019c50b32b357ed9d5db20848afc6714e8990eb66f4c72` |
| 338 | `2026-12-22T03:06:57Z` | 426 | `51220f3decb89d78ce663aeb24e4e19b9b9be93d0f48bc1f2b7d85cec07a9083` | 1.455 / 0.024 | [981131](https://mempool.space/block/00000000000000000001050434a4e427cb62c83db88cf2b0390b09a261858206) | `00000000000000000001050434a4e427cb62c83db88cf2b0390b09a261858206` |
| 339 | `2026-12-22T04:06:56Z` | 427 | `da34d171496bb9cde1a8e5c66f30b0b7e4ab6e0c8c7674097677c9373647bca1` | 1.56 / 0.085 | [981135](https://mempool.space/block/000000000000000000005780d4541de703d996e1040e71c23c80f8c291e5973f) | `000000000000000000005780d4541de703d996e1040e71c23c80f8c291e5973f` |
| 340 | `2026-12-22T05:06:49Z` | 428 | `c47da8f61a3d12a34a2b4feac93b1f08d1e85a31270ccbe1aeb9c5cc41075088` | 1.382 / 0.173 | [981139](https://mempool.space/block/000000000000000000008dd4f4c1a0ffc259bf9b848570216753ea908e343e00) | `000000000000000000008dd4f4c1a0ffc259bf9b848570216753ea908e343e00` |
| 341 | `2026-12-22T06:07:17Z` | 429 | `69a19b4b33e4649cd9249d8187a44539cd1ce5cbf68be35543854ae8fac6f110` | 3.116 / 0.436 | [981142](https://mempool.space/block/000000000000000000008a530ae7d547761fb6bffec2d5ddb868ffe6ced1e5fc) | `000000000000000000008a530ae7d547761fb6bffec2d5ddb868ffe6ced1e5fc` |
| 342 | `2026-12-22T07:06:48Z` | 430 | `4ca0db0f1573cad6c68f1afe26160427cb24ca087629a7a62f57f92b81a2417f` | 3.449 / 0.281 | [981148](https://mempool.space/block/0000000000000000000149272081ebdf1cfa87d74fc87c239035beae04617b00) | `0000000000000000000149272081ebdf1cfa87d74fc87c239035beae04617b00` |
| 343 | `2026-12-22T08:06:47Z` | 431 | `ac11878af15fe51be685cd079bb8982595d71300ad9e8c02eb56999e2837435f` | 0.894 / 0.196 | [981148](https://mempool.space/block/0000000000000000000149272081ebdf1cfa87d74fc87c239035beae04617b00) | `0000000000000000000149272081ebdf1cfa87d74fc87c239035beae04617b00` |
| 344 | `2026-12-22T09:06:53Z` | 432 | `a6bdeae01cdd95c8b57cffb46ff0235277dd6a0f9c58a5e2c051a7835fd1c15a` | 1.757 / 0.236 | [981152](https://mempool.space/block/0000000000000000000175d3216791f290feabd4c070cab0fb03daecc4ddf82d) | `0000000000000000000175d3216791f290feabd4c070cab0fb03daecc4ddf82d` |
| 345 | `2026-12-22T10:06:57Z` | 433 | `22629985429b913c0fb314c4963281e8f80a43b179ff653fb8808825f04dad6b` | 1.453 / 0.51 | [981159](https://mempool.space/block/0000000000000000000212aa400a8cebd1e230073e0f33c6bbf01a2356431c46) | `0000000000000000000212aa400a8cebd1e230073e0f33c6bbf01a2356431c46` |
| 346 | `2026-12-22T12:07:11Z` | 434 | `9cf34afa9168d942f2fa172c413a0cf46f3b23dfbd685d1ae3a9241004d97d93` | 1.015 / 0.645 | [981174](https://mempool.space/block/00000000000000000000145f7752a1b2aa1cf2dedebf86e35ba8c6c1e30c341d) | `00000000000000000000145f7752a1b2aa1cf2dedebf86e35ba8c6c1e30c341d` |
| 347 | `2026-12-22T13:07:04Z` | 435 | `7edf2ab774921a2f5b690cbebee56c317a70393e34091f04fe938a1c266182c9` | 1.811 / 1.154 | [981179](https://mempool.space/block/000000000000000000005180ef3fb0386db1db4904c8747c5dedc6085f430415) | `000000000000000000005180ef3fb0386db1db4904c8747c5dedc6085f430415` |
| 348 | `2026-12-22T14:07:02Z` | 436 | `5cf957b9ca1659e437116b12fc28bf269b7ae34ade629d337deb78f33a1ad659` | 1.943 / 0.258 | [981183](https://mempool.space/block/0000000000000000000125ecd467c2c7f0e985e1b2056e309c7dea605aae2e0d) | `0000000000000000000125ecd467c2c7f0e985e1b2056e309c7dea605aae2e0d` |
| 349 | `2026-12-22T15:06:55Z` | 437 | `f85d97592bf678bd96538a10b4e9d579a7bb8d96fb7e5ddfec4ed8521c0fb26c` | 1.59 / 0.369 | [981189](https://mempool.space/block/00000000000000000001734b59158c044bb5b96f981b8b74b0a4f7755e30b740) | `00000000000000000001734b59158c044bb5b96f981b8b74b0a4f7755e30b740` |
| 350 | `2026-12-22T16:06:54Z` | 438 | `53a4e90f7a337e7a75ba7a51388a3fb79a3be4d5acb0a64170eaa8e9963c97ef` | 1.095 / 0.342 | [981196](https://mempool.space/block/000000000000000000005388b0b7aa055f1e1d7771b21cf3a78ce4e7e1020954) | `000000000000000000005388b0b7aa055f1e1d7771b21cf3a78ce4e7e1020954` |
| 351 | `2026-12-22T17:06:51Z` | 439 | `9c851c3fe847d41efaf47ac587421253378366ce2c148b4a7705c3985037cde7` | 0.455 / 0.381 | [981196](https://mempool.space/block/000000000000000000005388b0b7aa055f1e1d7771b21cf3a78ce4e7e1020954) | `000000000000000000005388b0b7aa055f1e1d7771b21cf3a78ce4e7e1020954` |
| 352 | `2026-12-22T18:06:49Z` | 440 | `03509aaaba285ce1e04576654fff959b6f4368ecf7312d65df438f581b1479d1` | 2.449 / 0.197 | [981208](https://mempool.space/block/000000000000000000014994bc20b309bcfcc124cb2833b2d8689ef9e9acff3e) | `000000000000000000014994bc20b309bcfcc124cb2833b2d8689ef9e9acff3e` |
| 353 | `2026-12-22T20:13:43Z` | 441 | `1d419b7dc5696bdc6bf19034857d2372b215ee44ab9184c3e58e7887439213db` | 0.895 / 0.371 | [981221](https://mempool.space/block/000000000000000000016d6a3a7687441aa0d35248b8f8d79fc9684e9824b452) | `000000000000000000016d6a3a7687441aa0d35248b8f8d79fc9684e9824b452` |
| 354 | `2026-12-22T20:42:08Z` | 441 | `02f6892731277d89967d6ec5cd31ed88cae81f8f0d2b141e352e51d11d594951` | 206.057 / 0.982 | [981229](https://mempool.space/block/000000000000000000013401ed400639473660f8a0b69121b1cd2b0e0f4b7349) | `000000000000000000013401ed400639473660f8a0b69121b1cd2b0e0f4b7349` |
| 355 | `2026-12-23T02:09:40Z` | 441 | `8bcfeb82221bad5fb874e44ad8d59e11d1a7ebbc76cd754f1e8c27537563bf98` | 150.097 / 5.999 | pending | `stamped_to_ots_calendars_pending_block` |
| 356 | `2026-12-23T02:14:49Z` | 442 | `5bcc3c7251e52350d53fcb175305e2b7653df791af7a9acc676b28a765940051` | 3.066 / 0.492 | pending | `stamped_to_ots_calendars_pending_block` |


