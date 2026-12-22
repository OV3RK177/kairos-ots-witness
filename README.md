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
| Seals & Decisions Anchored | `335` Merkle seals (`334` BTC-confirmed), `423` hourly decisions, `16` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=334`) | Merkle `58752ee80365cece63aff820ef6ad6bd295ee01ecf9951569548045d40567f0d` -> BTC Block [981112](https://mempool.space/block/0000000000000000000166aff06e51762b25e728b1b8ec59242369b3fe782a2c) (`0000000000000000000166aff06e51762b25e728b1b8ec59242369b3fe782a2c`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `423` (`2026-12-22T00:09:07+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1219.30 | +21.93% | 14.49% | 1.000 | 238.01 | 1219.30 | 0.00 | 7.68 | 21.65 | 0 | 318 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1212.23 | +21.22% | 13.77% | 1.000 | 956.91 | 1156.90 | 55.33 | 7.91 | 21.32 | 0 | 254 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1207.07 | +20.71% | 13.54% | 1.000 | 944.69 | 1152.32 | 54.75 | 14.29 | 20.24 | 0 | 206 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1111.50 | +11.15% | 15.46% | 0.248 | 615.28 | 1111.50 | 0.00 | 4.07 | 11.13 | 0 | 292 | FALSE |
| 5 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1106.62 | +10.66% | 7.45% | 1.000 | 14616.00 | 0.00 | 1106.62 | 10.96 | 14.11 | 0 | 0 | FALSE |
| 6 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1092.19 | +9.22% | 16.14% | 0.277 | 1375.37 | 936.37 | 155.82 | 5.82 | 12.57 | 0 | 237 | FALSE |
| 7 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1089.92 | +8.99% | 12.68% | 1.000 | 914.31 | 1034.59 | 55.33 | 4.07 | 18.51 | 0 | 321 | FALSE |
| 8 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1084.43 | +8.44% | 16.51% | 0.246 | 1246.27 | 930.40 | 154.03 | 12.73 | 12.29 | 0 | 334 | FALSE |
| 9 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1083.60 | +8.36% | 13.38% | 0.327 | 1276.34 | 928.35 | 155.24 | 4.66 | 10.17 | 0 | 276 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1018.61 | +1.86% | 19.17% | 1.000 | 338.63 | 1018.61 | 0.00 | 20.10 | 16.93 | 0 | 235 | FALSE |
| 11 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1015.52 | +1.55% | 18.84% | 1.000 | 0.00 | 1015.52 | 0.00 | 8.45 | 11.52 | 0 | 0 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1012.78 | +1.28% | 17.13% | 1.000 | 890.88 | 957.45 | 55.33 | 10.17 | 15.90 | 2 | 338 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1008.13 | +0.81% | 18.83% | 1.000 | 363.65 | 1008.13 | 0.00 | 11.85 | 15.68 | 0 | 196 | FALSE |
| 14 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 995.63 | -0.44% | 1.54% | 1.000 | 368.76 | 995.63 | 0.00 | 3.56 | 4.55 | 0 | 178 | FALSE |
| 15 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 986.49 | -1.35% | 13.69% | 1.000 | 2484.23 | 986.49 | 0.00 | 31.95 | 9.54 | 0 | 81 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 981.18 | -1.88% | 19.44% | 1.000 | 328.35 | 981.18 | 0.00 | 20.97 | 15.05 | 0 | 231 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 953.09 | -4.69% | 25.34% | 1.000 | 304.28 | 953.09 | 0.00 | 10.23 | 14.67 | 0 | 238 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 876.90 | -12.31% | 31.67% | 1.000 | 270.64 | 876.90 | 0.00 | 9.17 | 11.92 | 0 | 255 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 848.37 | -15.16% | 26.06% | 1.000 | 261.62 | 848.37 | 0.00 | 7.34 | 11.49 | 0 | 240 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 768.41 | -23.16% | 26.67% | 1.000 | 0.00 | 768.41 | 0.00 | 12.81 | 5.01 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 753.18 | -24.68% | 27.14% | 1.000 | 0.00 | 753.18 | 0.00 | 5.25 | 6.12 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 311 | `2026-12-20T22:07:12Z` | 399 | `77f5e9e5124cbf9d878d3d5e94f2f26da2fde44538bd4d0015067e0f1209944f` | 2.522 / 0.0 | [980988](https://mempool.space/block/0000000000000000000183bc5e85cc77d73eac855291e56037b927ac72f2b328) | `0000000000000000000183bc5e85cc77d73eac855291e56037b927ac72f2b328` |
| 312 | `2026-12-20T23:07:02Z` | 400 | `fe714bdf40926e11d80c8d5d848787f9aa603dff0819822b6b8c5d5b0d4c32ff` | 3.301 / 0.094 | [980991](https://mempool.space/block/00000000000000000001f8dbeccca6da06e55ce25d061e5807731c3aa692464e) | `00000000000000000001f8dbeccca6da06e55ce25d061e5807731c3aa692464e` |
| 313 | `2026-12-21T00:09:16Z` | 401 | `a069c1425df38793ce5aab018908baeffb26c08ab2c30aaf300eb583eadc7f1c` | 0.21 / 0.23 | [980999](https://mempool.space/block/0000000000000000000153a53c6919373bf838bb56fa6b09a4b26184301b6083) | `0000000000000000000153a53c6919373bf838bb56fa6b09a4b26184301b6083` |
| 314 | `2026-12-21T01:07:15Z` | 402 | `76f36fb80b5527354c6e88db182f7c389e3abc99a38e18c577581cf4916e723d` | 0.78 / 0.216 | [981000](https://mempool.space/block/00000000000000000000da6603cdb93f3df64a6f64b6ad46f33cbe93bc743d10) | `00000000000000000000da6603cdb93f3df64a6f64b6ad46f33cbe93bc743d10` |
| 315 | `2026-12-21T02:07:10Z` | 403 | `a36cb99863013c0a304c3158b1680df273c2b61ad85edcceb085f0335a70679c` | 3.76 / 0.216 | [981009](https://mempool.space/block/000000000000000000000c7289901334504c02ed3768bba3dae1d890b6e9d3e0) | `000000000000000000000c7289901334504c02ed3768bba3dae1d890b6e9d3e0` |
| 316 | `2026-12-21T03:07:07Z` | 404 | `f72b7e409302d6a32a0b5703de3e01d77a0decac4cfc98decce70b10e6e7a968` | 3.218 / 0.104 | [981011](https://mempool.space/block/000000000000000000012944c480705e2ae34250b4c4f5d7bcd91277fe17f769) | `000000000000000000012944c480705e2ae34250b4c4f5d7bcd91277fe17f769` |
| 317 | `2026-12-21T04:06:57Z` | 405 | `90bc3e858986ff39fafa8c2f85070267a4373c6ec23032deb913539abdf6faa8` | 0.574 / 0.0 | [981017](https://mempool.space/block/0000000000000000000034ef613f2bae6d71ef57e20dbb4b66dae1dcb8dcfcd7) | `0000000000000000000034ef613f2bae6d71ef57e20dbb4b66dae1dcb8dcfcd7` |
| 318 | `2026-12-21T05:07:19Z` | 406 | `e5c0e09dce18d4da449d7ce8bfe6d1d2b7284513a242298f02daedf5f7d9b95c` | 1.171 / 0.115 | [981022](https://mempool.space/block/000000000000000000010ebf66037341a08da8e8e6b4d7a7f0e7cc8ef299d3f1) | `000000000000000000010ebf66037341a08da8e8e6b4d7a7f0e7cc8ef299d3f1` |
| 319 | `2026-12-21T06:52:49Z` | 407 | `14868e6c3bcda2a141af2bd59901a33cbd518efdf9f0f3ad25f3a9a032dbca0b` | 0.338 / 0.208 | [981036](https://mempool.space/block/00000000000000000000ebf579dec1262fa008e69001696ad18e5f63730a3768) | `00000000000000000000ebf579dec1262fa008e69001696ad18e5f63730a3768` |
| 320 | `2026-12-21T07:52:45Z` | 408 | `31e991617a60e54d5f173d877a1927bd589650e9be84f6daf969da372ea0eda1` | 0.979 / 0.382 | [981040](https://mempool.space/block/000000000000000000005dd74ec496e7cccd9bf62cbafaa5a0b5cdd73bd39ef7) | `000000000000000000005dd74ec496e7cccd9bf62cbafaa5a0b5cdd73bd39ef7` |
| 321 | `2026-12-21T08:06:57Z` | 409 | `236934138689fc01dd42f14becbe222d2833002e8a574fdbf8dfe3847a98080e` | 0.313 / 0.555 | [981040](https://mempool.space/block/000000000000000000005dd74ec496e7cccd9bf62cbafaa5a0b5cdd73bd39ef7) | `000000000000000000005dd74ec496e7cccd9bf62cbafaa5a0b5cdd73bd39ef7` |
| 322 | `2026-12-21T09:07:29Z` | 410 | `8fa67dbd9261cc8589fb0bb6ed0bff6abe469cf050c2c7c6785c35d12ff8a1ad` | 2.205 / 0.278 | [981049](https://mempool.space/block/0000000000000000000012abd08636e40cadc0feef19b488965ec820ea1b18c6) | `0000000000000000000012abd08636e40cadc0feef19b488965ec820ea1b18c6` |
| 323 | `2026-12-21T10:06:51Z` | 411 | `c21dee397871d6fbb7dbc0b31e914a774afffd530156071e8d7a58818ee6aa39` | 0.732 / 0.054 | [981054](https://mempool.space/block/0000000000000000000029830ba4c2fc20fa04505839437eb29c38e33548ccf8) | `0000000000000000000029830ba4c2fc20fa04505839437eb29c38e33548ccf8` |
| 324 | `2026-12-21T11:07:25Z` | 412 | `57633966a8d4b10779c724b7d31e1f8a5520462d27a6f66ec44f3d4708792b30` | 7.718 / 0.833 | [981054](https://mempool.space/block/0000000000000000000029830ba4c2fc20fa04505839437eb29c38e33548ccf8) | `0000000000000000000029830ba4c2fc20fa04505839437eb29c38e33548ccf8` |
| 325 | `2026-12-21T12:06:47Z` | 413 | `64892789a21b38e8b8c6bb641bf6d39eb93c631947c54df1a22a9ea32eb024dd` | 0.609 / 0.418 | [981060](https://mempool.space/block/000000000000000000019564838255ae372a00476ebf2b1872f7915a8f8e10ff) | `000000000000000000019564838255ae372a00476ebf2b1872f7915a8f8e10ff` |
| 326 | `2026-12-21T13:07:13Z` | 414 | `3c7b752e218f606cb92216a19f6d2b16f172f98221d0e36a35173528530d90fd` | 3.414 / 0.358 | [981065](https://mempool.space/block/0000000000000000000036207495864e68d71560dd9e6fde80be7de76612d045) | `0000000000000000000036207495864e68d71560dd9e6fde80be7de76612d045` |
| 327 | `2026-12-21T14:07:04Z` | 415 | `9bff067cb132b1e0d25b6ad2855165b5ef45f952173cb92a05cc8bdf164cab60` | 1.139 / 0.309 | [981071](https://mempool.space/block/00000000000000000000bc86fc8e64cdaba89c34e6855a8bb0852abf6049e2ac) | `00000000000000000000bc86fc8e64cdaba89c34e6855a8bb0852abf6049e2ac` |
| 328 | `2026-12-21T15:06:47Z` | 416 | `a53be5e474d07a5652fe4cce3a3b0efd7e12c6d4d7bf58d0660a5869a687da23` | 1.752 / 0.347 | [981080](https://mempool.space/block/00000000000000000001f5caf36f0b4591b6608187f4bfac4c4462591ad030ba) | `00000000000000000001f5caf36f0b4591b6608187f4bfac4c4462591ad030ba` |
| 329 | `2026-12-21T16:07:06Z` | 417 | `ae08c7501fb7b3bae2e4826937566422d4c799cbaba0daca66a44201f2d6f1e9` | 7.666 / 0.485 | [981087](https://mempool.space/block/000000000000000000000ab7cfb2eb00c0c4fb49c561804de126b7b14ed5671d) | `000000000000000000000ab7cfb2eb00c0c4fb49c561804de126b7b14ed5671d` |
| 330 | `2026-12-21T17:06:51Z` | 418 | `3a97775a7e4729e717412ee671e573784e1b605f4d6d45defbae24a605a4e0c9` | 1.26 / 0.176 | [981096](https://mempool.space/block/000000000000000000000c54a7c72780a5db06b6c4f458cdeb11c08083b4b9bd) | `000000000000000000000c54a7c72780a5db06b6c4f458cdeb11c08083b4b9bd` |
| 331 | `2026-12-21T20:07:14Z` | 419 | `eb321bbbef8ccc07d06a51da8153e243ea592f0fba4010bd62f00fe5cfce9b8c` | 0.87 / 0.14 | [981106](https://mempool.space/block/00000000000000000000482c81d923618fb17add703c0e8dbf3eeef760dbc992) | `00000000000000000000482c81d923618fb17add703c0e8dbf3eeef760dbc992` |
| 332 | `2026-12-21T21:07:01Z` | 420 | `74d1c4a71bd4983beb22254d66ff4e7ddd23abfd673e359bd9b07faca156e7b0` | 4.547 / 0.124 | [981106](https://mempool.space/block/00000000000000000000482c81d923618fb17add703c0e8dbf3eeef760dbc992) | `00000000000000000000482c81d923618fb17add703c0e8dbf3eeef760dbc992` |
| 333 | `2026-12-21T22:06:55Z` | 421 | `ef13f74ed983cd1bbb1c4196e8d48d2c586647c0875e7467f1886c600a6f8b61` | 0.89 / 0.0 | [981112](https://mempool.space/block/0000000000000000000166aff06e51762b25e728b1b8ec59242369b3fe782a2c) | `0000000000000000000166aff06e51762b25e728b1b8ec59242369b3fe782a2c` |
| 334 | `2026-12-21T23:07:14Z` | 422 | `58752ee80365cece63aff820ef6ad6bd295ee01ecf9951569548045d40567f0d` | 1.166 / 0.0 | [981112](https://mempool.space/block/0000000000000000000166aff06e51762b25e728b1b8ec59242369b3fe782a2c) | `0000000000000000000166aff06e51762b25e728b1b8ec59242369b3fe782a2c` |
| 335 | `2026-12-22T00:09:13Z` | 423 | `cc6d150645ff6f8e9148f898999bb6dabb18d347d8098e707b7a107a0d36fc44` | 4.059 / 0.173 | pending | `stamped_to_ots_calendars_pending_block` |


