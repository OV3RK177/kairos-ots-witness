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
| Seals & Decisions Anchored | `199` Merkle seals (`198` BTC-confirmed), `288` hourly decisions, `15` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=198`) | Merkle `b4940014d2eb4037aaa62b4799fa1106dad6f8772f40aa4b1689b82f65e5bfbe` -> BTC Block [980362](https://mempool.space/block/00000000000000000000ea18c6086728b357518c61d7443cd25863f37138cd9a) (`00000000000000000000ea18c6086728b357518c61d7443cd25863f37138cd9a`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `288` (`2026-12-16T04:07:15+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1234.16 | +23.42% | 14.49% | 1.000 | 0.13 | 1234.16 | 0.00 | 6.83 | 21.78 | 0 | 211 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1226.75 | +22.68% | 13.77% | 1.000 | 638.60 | 1171.30 | 55.46 | 6.90 | 21.20 | 0 | 162 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1219.73 | +21.97% | 13.54% | 1.000 | 634.07 | 1164.69 | 55.04 | 12.82 | 20.06 | 0 | 143 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1158.78 | +15.88% | 13.17% | 0.494 | 1029.47 | 1158.78 | 0.00 | 3.08 | 11.01 | 0 | 192 | FALSE |
| 5 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1143.80 | +14.38% | 13.96% | 0.535 | 2074.59 | 987.69 | 156.11 | 4.50 | 12.16 | 0 | 148 | FALSE |
| 6 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1133.78 | +13.38% | 14.20% | 0.492 | 1913.55 | 979.23 | 154.54 | 9.83 | 11.89 | 0 | 213 | FALSE |
| 7 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1126.52 | +12.65% | 11.41% | 0.650 | 1866.78 | 971.01 | 155.51 | 3.56 | 9.82 | 0 | 196 | FALSE |
| 8 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1109.22 | +10.92% | 7.45% | 1.000 | 12769.36 | 0.00 | 1109.22 | 7.50 | 9.21 | 0 | 0 | FALSE |
| 9 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1103.20 | +10.32% | 12.68% | 1.000 | 638.65 | 1047.74 | 55.46 | 3.10 | 18.38 | 0 | 206 | FALSE |
| 10 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1031.39 | +3.14% | 11.98% | 1.000 | 3607.63 | 1031.39 | 0.00 | 22.38 | 7.14 | 0 | 30 | FALSE |
| 11 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1030.26 | +3.03% | 19.17% | 1.000 | 461.51 | 1030.26 | 0.00 | 17.19 | 16.35 | 0 | 164 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1024.82 | +2.48% | 17.13% | 1.000 | 638.63 | 969.36 | 55.46 | 9.22 | 15.78 | 2 | 225 | FALSE |
| 13 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1021.46 | +2.15% | 18.84% | 1.000 | 0.00 | 1021.46 | 0.00 | 7.64 | 11.66 | 0 | 0 | FALSE |
| 14 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1020.04 | +2.00% | 18.83% | 1.000 | 471.58 | 1020.04 | 0.00 | 9.97 | 15.22 | 0 | 127 | FALSE |
| 15 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1001.09 | +0.11% | 1.25% | 1.000 | 464.90 | 1001.09 | 0.00 | 2.49 | 3.96 | 0 | 105 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 992.59 | -0.74% | 19.44% | 1.000 | 449.78 | 992.59 | 0.00 | 18.16 | 14.50 | 0 | 157 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 961.77 | -3.82% | 25.34% | 1.000 | 437.58 | 961.77 | 0.00 | 8.48 | 14.26 | 0 | 151 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 885.42 | -11.46% | 31.67% | 1.000 | 383.68 | 885.42 | 0.00 | 7.55 | 11.54 | 0 | 151 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 856.52 | -14.35% | 26.06% | 1.000 | 371.33 | 856.52 | 0.00 | 5.78 | 11.13 | 0 | 146 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 771.89 | -22.81% | 26.67% | 1.000 | 0.00 | 771.89 | 0.00 | 12.00 | 5.08 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 755.20 | -24.48% | 27.14% | 1.000 | 0.00 | 755.20 | 0.00 | 4.97 | 6.17 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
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
| 190 | `2026-12-15T19:30:44Z` | 279 | `f7ca7a263c7fb8f0b85ab263f25b260a7e42dfa97ed78ddbd9e8e8889972d4f5` | 107.681 / 3.693 | [980319](https://mempool.space/block/000000000000000000000137dc82714c55d66fd94ae64c6bb806a4a9baac6df8) | `000000000000000000000137dc82714c55d66fd94ae64c6bb806a4a9baac6df8` |
| 191 | `2026-12-15T20:07:13Z` | 280 | `791ab18b5a74fbde66bc67eef41e4c252663418a9984c4c05672d6e4d45c55eb` | 2.52 / 0.418 | [980323](https://mempool.space/block/00000000000000000001534d19f838ff60973707c7ec8f81d9cbe7a6228a81a3) | `00000000000000000001534d19f838ff60973707c7ec8f81d9cbe7a6228a81a3` |
| 192 | `2026-12-15T21:07:14Z` | 281 | `6b68f9e67308b788ddf7e44da723c0d846a484416953873f8cfc6b61273a99f2` | 4.61 / 0.046 | [980330](https://mempool.space/block/00000000000000000000a097a89cd56e4834af6da7119d3fc8df2290434b265d) | `00000000000000000000a097a89cd56e4834af6da7119d3fc8df2290434b265d` |
| 193 | `2026-12-15T22:07:14Z` | 282 | `7e7e0c09516da8ea909699cb948e86743162dda9ec4cc48381e48415c199a401` | 1.899 / 0.0 | [980330](https://mempool.space/block/00000000000000000000a097a89cd56e4834af6da7119d3fc8df2290434b265d) | `00000000000000000000a097a89cd56e4834af6da7119d3fc8df2290434b265d` |
| 194 | `2026-12-15T23:07:31Z` | 283 | `11f3c2320932e2251968553c75ffe6ac3740a6e8f2ed7bd3e3c433d27361eae3` | 1.08 / 0.054 | [980339](https://mempool.space/block/000000000000000000016bd7c195636fefb8baddc42f8072e6084ad68a55f59a) | `000000000000000000016bd7c195636fefb8baddc42f8072e6084ad68a55f59a` |
| 195 | `2026-12-16T00:09:47Z` | 284 | `5bfcff1ff3b57d9913b928bb11d0d7f547f85ee64124d310d9b04f53b85a86b9` | 1.72 / 0.556 | [980342](https://mempool.space/block/000000000000000000017607a533eca408f09009fb446dba16d47236fbf119c7) | `000000000000000000017607a533eca408f09009fb446dba16d47236fbf119c7` |
| 196 | `2026-12-16T01:06:58Z` | 285 | `c5a2bcc49e131674859e9c012806d5631ff96b42e691447ebdc8320f8a99a7e3` | 2.913 / 0.268 | [980348](https://mempool.space/block/000000000000000000013cecf33e9c3acd539ceacd515f5b57d9d6ccf3414ca4) | `000000000000000000013cecf33e9c3acd539ceacd515f5b57d9d6ccf3414ca4` |
| 197 | `2026-12-16T02:07:19Z` | 286 | `2d355761ba4b9f1c046abd6c6d4d971c497fe8071c7ce40905a2755336ad1ced` | 5.976 / 0.372 | [980354](https://mempool.space/block/000000000000000000019a3971750a1045fd14c21979e72dd8a4b8cc47407e8c) | `000000000000000000019a3971750a1045fd14c21979e72dd8a4b8cc47407e8c` |
| 198 | `2026-12-16T03:07:19Z` | 287 | `b4940014d2eb4037aaa62b4799fa1106dad6f8772f40aa4b1689b82f65e5bfbe` | 1.959 / 0.216 | [980362](https://mempool.space/block/00000000000000000000ea18c6086728b357518c61d7443cd25863f37138cd9a) | `00000000000000000000ea18c6086728b357518c61d7443cd25863f37138cd9a` |
| 199 | `2026-12-16T04:07:18Z` | 288 | `162075cda494c243d115c052eb6cacc53ed00b3149c247379aa287bc7af63c27` | 3.443 / 0.375 | pending | `stamped_to_ots_calendars_pending_block` |


