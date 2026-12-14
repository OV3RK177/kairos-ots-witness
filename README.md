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
| Seals & Decisions Anchored | `152` Merkle seals (`151` BTC-confirmed), `242` hourly decisions, `14` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=151`) | Merkle `75686dbacdd9c7527b6f2a2b686a2d03a24a522b744ab0c013e6b784e79e9eb0` -> BTC Block [980089](https://mempool.space/block/00000000000000000000a76cd0b7d35b95c0ef1e819943acbc3a7e2d13ba6cfe) (`00000000000000000000a76cd0b7d35b95c0ef1e819943acbc3a7e2d13ba6cfe`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `242` (`2026-12-14T06:07:01+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1199.15 | +19.91% | 14.49% | 1.000 | 228.53 | 1199.15 | 0.00 | 5.22 | 21.77 | 0 | 149 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1191.34 | +19.13% | 13.77% | 1.000 | 800.99 | 1138.05 | 53.29 | 5.29 | 21.07 | 0 | 111 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1186.46 | +18.65% | 13.54% | 1.000 | 794.89 | 1133.50 | 52.96 | 9.62 | 19.93 | 0 | 117 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1145.31 | +14.53% | 13.17% | 0.441 | 728.52 | 1145.31 | 0.00 | 2.52 | 10.49 | 0 | 150 | FALSE |
| 5 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1126.49 | +12.65% | 13.96% | 0.464 | 1539.30 | 973.34 | 153.15 | 3.76 | 11.41 | 0 | 124 | FALSE |
| 6 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1119.15 | +11.91% | 14.20% | 0.434 | 1446.23 | 967.29 | 151.86 | 8.19 | 11.20 | 0 | 164 | FALSE |
| 7 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1113.98 | +11.40% | 11.41% | 0.518 | 1365.18 | 961.04 | 152.94 | 2.90 | 9.18 | 0 | 161 | FALSE |
| 8 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1102.77 | +10.28% | 12.68% | 1.000 | 776.10 | 1049.49 | 53.29 | 2.91 | 18.24 | 0 | 134 | FALSE |
| 9 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1065.73 | +6.57% | 7.45% | 1.000 | 11880.70 | 0.00 | 1065.73 | 6.02 | 6.63 | 0 | 0 | FALSE |
| 10 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1034.54 | +3.45% | 9.52% | 1.000 | 2729.92 | 1034.54 | 0.00 | 18.74 | 6.68 | 0 | 24 | FALSE |
| 11 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 998.16 | -0.18% | 1.19% | 1.000 | 357.65 | 998.16 | 0.00 | 2.06 | 3.63 | 0 | 86 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 994.98 | -0.50% | 17.13% | 1.000 | 757.44 | 941.69 | 53.29 | 7.89 | 15.64 | 2 | 147 | FALSE |
| 13 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 980.34 | -1.97% | 18.84% | 1.000 | 0.00 | 980.34 | 0.00 | 6.52 | 11.73 | 0 | 0 | FALSE |
| 14 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 976.12 | -2.39% | 18.83% | 1.000 | 349.16 | 976.12 | 0.00 | 8.41 | 14.97 | 0 | 108 | FALSE |
| 15 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 958.63 | -4.14% | 19.17% | 1.000 | 277.47 | 958.63 | 0.00 | 12.46 | 16.13 | 0 | 141 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 951.19 | -4.88% | 19.44% | 1.000 | 274.70 | 951.19 | 0.00 | 15.26 | 14.23 | 0 | 131 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 902.47 | -9.75% | 25.34% | 1.000 | 314.49 | 902.47 | 0.00 | 6.59 | 14.06 | 0 | 120 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 854.00 | -14.60% | 31.67% | 1.000 | 299.53 | 854.00 | 0.00 | 6.44 | 11.31 | 0 | 119 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 826.21 | -17.38% | 26.06% | 1.000 | 289.30 | 826.21 | 0.00 | 4.70 | 10.90 | 0 | 116 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 760.17 | -23.98% | 26.67% | 1.000 | 0.00 | 760.17 | 0.00 | 11.34 | 5.10 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 747.02 | -25.30% | 27.14% | 1.000 | 0.00 | 747.02 | 0.00 | 4.75 | 6.18 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 128 | `2026-12-13T06:07:05Z` | 218 | `367adde61917f587637b8b16ba21fe3b46bedeeb83cc2cb4a3deb879711fa145` | 1.004 / 4.352 | [979939](https://mempool.space/block/00000000000000000000ec0b7967197f2ae9aa2165f6e8949e5f3c9808832aa9) | `00000000000000000000ec0b7967197f2ae9aa2165f6e8949e5f3c9808832aa9` |
| 129 | `2026-12-13T07:07:22Z` | 219 | `378224b46b5a2f09421850319cdd87c00cbdac3cbba30326b6598b692331a738` | 0.483 / 4.352 | [979942](https://mempool.space/block/000000000000000000015304a11e150706f32b6f390b3d80be7e5149ecb335b6) | `000000000000000000015304a11e150706f32b6f390b3d80be7e5149ecb335b6` |
| 130 | `2026-12-13T08:07:02Z` | 220 | `54980a5fdd5f6399b15ec37c78a0fe39708666c6e0240efc98e4ac1e5dbcf10d` | 0.933 / 4.352 | [979954](https://mempool.space/block/00000000000000000001a1be8401fc1860518166537045c75ca00ee58011c63e) | `00000000000000000001a1be8401fc1860518166537045c75ca00ee58011c63e` |
| 131 | `2026-12-13T09:07:12Z` | 221 | `a10216bbbb2ba1dc8f92fb5c1d2cf16425f53762629dcfcc53d50a442bb43084` | 1.99 / 4.352 | [979958](https://mempool.space/block/000000000000000000006cbb4a52bb3440d077a6200df6bfcc8ba88d56f9ce80) | `000000000000000000006cbb4a52bb3440d077a6200df6bfcc8ba88d56f9ce80` |
| 132 | `2026-12-13T10:07:31Z` | 222 | `4d1d92d46f97e491b5ba0df734b553fdfbd02e6cd789ecba8a6f16fc37d62ee5` | 1.502 / 4.352 | [979963](https://mempool.space/block/000000000000000000019af4770b966e6839930146e762426aa0554de1aa7c89) | `000000000000000000019af4770b966e6839930146e762426aa0554de1aa7c89` |
| 133 | `2026-12-13T11:07:10Z` | 223 | `630ddc327b4ea39fb6662fe60fd9ae1ffe23b998a59be211253cb721e3e3b214` | 0.89 / 4.352 | [979971](https://mempool.space/block/00000000000000000001a157917f0df8637a3cf6fd6334da39fa744092d958af) | `00000000000000000001a157917f0df8637a3cf6fd6334da39fa744092d958af` |
| 134 | `2026-12-13T12:07:22Z` | 224 | `1ee282de27a0b2fc3506bbf82b6ca01e2af0bf84cf2262022404d452a2c1df25` | 2.723 / 4.352 | [979977](https://mempool.space/block/0000000000000000000129978fe48e6153d1829b2468258b65ad4739bf15ac43) | `0000000000000000000129978fe48e6153d1829b2468258b65ad4739bf15ac43` |
| 135 | `2026-12-13T13:07:11Z` | 225 | `f59c431203ec203dd1f8cecc9ffefbc2728a08da38a62bc6fbfdda9de7e34778` | 0.222 / 4.352 | [979983](https://mempool.space/block/00000000000000000000d734834831ae650788454f83d0f83d2ac783358658c5) | `00000000000000000000d734834831ae650788454f83d0f83d2ac783358658c5` |
| 136 | `2026-12-13T14:06:59Z` | 226 | `387a821efa151e879c072c004e0e48765e9d20fc28f36ba4adfc6dc06d748869` | 0.605 / 4.352 | [979987](https://mempool.space/block/00000000000000000001dc0f8ec36b63126d76fc463c6732149cbe99e0441876) | `00000000000000000001dc0f8ec36b63126d76fc463c6732149cbe99e0441876` |
| 137 | `2026-12-13T15:07:27Z` | 227 | `a1673dc9cf7ca8d04cd965432df5030e0f2b2d4446555e5609e69e2d5b9c9b0f` | 1.253 / 4.352 | [979994](https://mempool.space/block/000000000000000000001318a8f0cb1a6f47151f0331bd5a650010067ef80947) | `000000000000000000001318a8f0cb1a6f47151f0331bd5a650010067ef80947` |
| 138 | `2026-12-13T16:07:10Z` | 228 | `79b1b330fc6cc3347218b0e85d93eb48bd947a0348521f83e20a25a68cf2fb10` | 0.867 / 4.352 | [980002](https://mempool.space/block/0000000000000000000210db8eb7db8c71ec822106f01dd1491f5ade12a28703) | `0000000000000000000210db8eb7db8c71ec822106f01dd1491f5ade12a28703` |
| 139 | `2026-12-13T17:07:07Z` | 229 | `c72a3521808f2f179706b292ae29293a9ab995173e8e5d7d86b80d657217c414` | 2.311 / 4.352 | [980004](https://mempool.space/block/000000000000000000013d855833decf30c85cb386567f790115683e829ebd9f) | `000000000000000000013d855833decf30c85cb386567f790115683e829ebd9f` |
| 140 | `2026-12-13T18:07:25Z` | 230 | `e3156048232dd9387572dee956f639d7f6a191fb2b0baacb19b86bd809384442` | 0.418 / 4.352 | [980011](https://mempool.space/block/00000000000000000000afddff2dfb2c86f1a8ee80146bdbbabadb4dc8df75a5) | `00000000000000000000afddff2dfb2c86f1a8ee80146bdbbabadb4dc8df75a5` |
| 141 | `2026-12-13T19:07:16Z` | 231 | `1c0e754c31b7bb02d36c84199ffdff9fe53231f8ece24be4e409ab31f5028c1c` | 2.516 / 4.352 | [980018](https://mempool.space/block/000000000000000000017ff5ba10892a515ad971189f16f80729fcf7be6f0633) | `000000000000000000017ff5ba10892a515ad971189f16f80729fcf7be6f0633` |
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
| 152 | `2026-12-14T06:07:07Z` | 242 | `b493fa7c3e5611bd033769e3f3b18e90049dfd7a13b4c8c0c362bb4aa02315ce` | 1.155 / 0.185 | pending | `stamped_to_ots_calendars_pending_block` |


