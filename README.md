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
| Seals & Decisions Anchored | `166` Merkle seals (`165` BTC-confirmed), `256` hourly decisions, `14` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=165`) | Merkle `0b925840c697ec6bc216020c34b578592c2f058ac592f36cbac22f9973b83dcd` -> BTC Block [980181](https://mempool.space/block/00000000000000000000f5b55ef7c1af42fd42356ded92f06c1f326b56e1a17b) (`00000000000000000000f5b55ef7c1af42fd42356ded92f06c1f326b56e1a17b`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `256` (`2026-12-14T20:06:55+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1196.69 | +19.67% | 14.49% | 1.000 | 222.97 | 1196.69 | 0.00 | 5.22 | 21.77 | 0 | 149 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1189.80 | +18.98% | 13.77% | 1.000 | 795.55 | 1135.58 | 54.22 | 5.29 | 21.07 | 0 | 111 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1184.91 | +18.49% | 13.54% | 1.000 | 789.48 | 1131.03 | 53.88 | 9.62 | 19.93 | 0 | 117 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1157.34 | +15.73% | 13.17% | 0.441 | 708.19 | 1157.34 | 0.00 | 2.52 | 10.60 | 0 | 150 | FALSE |
| 5 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1140.51 | +14.05% | 13.96% | 0.464 | 1517.59 | 986.17 | 154.34 | 3.76 | 11.53 | 0 | 124 | FALSE |
| 6 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1132.22 | +13.22% | 14.20% | 0.434 | 1426.03 | 979.23 | 152.99 | 8.19 | 11.31 | 0 | 164 | FALSE |
| 7 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1126.49 | +12.65% | 11.41% | 0.518 | 1345.80 | 972.49 | 153.99 | 2.90 | 9.29 | 0 | 161 | FALSE |
| 8 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1101.69 | +10.17% | 12.68% | 1.000 | 771.36 | 1047.47 | 54.22 | 2.91 | 18.25 | 0 | 134 | FALSE |
| 9 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1084.40 | +8.44% | 7.45% | 1.000 | 11880.70 | 0.00 | 1084.40 | 6.02 | 6.63 | 0 | 0 | FALSE |
| 10 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1029.73 | +2.97% | 9.52% | 1.000 | 2646.99 | 1029.73 | 0.00 | 18.74 | 6.30 | 0 | 24 | FALSE |
| 11 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1000.40 | +0.04% | 1.19% | 1.000 | 346.44 | 1000.40 | 0.00 | 2.06 | 3.63 | 0 | 86 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 994.12 | -0.59% | 17.13% | 1.000 | 753.19 | 939.90 | 54.22 | 7.89 | 15.64 | 2 | 147 | FALSE |
| 13 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 980.34 | -1.97% | 18.84% | 1.000 | 0.00 | 980.34 | 0.00 | 6.52 | 11.73 | 0 | 0 | FALSE |
| 14 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 978.30 | -2.17% | 18.83% | 1.000 | 338.20 | 978.30 | 0.00 | 8.41 | 14.96 | 0 | 108 | FALSE |
| 15 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 959.96 | -4.00% | 19.17% | 1.000 | 269.53 | 959.96 | 0.00 | 12.46 | 16.14 | 0 | 141 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 952.53 | -4.75% | 19.44% | 1.000 | 266.81 | 952.53 | 0.00 | 15.26 | 14.24 | 0 | 131 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 904.70 | -9.53% | 25.34% | 1.000 | 304.60 | 904.70 | 0.00 | 6.59 | 14.05 | 0 | 120 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 856.09 | -14.39% | 31.67% | 1.000 | 290.10 | 856.09 | 0.00 | 6.44 | 11.31 | 0 | 119 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 828.21 | -17.18% | 26.06% | 1.000 | 280.18 | 828.21 | 0.00 | 4.70 | 10.90 | 0 | 116 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 760.17 | -23.98% | 26.67% | 1.000 | 0.00 | 760.17 | 0.00 | 11.34 | 5.10 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 747.02 | -25.30% | 27.14% | 1.000 | 0.00 | 747.02 | 0.00 | 4.75 | 6.18 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 142 | `2026-12-13T20:07:03Z` | 232 | `11427ed8630d637c273ac2f85e6ed14f4d96652fd34a5fe41d87b610d8830113` | 0.5 / 4.352 | [980026](https://mempool.space/block/000000000000000000019d32018752a1fe2573d7976b932fb139a43deb5e7987) | `000000000000000000019d32018752a1fe2573d7976b932fb139a43deb5e7987` |
| 143 | `2026-12-13T21:07:25Z` | 233 | `f6c5ad51d772b91830a39300eed1aa8b021e89879a503ff097bffdb3bbcb80d1` | 0.395 / 4.352 | [980033](https://mempool.space/block/0000000000000000000131b565627ca6529e2167f0e3a0eaee65e3d561f946f5) | `0000000000000000000131b565627ca6529e2167f0e3a0eaee65e3d561f946f5` |
| 144 | `2026-12-13T22:07:17Z` | 234 | `5ad65f768da369814f894c811c58f3e8ce7d3fbeea05579d094413fa2cfc0425` | 0.392 / 0.0 | [980041](https://mempool.space/block/000000000000000000019ecf16120cbca1fcd0ea6eb72e332d9bcd7fd776ec48) | `000000000000000000019ecf16120cbca1fcd0ea6eb72e332d9bcd7fd776ec48` |
| 145 | `2026-12-13T23:07:09Z` | 235 | `21fe9e72f0a5fdbc51b3379bf446ad38019cdb66874f20d4168cc3c79b362978` | 4.359 / 0.694 | [980051](https://mempool.space/block/000000000000000000014e828fd177f5789d6efd0d1a90ee51f3809e99a3b651) | `000000000000000000014e828fd177f5789d6efd0d1a90ee51f3809e99a3b651` |
| 146 | `2026-12-14T00:09:53Z` | 236 | `306bb53d3b3ab3657a4a8e8170b3fcd7714d35b8a8e3b93c132fc7c68eb67cee` | 0.68 / 0.0 | [980059](https://mempool.space/block/000000000000000000008d5ced6dcc5ca66e791b0cfceff17b798848dcccfaf0) | `000000000000000000008d5ced6dcc5ca66e791b0cfceff17b798848dcccfaf0` |
| 147 | `2026-12-14T01:07:11Z` | 237 | `924fe12b15ba7ff00b12354215ea2b1b98276c1f9a67a555c9911f28ed757bf3` | 1.132 / 1.274 | [980070](https://mempool.space/block/000000000000000000009bc3095cc4a2ab79f296628ee9eda5b876ae20339558) | `000000000000000000009bc3095cc4a2ab79f296628ee9eda5b876ae20339558` |
| 148 | `2026-12-14T02:06:57Z` | 238 | `54fc0c8cf407ea94fe8accf0d67497cb8e93c8f55d3b91f8e28d9de0aae9706d` | 3.618 / 0.603 | [980070](https://mempool.space/block/000000000000000000009bc3095cc4a2ab79f296628ee9eda5b876ae20339558) | `000000000000000000009bc3095cc4a2ab79f296628ee9eda5b876ae20339558` |
| 149 | `2026-12-14T03:07:23Z` | 239 | `98f26bd9e351461a3a18767ff166300d8b89d90002eec2d398b5ff49431d8479` | 2.365 / 0.06 | [980077](https://mempool.space/block/00000000000000000000a5cce4bb934d1684a22455af6783289784b3633f10c7) | `00000000000000000000a5cce4bb934d1684a22455af6783289784b3633f10c7` |
| 150 | `2026-12-14T04:07:15Z` | 240 | `1c466caf891ae3cb5efaa7f80e8eb2d968e443f844aab3bfe2fdabc5b72826f5` | 1.12 / 0.062 | [980082](https://mempool.space/block/00000000000000000001f049c6ac9d780d8c4167b42a237210160e609c3d7158) | `00000000000000000001f049c6ac9d780d8c4167b42a237210160e609c3d7158` |
| 151 | `2026-12-14T05:07:07Z` | 241 | `75686dbacdd9c7527b6f2a2b686a2d03a24a522b744ab0c013e6b784e79e9eb0` | 0.137 / 0.348 | [980089](https://mempool.space/block/00000000000000000000a76cd0b7d35b95c0ef1e819943acbc3a7e2d13ba6cfe) | `00000000000000000000a76cd0b7d35b95c0ef1e819943acbc3a7e2d13ba6cfe` |
| 152 | `2026-12-14T06:07:07Z` | 242 | `b493fa7c3e5611bd033769e3f3b18e90049dfd7a13b4c8c0c362bb4aa02315ce` | 1.155 / 0.185 | [980096](https://mempool.space/block/0000000000000000000158f619087b4d7406489f06de26e402004dcee3b74b8b) | `0000000000000000000158f619087b4d7406489f06de26e402004dcee3b74b8b` |
| 153 | `2026-12-14T07:06:54Z` | 243 | `8aeb36872b687be85f64d9d41ddc2316e0a11451fb1a13ff66986ecbc2e61e0a` | 1.346 / 0.579 | [980100](https://mempool.space/block/00000000000000000000954a84ca7540a8b99bce9b20c0322bef42d1a7d15caf) | `00000000000000000000954a84ca7540a8b99bce9b20c0322bef42d1a7d15caf` |
| 154 | `2026-12-14T08:07:09Z` | 244 | `d60045479f22059923abcb5c5679bed2b2eaae75ffae83d8d635537bbc31447a` | 1.513 / 0.86 | [980106](https://mempool.space/block/000000000000000000004b4fb75c715fcc6e909a44c643682fd527a7b84f7d3e) | `000000000000000000004b4fb75c715fcc6e909a44c643682fd527a7b84f7d3e` |
| 155 | `2026-12-14T09:06:58Z` | 245 | `887d3ba8a27530e3c9669cefb767579c4c221f9db8b8465d405078f5617a394e` | 1.344 / 0.269 | [980111](https://mempool.space/block/000000000000000000012477e48ec4fa255635bed5db1217a76979e342adce21) | `000000000000000000012477e48ec4fa255635bed5db1217a76979e342adce21` |
| 156 | `2026-12-14T10:06:59Z` | 246 | `35996007fd91058339ada77c9109e7c75f4331bd2d73072c29022f326ea6f40c` | 0.825 / 0.405 | [980118](https://mempool.space/block/000000000000000000019316a55ea5fde4f9632c6317d7017f482e23c250294d) | `000000000000000000019316a55ea5fde4f9632c6317d7017f482e23c250294d` |
| 157 | `2026-12-14T11:07:05Z` | 247 | `41ac1e369bf0588b82a572a4b778d58f60475b39653e15c6aa21b47fa85bedd8` | 0.713 / 0.376 | [980124](https://mempool.space/block/00000000000000000001ccc82e8adec1ffcc68bc9346e9ec223c0ba8791d8194) | `00000000000000000001ccc82e8adec1ffcc68bc9346e9ec223c0ba8791d8194` |
| 158 | `2026-12-14T12:07:24Z` | 248 | `4abd635d04d5fa39ceed659f45bfc45f0736599d02a683242f9b9cce55180b7f` | 1.655 / 0.967 | [980132](https://mempool.space/block/00000000000000000001ffde33f06cafe85850255bfec559fd469dd0cb3ae1df) | `00000000000000000001ffde33f06cafe85850255bfec559fd469dd0cb3ae1df` |
| 159 | `2026-12-14T13:07:10Z` | 249 | `8929f619f475119f2e4a98b4bf9596413a007e60ef42c2f51cf381e752375967` | 0.939 / 0.347 | [980137](https://mempool.space/block/000000000000000000006fe8d6f66e911ebee1ac451ebd6b3bc39c8763886276) | `000000000000000000006fe8d6f66e911ebee1ac451ebd6b3bc39c8763886276` |
| 160 | `2026-12-14T14:07:03Z` | 250 | `8927c6bf423f05e389258affeace5fb78ce9b20ec62381490506c9d2b404ad88` | 0.958 / 0.479 | [980149](https://mempool.space/block/000000000000000000009485c08ac05a175854c4603521587d3c22de0d4f539b) | `000000000000000000009485c08ac05a175854c4603521587d3c22de0d4f539b` |
| 161 | `2026-12-14T15:06:52Z` | 251 | `08bf6c004b3cd9747a8388b870248f45f6400dbc71c07156ab4170606c78a755` | 1.005 / 0.537 | [980155](https://mempool.space/block/00000000000000000000150039fdf225fd7d561a43f7c17001c2081e88930d3a) | `00000000000000000000150039fdf225fd7d561a43f7c17001c2081e88930d3a` |
| 162 | `2026-12-14T16:07:20Z` | 252 | `4590dad3efa87c8a4fdf6ad77b68a68535bdc37935adba92f0d5de17269a0e69` | 1.487 / 0.419 | [980165](https://mempool.space/block/00000000000000000000f62646031ba8bcd759965d9f33c93d927f2be82fb5c8) | `00000000000000000000f62646031ba8bcd759965d9f33c93d927f2be82fb5c8` |
| 163 | `2026-12-14T17:07:12Z` | 253 | `fff231ed27bdb78328b828c69da53870bf7585e110c2e372e8988a5ca0cafb73` | 3.062 / 0.326 | [980165](https://mempool.space/block/00000000000000000000f62646031ba8bcd759965d9f33c93d927f2be82fb5c8) | `00000000000000000000f62646031ba8bcd759965d9f33c93d927f2be82fb5c8` |
| 164 | `2026-12-14T18:07:08Z` | 254 | `4e2e4a14c707618fab30a7444baf97dae514ee8b6d5b331991fd910a6a935010` | 4.406 / 0.382 | [980172](https://mempool.space/block/000000000000000000006de3cc5ca7aa433c15adb2ae6ab58c4fa50a7d137b27) | `000000000000000000006de3cc5ca7aa433c15adb2ae6ab58c4fa50a7d137b27` |
| 165 | `2026-12-14T19:07:12Z` | 255 | `0b925840c697ec6bc216020c34b578592c2f058ac592f36cbac22f9973b83dcd` | 1.648 / 0.161 | [980181](https://mempool.space/block/00000000000000000000f5b55ef7c1af42fd42356ded92f06c1f326b56e1a17b) | `00000000000000000000f5b55ef7c1af42fd42356ded92f06c1f326b56e1a17b` |
| 166 | `2026-12-14T20:06:59Z` | 256 | `b287d088edb1c60351b4bf42279a19afcf89f87b19cf458c58d0589b80c87a7a` | 2.754 / 0.062 | pending | `stamped_to_ots_calendars_pending_block` |


