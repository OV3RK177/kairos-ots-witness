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
| Seals & Decisions Anchored | `477` Merkle seals (`476` BTC-confirmed), `563` hourly decisions, `19` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=476`) | Merkle `dbdebdc617b32191559c28e5e97958b7ed56cc8b613ce2c1e70060f26b8fe90e` -> BTC Block [982005](https://mempool.space/block/00000000000000000001dfc5bfbcfa87080d145adc35c579ca10a22eacb65390) (`00000000000000000001dfc5bfbcfa87080d145adc35c579ca10a22eacb65390`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `563` (`2026-12-28T14:20:04+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1222.55 | +22.26% | 14.49% | 1.000 | 1819.74 | 1222.55 | 0.00 | 8.68 | 22.17 | 0 | 371 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1216.07 | +21.61% | 13.77% | 1.000 | 2707.95 | 1160.48 | 55.58 | 9.01 | 22.10 | 0 | 312 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1207.99 | +20.80% | 13.54% | 1.000 | 1895.33 | 1153.11 | 54.87 | 15.77 | 21.08 | 0 | 258 | FALSE |
| 4 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1111.74 | +11.17% | 7.45% | 1.000 | 18213.74 | 0.00 | 1111.74 | 13.49 | 20.02 | 0 | 0 | FALSE |
| 5 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1098.93 | +9.89% | 15.97% | 0.164 | 354.81 | 1098.93 | 0.00 | 4.73 | 11.76 | 0 | 432 | FALSE |
| 6 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1093.54 | +9.35% | 12.68% | 1.000 | 2684.76 | 1037.96 | 55.58 | 5.14 | 19.25 | 0 | 382 | FALSE |
| 7 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1077.16 | +7.72% | 16.83% | 0.228 | 1193.41 | 921.28 | 155.89 | 6.73 | 13.54 | 0 | 361 | FALSE |
| 8 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1073.32 | +7.33% | 13.89% | 0.238 | 1114.57 | 917.98 | 155.33 | 5.51 | 11.19 | 0 | 412 | FALSE |
| 9 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1071.66 | +7.17% | 17.14% | 0.161 | 1028.65 | 917.69 | 153.97 | 14.60 | 13.17 | 0 | 483 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1024.32 | +2.43% | 19.17% | 1.000 | 870.86 | 1024.32 | 0.00 | 22.55 | 19.07 | 0 | 309 | FALSE |
| 11 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1023.77 | +2.38% | 18.84% | 1.000 | 1013.86 | 1023.77 | 0.00 | 8.90 | 11.39 | 0 | 0 | FALSE |
| 12 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1020.36 | +2.04% | 18.83% | 1.000 | 1379.48 | 1020.36 | 0.00 | 13.36 | 17.72 | 0 | 263 | FALSE |
| 13 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1016.59 | +1.66% | 17.13% | 1.000 | 2650.96 | 961.01 | 55.59 | 11.20 | 16.60 | 2 | 409 | FALSE |
| 14 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 999.61 | -0.04% | 1.54% | 1.000 | 460.48 | 999.61 | 0.00 | 4.61 | 6.69 | 0 | 238 | FALSE |
| 15 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 986.99 | -1.30% | 19.44% | 1.000 | 855.58 | 986.99 | 0.00 | 23.33 | 17.11 | 0 | 299 | FALSE |
| 16 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 966.51 | -3.35% | 25.34% | 1.000 | 1293.40 | 966.51 | 0.00 | 11.56 | 16.57 | 0 | 324 | FALSE |
| 17 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 960.90 | -3.91% | 14.84% | 1.000 | 3325.51 | 960.90 | 0.00 | 40.66 | 13.74 | 0 | 122 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 889.03 | -11.10% | 31.67% | 1.000 | 1139.73 | 889.03 | 0.00 | 10.36 | 13.65 | 0 | 346 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 860.06 | -13.99% | 26.06% | 1.000 | 1102.73 | 860.06 | 0.00 | 8.50 | 13.17 | 0 | 333 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 771.68 | -22.83% | 26.67% | 1.000 | 439.69 | 771.68 | 0.00 | 13.20 | 4.95 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 755.66 | -24.43% | 27.14% | 1.000 | 301.27 | 755.66 | 0.00 | 5.39 | 6.08 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 453 | `2026-12-27T13:07:06Z` | 539 | `a5ce86934e2f31b37327243db4caf9539a5df9fd30e629e0869cbd93072487e8` | 2.516 / 0.0 | [981839](https://mempool.space/block/000000000000000000012f370df679d01b6e88aa0e92bb0bf52dd8b69b900169) | `000000000000000000012f370df679d01b6e88aa0e92bb0bf52dd8b69b900169` |
| 454 | `2026-12-27T14:07:11Z` | 540 | `42b10b41e0947827ec13b85afe5c1a63eab69db85cbc766bf3a7b700af9f43e0` | 1.708 / 0.0 | [981849](https://mempool.space/block/000000000000000000013704b835ee26ba3bfbccfdf3eddc2f0644401aad92d2) | `000000000000000000013704b835ee26ba3bfbccfdf3eddc2f0644401aad92d2` |
| 455 | `2026-12-27T15:06:55Z` | 541 | `0c04a7ee1201cf60e26e025a084ddc8c825a8ad81522c002da45cd475f77956a` | 1.463 / 0.0 | [981860](https://mempool.space/block/00000000000000000001606b117397d33d2f420814a2c2212f241450b4b9e76e) | `00000000000000000001606b117397d33d2f420814a2c2212f241450b4b9e76e` |
| 456 | `2026-12-27T16:07:14Z` | 542 | `c0e4a958d4ebcccda4f7d92dcef98881862351eee0fb9ec980fa8022ce2c65c6` | 1.305 / 0.0 | [981868](https://mempool.space/block/0000000000000000000091371130ccfb9d14cc2d735805048aeb4480f8c9ffc2) | `0000000000000000000091371130ccfb9d14cc2d735805048aeb4480f8c9ffc2` |
| 457 | `2026-12-27T17:06:53Z` | 543 | `6f1e20a57666f038ae27e4ba705b5b054c9ab4ca4620318e6144cff766b3b5f5` | 0.495 / 0.0 | [981876](https://mempool.space/block/0000000000000000000202565913b3612f32c008978982d21461de3587f71d6a) | `0000000000000000000202565913b3612f32c008978982d21461de3587f71d6a` |
| 458 | `2026-12-27T19:20:14Z` | 544 | `838e742a249c6b417393fe64772f72f811463e2ed18ef1061a0f0e4b51ff4ffd` | 1.025 / 0.0 | [981880](https://mempool.space/block/00000000000000000000924508c067762f3ee1db5c22da5eefb1003eabeb656c) | `00000000000000000000924508c067762f3ee1db5c22da5eefb1003eabeb656c` |
| 459 | `2026-12-27T20:33:21Z` | 545 | `f7bf4becdd0f954e8e74b1b6dcda6b7e204189afd6f2a62e6acc09f97cd2334c` | 0.265 / 0.0 | [981890](https://mempool.space/block/0000000000000000000213f244f30bb781b4da55815d7e9fd136ad7996bd1074) | `0000000000000000000213f244f30bb781b4da55815d7e9fd136ad7996bd1074` |
| 460 | `2026-12-27T21:06:46Z` | 546 | `1569d5119ffcdf34bbab3a48daca8deb1a3d9c6e2879ddef74690461d5d8afbe` | 0.488 / 0.0 | [981890](https://mempool.space/block/0000000000000000000213f244f30bb781b4da55815d7e9fd136ad7996bd1074) | `0000000000000000000213f244f30bb781b4da55815d7e9fd136ad7996bd1074` |
| 461 | `2026-12-27T22:36:26Z` | 547 | `c68d85e805fef8ef633a27e3dd469548da558cb8435ba117a3ca5d0bf7cbd220` | 2.832 / 0.0 | [981898](https://mempool.space/block/00000000000000000000023ade14e15a3578f3cc7fa33747d26c4d44e1f448d1) | `00000000000000000000023ade14e15a3578f3cc7fa33747d26c4d44e1f448d1` |
| 462 | `2026-12-27T23:06:56Z` | 548 | `893b84133ef1f3dae265e2e8463b2dd74ecaf6883ca4733dda444598fe818998` | 0.202 / 0.031 | [981903](https://mempool.space/block/000000000000000000015d32be18db4144bdef401cbc15a5c6e2d13b307a9889) | `000000000000000000015d32be18db4144bdef401cbc15a5c6e2d13b307a9889` |
| 463 | `2026-12-28T00:09:04Z` | 549 | `a9f61adaaa467b3de65db0d9be1aa6a70fe3d89c1b75b904e79a0b22e06f3b18` | 0.444 / 0.057 | [981910](https://mempool.space/block/00000000000000000001bab74db2f3675eff5a4432a346895c98f6d5a83ef9b1) | `00000000000000000001bab74db2f3675eff5a4432a346895c98f6d5a83ef9b1` |
| 464 | `2026-12-28T01:07:17Z` | 550 | `86f34bc564fb06b020cf5e239e1ec25d625629cffe9154985594a78c0eef871e` | 6.229 / 0.091 | [981916](https://mempool.space/block/00000000000000000000816dd7565ed2e251b3fbd3647e66fdba6fc9b6078206) | `00000000000000000000816dd7565ed2e251b3fbd3647e66fdba6fc9b6078206` |
| 465 | `2026-12-28T02:07:02Z` | 551 | `471146a89645e8ae4fb113bcfe376db52f4a8ce2dbcda3e97725c62d2ff3c9fe` | 1.853 / 0.207 | [981927](https://mempool.space/block/00000000000000000000a84e381075e7839cb3b2c01ddbd4bedc49add00d99d7) | `00000000000000000000a84e381075e7839cb3b2c01ddbd4bedc49add00d99d7` |
| 466 | `2026-12-28T03:06:59Z` | 552 | `755b76731b019ee1cb9be5f9951cf827020a32842c7aa9e3520edd47d84b1ede` | 1.921 / 0.151 | [981931](https://mempool.space/block/0000000000000000000066d45ba132226340770ea8bf1f827f3a789c1e6be015) | `0000000000000000000066d45ba132226340770ea8bf1f827f3a789c1e6be015` |
| 467 | `2026-12-28T04:06:57Z` | 553 | `29f0e558eee390e394f319336d49fb1ef0ecbb8c6d6b62fb7d2c1f828437a116` | 0.919 / 0.138 | [981938](https://mempool.space/block/0000000000000000000223f98f7d1b9e5f4b28f941335987f500cea93a1270b0) | `0000000000000000000223f98f7d1b9e5f4b28f941335987f500cea93a1270b0` |
| 468 | `2026-12-28T05:06:47Z` | 554 | `cef255579ad9e8d3899995f6a04197c29ea57eb19659d2a4650417647ceff495` | 1.381 / 0.018 | [981946](https://mempool.space/block/00000000000000000000b753d05df83416bd43029c0588c808e75551b8c5b552) | `00000000000000000000b753d05df83416bd43029c0588c808e75551b8c5b552` |
| 469 | `2026-12-28T06:07:07Z` | 555 | `ebf0aad2caa194a8a404e172e5d23b05ee4fda88b4cfdee2262ae7bb5462d627` | 0.821 / 0.227 | [981954](https://mempool.space/block/00000000000000000001e1744b8451d3432b8a5276428182d48d955763775784) | `00000000000000000001e1744b8451d3432b8a5276428182d48d955763775784` |
| 470 | `2026-12-28T07:07:03Z` | 556 | `f8c457b7be239d23a601d0f173557ec93adf7c3fd3f487106e1957de972c455c` | 6.464 / 0.289 | [981961](https://mempool.space/block/00000000000000000001084d36e22db56eb258fb2dda033057b207eb2a3e56c1) | `00000000000000000001084d36e22db56eb258fb2dda033057b207eb2a3e56c1` |
| 471 | `2026-12-28T08:06:49Z` | 557 | `42b8306a6bea2618df234a9e542363ae28af7e5e3965fb52c98d9a94635c62db` | 0.22 / 0.288 | [981967](https://mempool.space/block/00000000000000000000841c49ae5b5faf47ef1d36943a1a37f11aa9b2106b88) | `00000000000000000000841c49ae5b5faf47ef1d36943a1a37f11aa9b2106b88` |
| 472 | `2026-12-28T09:07:09Z` | 558 | `ca61689729b658f2a8016fb30b0e23ce721cd28a1abfebd08fdaa28d5fdf10e1` | 1.547 / 0.243 | [981979](https://mempool.space/block/00000000000000000000c6bfad3cc38d0f0d4b3a0fcfc4325a949861b2dc6084) | `00000000000000000000c6bfad3cc38d0f0d4b3a0fcfc4325a949861b2dc6084` |
| 473 | `2026-12-28T10:07:00Z` | 559 | `2a6fb51350939653b594b068ac021c339c361e486fc51fe1b4d1cf07a7af4203` | 1.136 / 0.163 | [981988](https://mempool.space/block/000000000000000000005140027a3acf78c6eab2f358a3c5831541480c446af6) | `000000000000000000005140027a3acf78c6eab2f358a3c5831541480c446af6` |
| 474 | `2026-12-28T11:56:05Z` | 560 | `77f4d3273cb5f2af47b04e5b4f140c5528542a48bef50c476afba1fdac9356f4` | 1.098 / 0.362 | [981999](https://mempool.space/block/00000000000000000001b6965b699f8d69c8b9905bc1ed3f23f25695a86baa61) | `00000000000000000001b6965b699f8d69c8b9905bc1ed3f23f25695a86baa61` |
| 475 | `2026-12-28T12:07:16Z` | 561 | `ccd91e3fff00ab0cff9e9ed0b066ea203b543b4b95cf48f713e81b76135c0d58` | 0.819 / 0.231 | [982000](https://mempool.space/block/00000000000000000000dea3e0668461cba49229f0f2a1fe75e15c04b7c7ad70) | `00000000000000000000dea3e0668461cba49229f0f2a1fe75e15c04b7c7ad70` |
| 476 | `2026-12-28T13:07:08Z` | 562 | `dbdebdc617b32191559c28e5e97958b7ed56cc8b613ce2c1e70060f26b8fe90e` | 0.989 / 0.436 | [982005](https://mempool.space/block/00000000000000000001dfc5bfbcfa87080d145adc35c579ca10a22eacb65390) | `00000000000000000001dfc5bfbcfa87080d145adc35c579ca10a22eacb65390` |
| 477 | `2026-12-28T14:20:08Z` | 563 | `3a593bf301e88dd7d8b8bfc2958385f7862c627bd5f0f0528e1d3a0d372a77ca` | 4.846 / 0.431 | pending | `stamped_to_ots_calendars_pending_block` |


