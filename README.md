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
| Seals & Decisions Anchored | `191` Merkle seals (`189` BTC-confirmed), `280` hourly decisions, `15` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=189`) | Merkle `9535636806c1ebc316c3d86d247657cc1efd8607ccf3b8686fae213389de033b` -> BTC Block [980313](https://mempool.space/block/000000000000000000010ca4e42edc76b8a5660ff96529ffcb48e5be240ccb31) (`000000000000000000010ca4e42edc76b8a5660ff96529ffcb48e5be240ccb31`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `280` (`2026-12-15T20:07:07+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1234.16 | +23.42% | 14.49% | 1.000 | 0.14 | 1234.16 | 0.00 | 6.83 | 21.78 | 0 | 190 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1225.58 | +22.56% | 13.77% | 1.000 | 862.29 | 1171.29 | 54.29 | 6.87 | 21.13 | 0 | 148 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1218.60 | +21.86% | 13.54% | 1.000 | 856.81 | 1164.69 | 53.91 | 12.75 | 19.99 | 0 | 136 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1152.10 | +15.21% | 13.17% | 0.479 | 1047.04 | 1152.10 | 0.00 | 2.86 | 10.82 | 0 | 178 | FALSE |
| 5 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1134.77 | +13.48% | 13.96% | 0.513 | 2365.21 | 980.36 | 154.41 | 4.20 | 11.85 | 0 | 139 | FALSE |
| 6 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1126.06 | +12.61% | 14.20% | 0.474 | 2202.44 | 973.06 | 153.00 | 9.16 | 11.61 | 0 | 196 | FALSE |
| 7 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1119.95 | +11.99% | 11.41% | 0.513 | 1979.95 | 965.89 | 154.06 | 3.34 | 9.57 | 0 | 185 | FALSE |
| 8 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1102.02 | +10.20% | 12.68% | 1.000 | 862.33 | 1047.74 | 54.29 | 3.06 | 18.31 | 0 | 185 | FALSE |
| 9 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1085.75 | +8.58% | 7.45% | 1.000 | 17243.22 | 0.00 | 1085.75 | 6.77 | 7.82 | 0 | 0 | FALSE |
| 10 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1025.25 | +2.52% | 19.17% | 1.000 | 402.08 | 1025.25 | 0.00 | 16.80 | 16.20 | 0 | 153 | FALSE |
| 11 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1023.60 | +2.36% | 17.13% | 1.000 | 900.94 | 969.31 | 54.29 | 9.18 | 15.71 | 2 | 204 | FALSE |
| 12 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1021.46 | +2.15% | 18.84% | 1.000 | 0.00 | 1021.46 | 0.00 | 7.64 | 11.66 | 0 | 0 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1015.94 | +1.59% | 18.83% | 1.000 | 437.03 | 1015.94 | 0.00 | 9.75 | 15.06 | 0 | 118 | FALSE |
| 14 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 996.97 | -0.30% | 1.25% | 1.000 | 440.34 | 996.97 | 0.00 | 2.28 | 3.80 | 0 | 95 | FALSE |
| 15 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 995.97 | -0.40% | 11.98% | 1.000 | 3300.03 | 995.97 | 0.00 | 20.36 | 6.53 | 0 | 28 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 987.60 | -1.24% | 19.44% | 1.000 | 379.28 | 987.60 | 0.00 | 17.78 | 14.35 | 0 | 146 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 956.83 | -4.32% | 25.34% | 1.000 | 334.87 | 956.83 | 0.00 | 8.29 | 14.11 | 0 | 138 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 881.66 | -11.83% | 31.67% | 1.000 | 315.98 | 881.66 | 0.00 | 7.39 | 11.40 | 0 | 138 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 852.93 | -14.71% | 26.06% | 1.000 | 306.06 | 852.93 | 0.00 | 5.62 | 11.00 | 0 | 134 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 771.89 | -22.81% | 26.67% | 1.000 | 0.00 | 771.89 | 0.00 | 12.00 | 5.08 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 755.20 | -24.48% | 27.14% | 1.000 | 0.00 | 755.20 | 0.00 | 4.97 | 6.17 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 167 | `2026-12-14T21:06:58Z` | 257 | `e1fc6c475b52057a2fa61fca539b6732f6a319a92b89811e3ede836d85491fd1` | 3.024 / 0.14 | [980192](https://mempool.space/block/000000000000000000000499d7fd3d9030be7dc9297762f7f404eb208f6feab0) | `000000000000000000000499d7fd3d9030be7dc9297762f7f404eb208f6feab0` |
| 168 | `2026-12-14T22:07:17Z` | 258 | `049e4df2a8563093d588299f52f768323543b7ddea89fd38e0eeefe34bbea6ea` | 2.176 / 0.031 | [980194](https://mempool.space/block/0000000000000000000080304867389ccf0cc0fbacc11efa1e03898f7665ec9a) | `0000000000000000000080304867389ccf0cc0fbacc11efa1e03898f7665ec9a` |
| 169 | `2026-12-14T23:07:08Z` | 259 | `845d04483cc5147c5dc14d2a8ecbb06df94ee6f8a520002a04e60b5b480cdae7` | 2.423 / 0.808 | [980199](https://mempool.space/block/000000000000000000001b239486395f98a0262233492ed59eb474b3083d9cf6) | `000000000000000000001b239486395f98a0262233492ed59eb474b3083d9cf6` |
| 170 | `2026-12-15T00:09:29Z` | 260 | `bb3436e3e872b2ada712f2a97b436d85cc175d6a6401d886705cbee46efbbb16` | 1.395 / 0.069 | [980204](https://mempool.space/block/0000000000000000000046aa6c385a360147ab82b011d8dd72272c34e76e21d0) | `0000000000000000000046aa6c385a360147ab82b011d8dd72272c34e76e21d0` |
| 171 | `2026-12-15T01:07:17Z` | 261 | `fa624f5cf90d6ef3321cabf93628660d7a199c818d5bd291e58e621506fcc15c` | 1.896 / 0.277 | [980211](https://mempool.space/block/00000000000000000001ec80e5f3b3037b1c9aab2d277236578a3e773aa6d235) | `00000000000000000001ec80e5f3b3037b1c9aab2d277236578a3e773aa6d235` |
| 172 | `2026-12-15T02:07:14Z` | 262 | `82cf47d0ca77e20c22644c73f30f43b56c5f44b685914b57f5326db5641e9bc0` | 0.52 / 0.12 | [980214](https://mempool.space/block/000000000000000000001d636073f11739dcc03f84ecf92dba481988ecf10b0e) | `000000000000000000001d636073f11739dcc03f84ecf92dba481988ecf10b0e` |
| 173 | `2026-12-15T03:07:05Z` | 263 | `28862a23bdccbbf194469649bd002392f2dbc105bab0cf0fad8830dd6b357966` | 0.277 / 0.093 | [980227](https://mempool.space/block/00000000000000000000d4a4b9a2614cb10a392de756e084277bf408adc9f3fd) | `00000000000000000000d4a4b9a2614cb10a392de756e084277bf408adc9f3fd` |
| 174 | `2026-12-15T04:07:01Z` | 264 | `5e12f3333bdbdba91b5904c105219e84294ba9b48dcbeb1ae0037e6f0b0f9287` | 1.563 / 0.093 | [980232](https://mempool.space/block/00000000000000000001b5de533be00089a9962e1c60df2d32feada46b8cdde5) | `00000000000000000001b5de533be00089a9962e1c60df2d32feada46b8cdde5` |
| 175 | `2026-12-15T05:07:23Z` | 265 | `beef89477c8fa48f4f888c47f600e77b93f45e33e6d7940f47c31d8181d089e0` | 2.448 / 0.216 | [980238](https://mempool.space/block/0000000000000000000117b4d813f0070ae7d88dc1fd20c53d504be9007826a1) | `0000000000000000000117b4d813f0070ae7d88dc1fd20c53d504be9007826a1` |
| 176 | `2026-12-15T06:07:11Z` | 266 | `dba2bc7759e64b32a8d3dbd042930b4c4c988f20862e8a8245393e230d3e3502` | 1.411 / 0.186 | [980245](https://mempool.space/block/00000000000000000000d9a2fc2572469f56f4350d856126804e0608a907fed7) | `00000000000000000000d9a2fc2572469f56f4350d856126804e0608a907fed7` |
| 177 | `2026-12-15T07:07:03Z` | 267 | `465748c411eae298fc16e5767658563f504f5899da548da072d4f88c6f19460e` | 4.052 / 0.173 | [980248](https://mempool.space/block/00000000000000000001730a3dddda030b7ea1d2c5d4e0236feebdca7c9f9e4b) | `00000000000000000001730a3dddda030b7ea1d2c5d4e0236feebdca7c9f9e4b` |
| 178 | `2026-12-15T08:06:54Z` | 268 | `5ea16241b0bc3fa2bb10cde65bf712566b7a065d1ca8e8f567de7f14035eb195` | 3.863 / 0.299 | [980255](https://mempool.space/block/00000000000000000000f25fbd124361a993f8bfdd70a7d7b49ad8602ecb5d49) | `00000000000000000000f25fbd124361a993f8bfdd70a7d7b49ad8602ecb5d49` |
| 179 | `2026-12-15T09:07:10Z` | 269 | `29a6e6989b072136bad9a3ecc1b298ad62623fe36dc8f7059a6757177774c2d1` | 1.633 / 0.109 | [980264](https://mempool.space/block/000000000000000000008bea8c226c7e3fd5da05af74be060cb7c0d6d413a924) | `000000000000000000008bea8c226c7e3fd5da05af74be060cb7c0d6d413a924` |
| 180 | `2026-12-15T10:07:01Z` | 270 | `9b7dd9ba70483925901b2e735fc215dbc99db4fcded4c354b397b571a729e7ea` | 1.11 / 0.107 | [980269](https://mempool.space/block/00000000000000000001f08b66cacb11658c5657ba15daa284a7121529dc32f3) | `00000000000000000001f08b66cacb11658c5657ba15daa284a7121529dc32f3` |
| 181 | `2026-12-15T11:06:50Z` | 271 | `2432555c997257638858d2c967081e6e9210d51d2eaeae0375f8d8158b47206e` | 0.581 / 0.06 | [980275](https://mempool.space/block/00000000000000000000b5b57647f3928a5a7ac5d2b48021658a560c1f437dd1) | `00000000000000000000b5b57647f3928a5a7ac5d2b48021658a560c1f437dd1` |
| 182 | `2026-12-15T12:07:11Z` | 272 | `6872c52271d7e2d658d39bc558adcc10b4cae7e42e8f72f8ebe6bd5c66167b05` | 1.627 / 0.257 | [980275](https://mempool.space/block/00000000000000000000b5b57647f3928a5a7ac5d2b48021658a560c1f437dd1) | `00000000000000000000b5b57647f3928a5a7ac5d2b48021658a560c1f437dd1` |
| 183 | `2026-12-15T13:07:03Z` | 273 | `26c0f0a44b4b758acf86991615403f30fc2c8121fde97261195d562188e4ac45` | 1.705 / 0.186 | [980284](https://mempool.space/block/00000000000000000000f140043ee28de7fd5eed4770ec8d8bb43cba8a38cba6) | `00000000000000000000f140043ee28de7fd5eed4770ec8d8bb43cba8a38cba6` |
| 184 | `2026-12-15T14:07:08Z` | 274 | `ff85fa308d4a229a02b6b7c2a5a7ea5105642ebee7c34ef61b99487b5ab532a6` | 1.932 / 0.326 | [980284](https://mempool.space/block/00000000000000000000f140043ee28de7fd5eed4770ec8d8bb43cba8a38cba6) | `00000000000000000000f140043ee28de7fd5eed4770ec8d8bb43cba8a38cba6` |
| 185 | `2026-12-15T15:06:57Z` | 275 | `6c36220b1d65e4467de53b149f6814106a677933267a8fbdaba83c6be696f7bc` | 1.784 / 0.326 | [980292](https://mempool.space/block/000000000000000000019ffd90a479ecf80d65298ecd78f0bc9420b5e7c75a64) | `000000000000000000019ffd90a479ecf80d65298ecd78f0bc9420b5e7c75a64` |
| 186 | `2026-12-15T16:07:20Z` | 276 | `97f9d62cdca4068815f0313e77d7af14524c84ca52af1c4f4bc5c2061835a235` | 2.665 / 0.119 | [980298](https://mempool.space/block/0000000000000000000072010c42cfebd88e52eb556e4b59223caf0734a08d50) | `0000000000000000000072010c42cfebd88e52eb556e4b59223caf0734a08d50` |
| 187 | `2026-12-15T17:06:59Z` | 277 | `da06e410b8112d18b3143b0c6210c5d2830d8b779a1ddc46b431d826f6dce3c0` | 3.109 / 0.258 | [980302](https://mempool.space/block/00000000000000000002088f06081a9f0e90ed2f6a7f305a237c675dd9017d03) | `00000000000000000002088f06081a9f0e90ed2f6a7f305a237c675dd9017d03` |
| 188 | `2026-12-15T18:07:05Z` | 278 | `a0cabf0ad80123c5ab9a93935e8525acc472b84791ab76c337ae07ef0c8b886c` | 19.697 / 0.321 | [980313](https://mempool.space/block/000000000000000000010ca4e42edc76b8a5660ff96529ffcb48e5be240ccb31) | `000000000000000000010ca4e42edc76b8a5660ff96529ffcb48e5be240ccb31` |
| 189 | `2026-12-15T19:07:00Z` | 279 | `9535636806c1ebc316c3d86d247657cc1efd8607ccf3b8686fae213389de033b` | 7.171 / 0.119 | [980313](https://mempool.space/block/000000000000000000010ca4e42edc76b8a5660ff96529ffcb48e5be240ccb31) | `000000000000000000010ca4e42edc76b8a5660ff96529ffcb48e5be240ccb31` |
| 190 | `2026-12-15T19:30:44Z` | 279 | `f7ca7a263c7fb8f0b85ab263f25b260a7e42dfa97ed78ddbd9e8e8889972d4f5` | 107.681 / 3.693 | pending | `stamped_to_ots_calendars_pending_block` |
| 191 | `2026-12-15T20:07:13Z` | 280 | `791ab18b5a74fbde66bc67eef41e4c252663418a9984c4c05672d6e4d45c55eb` | 2.52 / 0.418 | pending | `stamped_to_ots_calendars_pending_block` |


