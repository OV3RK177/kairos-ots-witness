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
| Seals & Decisions Anchored | `172` Merkle seals (`172` BTC-confirmed), `262` hourly decisions, `14` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=172`) | Merkle `82cf47d0ca77e20c22644c73f30f43b56c5f44b685914b57f5326db5641e9bc0` -> BTC Block [980214](https://mempool.space/block/000000000000000000001d636073f11739dcc03f84ecf92dba481988ecf10b0e) (`000000000000000000001d636073f11739dcc03f84ecf92dba481988ecf10b0e`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `262` (`2026-12-15T02:07:09+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1172.35 | +17.23% | 13.17% | 0.549 | 1176.83 | 1172.35 | 0.00 | 2.82 | 10.64 | 0 | 173 | FALSE |
| 2 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1160.75 | +16.08% | 14.49% | 1.000 | 2376.43 | 1160.75 | 0.00 | 6.45 | 21.77 | 0 | 160 | FALSE |
| 3 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1156.66 | +15.67% | 13.96% | 0.583 | 2497.78 | 1002.18 | 154.48 | 4.16 | 11.65 | 0 | 137 | FALSE |
| 4 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1155.96 | +15.60% | 13.77% | 1.000 | 3117.75 | 1101.63 | 54.33 | 6.50 | 21.13 | 0 | 122 | FALSE |
| 5 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1149.68 | +14.97% | 13.54% | 1.000 | 3103.22 | 1095.72 | 53.96 | 12.02 | 19.99 | 0 | 123 | FALSE |
| 6 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1146.37 | +14.64% | 14.20% | 0.543 | 2332.08 | 993.31 | 153.06 | 9.08 | 11.42 | 0 | 189 | FALSE |
| 7 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1141.13 | +14.11% | 11.41% | 0.641 | 2185.72 | 987.02 | 154.11 | 3.24 | 9.39 | 0 | 185 | FALSE |
| 8 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1102.07 | +10.21% | 12.68% | 1.000 | 862.33 | 1047.74 | 54.33 | 3.06 | 18.31 | 0 | 146 | FALSE |
| 9 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1086.65 | +8.67% | 7.45% | 1.000 | 17243.22 | 0.00 | 1086.65 | 6.77 | 7.82 | 0 | 0 | FALSE |
| 10 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1022.73 | +2.27% | 9.74% | 1.000 | 3243.71 | 1022.73 | 0.00 | 20.36 | 6.22 | 0 | 28 | FALSE |
| 11 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1002.05 | +0.20% | 1.19% | 1.000 | 433.33 | 1002.05 | 0.00 | 2.28 | 3.67 | 0 | 95 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 966.55 | -3.35% | 17.13% | 1.000 | 2729.46 | 912.22 | 54.33 | 8.88 | 15.70 | 2 | 165 | FALSE |
| 13 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 954.47 | -4.55% | 18.84% | 1.000 | 1200.37 | 954.47 | 0.00 | 7.07 | 11.69 | 0 | 0 | FALSE |
| 14 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 954.09 | -4.59% | 18.83% | 1.000 | 1575.00 | 954.09 | 0.00 | 9.18 | 14.95 | 0 | 118 | FALSE |
| 15 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 928.26 | -7.17% | 19.44% | 1.000 | 1487.76 | 928.26 | 0.00 | 16.68 | 14.24 | 0 | 146 | FALSE |
| 16 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 914.16 | -8.58% | 19.17% | 1.000 | 2461.38 | 914.16 | 0.00 | 14.78 | 16.10 | 0 | 153 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 871.74 | -12.83% | 25.34% | 1.000 | 1910.18 | 871.74 | 0.00 | 7.52 | 14.03 | 0 | 138 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 840.10 | -15.99% | 31.67% | 1.000 | 1103.47 | 840.10 | 0.00 | 6.99 | 11.31 | 0 | 138 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 812.72 | -18.73% | 26.06% | 1.000 | 1067.93 | 812.72 | 0.00 | 5.23 | 10.90 | 0 | 134 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 752.31 | -24.77% | 26.67% | 1.000 | 354.09 | 752.31 | 0.00 | 11.67 | 5.09 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 741.89 | -25.81% | 27.14% | 1.000 | 238.22 | 741.89 | 0.00 | 4.86 | 6.18 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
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
| 166 | `2026-12-14T20:06:59Z` | 256 | `b287d088edb1c60351b4bf42279a19afcf89f87b19cf458c58d0589b80c87a7a` | 2.754 / 0.062 | [980184](https://mempool.space/block/00000000000000000000f3a4efb84905bc881230943e4e0165cb4a78045c7f21) | `00000000000000000000f3a4efb84905bc881230943e4e0165cb4a78045c7f21` |
| 167 | `2026-12-14T21:06:58Z` | 257 | `e1fc6c475b52057a2fa61fca539b6732f6a319a92b89811e3ede836d85491fd1` | 3.024 / 0.14 | [980192](https://mempool.space/block/000000000000000000000499d7fd3d9030be7dc9297762f7f404eb208f6feab0) | `000000000000000000000499d7fd3d9030be7dc9297762f7f404eb208f6feab0` |
| 168 | `2026-12-14T22:07:17Z` | 258 | `049e4df2a8563093d588299f52f768323543b7ddea89fd38e0eeefe34bbea6ea` | 2.176 / 0.031 | [980194](https://mempool.space/block/0000000000000000000080304867389ccf0cc0fbacc11efa1e03898f7665ec9a) | `0000000000000000000080304867389ccf0cc0fbacc11efa1e03898f7665ec9a` |
| 169 | `2026-12-14T23:07:08Z` | 259 | `845d04483cc5147c5dc14d2a8ecbb06df94ee6f8a520002a04e60b5b480cdae7` | 2.423 / 0.808 | [980199](https://mempool.space/block/000000000000000000001b239486395f98a0262233492ed59eb474b3083d9cf6) | `000000000000000000001b239486395f98a0262233492ed59eb474b3083d9cf6` |
| 170 | `2026-12-15T00:09:29Z` | 260 | `bb3436e3e872b2ada712f2a97b436d85cc175d6a6401d886705cbee46efbbb16` | 1.395 / 0.069 | [980204](https://mempool.space/block/0000000000000000000046aa6c385a360147ab82b011d8dd72272c34e76e21d0) | `0000000000000000000046aa6c385a360147ab82b011d8dd72272c34e76e21d0` |
| 171 | `2026-12-15T01:07:17Z` | 261 | `fa624f5cf90d6ef3321cabf93628660d7a199c818d5bd291e58e621506fcc15c` | 1.896 / 0.277 | [980211](https://mempool.space/block/00000000000000000001ec80e5f3b3037b1c9aab2d277236578a3e773aa6d235) | `00000000000000000001ec80e5f3b3037b1c9aab2d277236578a3e773aa6d235` |
| 172 | `2026-12-15T02:07:14Z` | 262 | `82cf47d0ca77e20c22644c73f30f43b56c5f44b685914b57f5326db5641e9bc0` | 0.52 / 0.12 | [980214](https://mempool.space/block/000000000000000000001d636073f11739dcc03f84ecf92dba481988ecf10b0e) | `000000000000000000001d636073f11739dcc03f84ecf92dba481988ecf10b0e` |


