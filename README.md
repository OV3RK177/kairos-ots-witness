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
| Seals & Decisions Anchored | `217` Merkle seals (`217` BTC-confirmed), `306` hourly decisions, `15` intra-hour risk events |
| Genesis Seal (`seq=1`) | Merkle `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` -> BTC Block [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) (`0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f`) |
| Latest Confirmed Seal (`seq=217`) | Merkle `51a2b8b60077c14a52513112ea0661a42714001d61dadbb42571f5d4351017fc` -> BTC Block [980464](https://mempool.space/block/0000000000000000000011f45ed129c2543f8ae50fa8760edfe7db8bf65c59b4) (`0000000000000000000011f45ed129c2543f8ae50fa8760edfe7db8bf65c59b4`) |

## 2. Live 22-Arm Out-of-Sample Leaderboard — Tick `306` (`2026-12-16T22:07:13+00:00`)

| Rank | Arm | Selection Role | Closed NAV | Ret % | Max DD % | CPPI `c` | Gross `$` | Crypto `$` | FX `$` | Fees `$` | Funding `$` | Stops | Blocked | Halted |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `tier_adaptive_crypto_only_base` | `tier_adaptive_allocation_ablation` | 1234.16 | +23.42% | 14.49% | 1.000 | 0.13 | 1234.16 | 0.00 | 6.83 | 21.78 | 0 | 265 | FALSE |
| 2 | `tier_adaptive_crypto_fx_base` | `tier_adaptive_allocation_ablation` | 1227.97 | +22.80% | 13.77% | 1.000 | 638.60 | 1171.30 | 56.67 | 6.90 | 21.20 | 0 | 198 | FALSE |
| 3 | `tier_adaptive_crypto_fx_stress` | `tier_adaptive_allocation_ablation` | 1220.94 | +22.09% | 13.54% | 1.000 | 634.06 | 1164.69 | 56.25 | 12.82 | 20.06 | 0 | 161 | FALSE |
| 4 | `kairos_real_v6_crypto_only_base` | `sleeve_isolation_benchmark (crypto sleeves without FX waterfall)` | 1171.11 | +17.11% | 13.17% | 0.535 | 1046.03 | 1171.11 | 0.00 | 3.17 | 11.14 | 0 | 211 | FALSE |
| 5 | **`kairos_real_v6_base`** | **PRIMARY (Pre-Reg)** | 1159.25 | +15.92% | 13.96% | 0.589 | 2112.04 | 1001.36 | 157.89 | 4.59 | 12.31 | 0 | 163 | FALSE |
| 6 | **`kairos_real_v6_stress`** | **STRESS (Pre-Reg)** | 1147.68 | +14.77% | 14.20% | 0.541 | 1946.66 | 991.48 | 156.21 | 10.04 | 12.03 | 0 | 236 | FALSE |
| 7 | `kairos_real_v6_tight25_base` | `risk_budget_variant_ablation (25% DD cap variant)` | 1144.46 | +14.45% | 11.41% | 0.650 | 1839.91 | 987.44 | 157.02 | 3.56 | 9.95 | 0 | 196 | FALSE |
| 8 | `fx_deliv16_carry_oil_base` | `standalone_sleeve_benchmark (16-pair deliverable FX CarryTrend + Oil-FX only)` | 1133.49 | +13.35% | 7.45% | 1.000 | 12769.36 | 0.00 | 1133.49 | 7.50 | 9.21 | 0 | 0 | FALSE |
| 9 | `tier_adaptive_cash_pullout_base` | `tier_adaptive_allocation_ablation` | 1104.41 | +10.44% | 12.68% | 1.000 | 638.64 | 1047.73 | 56.67 | 3.10 | 18.38 | 0 | 260 | FALSE |
| 10 | `dag_4x_guarded_base` | `single_subsleeve_isolation_benchmark` | 1047.37 | +4.74% | 11.98% | 1.000 | 3510.60 | 1047.37 | 0.00 | 22.38 | 7.25 | 0 | 30 | FALSE |
| 11 | `cppi72_btcreg_v3mc_stress` | `cppi_cadence_and_regime_parameter_ablation` | 1033.02 | +3.30% | 19.17% | 1.000 | 447.34 | 1033.02 | 0.00 | 17.19 | 16.42 | 0 | 164 | FALSE |
| 12 | `tier_adaptive_hl_only_v4_base` | `tier_adaptive_allocation_ablation` | 1026.04 | +2.60% | 17.13% | 1.000 | 638.63 | 969.37 | 56.67 | 9.22 | 15.78 | 2 | 279 | FALSE |
| 13 | `hyb_v3mc_fl2p5x_base` | `hybrid_sleeve_stop_policy_ablation` | 1022.58 | +2.26% | 18.83% | 1.000 | 457.33 | 1022.58 | 0.00 | 9.97 | 15.24 | 0 | 127 | FALSE |
| 14 | `flush_2p5x_only_base` | `single_subsleeve_isolation_benchmark` | 1021.46 | +2.15% | 18.84% | 1.000 | 0.00 | 1021.46 | 0.00 | 7.64 | 11.66 | 0 | 0 | FALSE |
| 15 | `core_v3mc_075x_base` | `single_subsleeve_isolation_benchmark` | 1003.63 | +0.36% | 1.25% | 1.000 | 450.84 | 1003.63 | 0.00 | 2.49 | 3.98 | 0 | 105 | FALSE |
| 16 | `hyb_v3mc_fl2p5x_stress` | `hybrid_sleeve_stop_policy_ablation` | 995.05 | -0.50% | 19.44% | 1.000 | 435.93 | 995.05 | 0.00 | 18.16 | 14.56 | 0 | 157 | FALSE |
| 17 | `cppi72_btcreg_v3mc_base` | `cppi_cadence_and_regime_parameter_ablation` | 963.90 | -3.61% | 25.34% | 1.000 | 424.33 | 963.90 | 0.00 | 8.48 | 14.27 | 0 | 151 | FALSE |
| 18 | `hyb_v3mc_fl2p0x_nostop` | `hybrid_sleeve_stop_policy_ablation` | 888.17 | -11.18% | 31.67% | 1.000 | 372.33 | 888.17 | 0.00 | 7.55 | 11.56 | 0 | 151 | FALSE |
| 19 | `hyb_v3mc_fl2p0x_pause48h` | `hybrid_sleeve_stop_policy_ablation` | 859.22 | -14.08% | 26.06% | 1.000 | 360.34 | 859.22 | 0.00 | 5.78 | 11.14 | 0 | 146 | FALSE |
| 20 | `cppi72_stagger4h_stress` | `cppi_cadence_and_regime_parameter_ablation` | 771.89 | -22.81% | 26.67% | 1.000 | 0.00 | 771.89 | 0.00 | 12.00 | 5.08 | 0 | 0 | FALSE |
| 21 | `cppi72_stagger4h_base` | `cppi_cadence_and_regime_parameter_ablation` | 755.20 | -24.48% | 27.14% | 1.000 | 0.00 | 755.20 | 0.00 | 4.97 | 6.17 | 0 | 0 | FALSE |
| 22 | `prime_5x_only_base` | `unguarded_high_leverage_negative_control` | 639.29 | -36.07% | 36.07% | 1.000 | 0.00 | 639.29 | 0.00 | 5.71 | 4.82 | 0 | 0 | TRUE |

## 3. Bitcoin-Anchored Merkle Seals (Genesis + Latest 25)

Full unbroken history (`seq=1..N`): [`public_oos/seal_chain.jsonl`](public_oos/seal_chain.jsonl)

| Seq | Sealed UTC | Ticks | Merkle Root | Quote Δ bps (Crypto / FX) | BTC Block | Bitcoin Block Header Hash |
|---:|---|---:|---|---|---:|---|
| 1 | `2026-12-07T23:11:29Z` | 91 | `01c44a71271c66c5307a9900617f445ade1b6246cd664456c9ac59fe09bbd0d2` | 8.067 / 0.938 | [979212](https://mempool.space/block/0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f) | `0000000000000000000007760076d9bc243795722ab47253b96b385e7fc8366f` |
| 193 | `2026-12-15T22:07:14Z` | 282 | `7e7e0c09516da8ea909699cb948e86743162dda9ec4cc48381e48415c199a401` | 1.899 / 0.0 | [980330](https://mempool.space/block/00000000000000000000a097a89cd56e4834af6da7119d3fc8df2290434b265d) | `00000000000000000000a097a89cd56e4834af6da7119d3fc8df2290434b265d` |
| 194 | `2026-12-15T23:07:31Z` | 283 | `11f3c2320932e2251968553c75ffe6ac3740a6e8f2ed7bd3e3c433d27361eae3` | 1.08 / 0.054 | [980339](https://mempool.space/block/000000000000000000016bd7c195636fefb8baddc42f8072e6084ad68a55f59a) | `000000000000000000016bd7c195636fefb8baddc42f8072e6084ad68a55f59a` |
| 195 | `2026-12-16T00:09:47Z` | 284 | `5bfcff1ff3b57d9913b928bb11d0d7f547f85ee64124d310d9b04f53b85a86b9` | 1.72 / 0.556 | [980342](https://mempool.space/block/000000000000000000017607a533eca408f09009fb446dba16d47236fbf119c7) | `000000000000000000017607a533eca408f09009fb446dba16d47236fbf119c7` |
| 196 | `2026-12-16T01:06:58Z` | 285 | `c5a2bcc49e131674859e9c012806d5631ff96b42e691447ebdc8320f8a99a7e3` | 2.913 / 0.268 | [980348](https://mempool.space/block/000000000000000000013cecf33e9c3acd539ceacd515f5b57d9d6ccf3414ca4) | `000000000000000000013cecf33e9c3acd539ceacd515f5b57d9d6ccf3414ca4` |
| 197 | `2026-12-16T02:07:19Z` | 286 | `2d355761ba4b9f1c046abd6c6d4d971c497fe8071c7ce40905a2755336ad1ced` | 5.976 / 0.372 | [980354](https://mempool.space/block/000000000000000000019a3971750a1045fd14c21979e72dd8a4b8cc47407e8c) | `000000000000000000019a3971750a1045fd14c21979e72dd8a4b8cc47407e8c` |
| 198 | `2026-12-16T03:07:19Z` | 287 | `b4940014d2eb4037aaa62b4799fa1106dad6f8772f40aa4b1689b82f65e5bfbe` | 1.959 / 0.216 | [980362](https://mempool.space/block/00000000000000000000ea18c6086728b357518c61d7443cd25863f37138cd9a) | `00000000000000000000ea18c6086728b357518c61d7443cd25863f37138cd9a` |
| 199 | `2026-12-16T04:07:18Z` | 288 | `162075cda494c243d115c052eb6cacc53ed00b3149c247379aa287bc7af63c27` | 3.443 / 0.375 | [980366](https://mempool.space/block/00000000000000000000e41100505b9884f1e5d7c12dea96692e96aea98de7be) | `00000000000000000000e41100505b9884f1e5d7c12dea96692e96aea98de7be` |
| 200 | `2026-12-16T05:06:57Z` | 289 | `5417247bf3eea7089fabd5c44562aed48b4a31e1eb04b084b93b584644f133fc` | 0.995 / 0.06 | [980373](https://mempool.space/block/00000000000000000001ce08f8705e2b3317365177b1c618a822074d98675fb1) | `00000000000000000001ce08f8705e2b3317365177b1c618a822074d98675fb1` |
| 201 | `2026-12-16T06:07:22Z` | 290 | `358bb66ab0ca72e2c663c8192764fcb1cbbef3cffc9b3fcbc1620c9a404ffd86` | 3.915 / 0.16 | [980379](https://mempool.space/block/00000000000000000000b28e7d287e84704cf81888d4b5e49d1d900122c3d765) | `00000000000000000000b28e7d287e84704cf81888d4b5e49d1d900122c3d765` |
| 202 | `2026-12-16T07:07:00Z` | 291 | `da13533c64989506a43facdc6efc98dba6337909bbeb328d1bffdba5fe90ae82` | 2.449 / 0.214 | [980384](https://mempool.space/block/00000000000000000000f6bd79e9f7c46626edf258a2ad14592cb8ddc49f383e) | `00000000000000000000f6bd79e9f7c46626edf258a2ad14592cb8ddc49f383e` |
| 203 | `2026-12-16T08:06:56Z` | 292 | `8ee63a6acaa170b33c43c1e85eedd374118db624833ac66b99ce2ced714fd06e` | 1.061 / 0.746 | [980390](https://mempool.space/block/000000000000000000012820d8ea1d271a487ee5dc1a75b649ea0feae6b5afde) | `000000000000000000012820d8ea1d271a487ee5dc1a75b649ea0feae6b5afde` |
| 204 | `2026-12-16T09:07:22Z` | 293 | `621586daac43676cbf6b0cd4a957864ce070cc39683ed16acdab802f5c70c32a` | 3.27 / 0.053 | [980390](https://mempool.space/block/000000000000000000012820d8ea1d271a487ee5dc1a75b649ea0feae6b5afde) | `000000000000000000012820d8ea1d271a487ee5dc1a75b649ea0feae6b5afde` |
| 205 | `2026-12-16T10:07:17Z` | 294 | `50bc311ccb5e7da1c537873117795b4f73106b50d2eb00c83da80bf2efb63e54` | 0.268 / 0.187 | [980398](https://mempool.space/block/0000000000000000000206cd5fc3f8a4359e8c70841b7a3d263655a32c5ce577) | `0000000000000000000206cd5fc3f8a4359e8c70841b7a3d263655a32c5ce577` |
| 206 | `2026-12-16T11:07:07Z` | 295 | `1dd4e23d48a9daaace8199d32d081d9ca0fa45fc5401ef43f48ac3df36999505` | 0.915 / 1.033 | [980400](https://mempool.space/block/00000000000000000000056b08bdaaabebb6d6874256fdb227865b7d587fea60) | `00000000000000000000056b08bdaaabebb6d6874256fdb227865b7d587fea60` |
| 207 | `2026-12-16T12:06:52Z` | 296 | `fc0ae90eba872845f44f2624f6ac90e867d7eee61aaffe5caf3a4deb0dfdce6a` | 1.538 / 0.919 | [980407](https://mempool.space/block/00000000000000000000d6028f0d4d259ef78212415e797638bd40bfd81c1c29) | `00000000000000000000d6028f0d4d259ef78212415e797638bd40bfd81c1c29` |
| 208 | `2026-12-16T13:07:13Z` | 297 | `ab0a560a08c406a4c73348c33aa02e36005a3309f517082b0cdf7a7adeefe80c` | 1.292 / 0.093 | [980415](https://mempool.space/block/00000000000000000000ba1c55a97420954f8139d578f07d3d3f88d493bb60b2) | `00000000000000000000ba1c55a97420954f8139d578f07d3d3f88d493bb60b2` |
| 209 | `2026-12-16T14:06:56Z` | 298 | `b6a0e505a4a391b8dd6923f80ac7c424aee1a79d967e5452b166dc38e117471f` | 1.033 / 0.214 | [980420](https://mempool.space/block/000000000000000000014932999d1489b71d39ebd58e6824e49ac5709fa3c03e) | `000000000000000000014932999d1489b71d39ebd58e6824e49ac5709fa3c03e` |
| 210 | `2026-12-16T15:07:12Z` | 299 | `9456ddd137783e5fd569cf3c6b5780a48079bab1ec9b6a520f6df1fbebea16db` | 1.608 / 0.371 | [980433](https://mempool.space/block/000000000000000000013dbaa3efc95c55e00e85974eb87e35b541f4f169c80b) | `000000000000000000013dbaa3efc95c55e00e85974eb87e35b541f4f169c80b` |
| 211 | `2026-12-16T16:06:57Z` | 300 | `03a2d118ce4fd7955136a42d42e4bd41182a3f66c4d85b41a738c2c408d63851` | 1.722 / 0.215 | [980433](https://mempool.space/block/000000000000000000013dbaa3efc95c55e00e85974eb87e35b541f4f169c80b) | `000000000000000000013dbaa3efc95c55e00e85974eb87e35b541f4f169c80b` |
| 212 | `2026-12-16T17:07:14Z` | 301 | `aaa538dcfebe3c226a7822860672ec48931af719bc21ec9c84f9ec1470ad69ab` | 1.948 / 0.59 | [980441](https://mempool.space/block/000000000000000000017c35e5030fa7601f1ec29081b929a7f6fd4509ffb64d) | `000000000000000000017c35e5030fa7601f1ec29081b929a7f6fd4509ffb64d` |
| 213 | `2026-12-16T18:06:56Z` | 302 | `477ff634a614fc342e16671579d6198cb539e71c5d48f21912cd0027e411003b` | 1.692 / 0.234 | [980455](https://mempool.space/block/000000000000000000012ceb88b80f6547b182a3fe01fb2c693f50a6f8be960f) | `000000000000000000012ceb88b80f6547b182a3fe01fb2c693f50a6f8be960f` |
| 214 | `2026-12-16T19:07:20Z` | 303 | `683919311bf6a8168fd28a73df9ba88fc85109c1443caf354c17712969a8a6c2` | 2.52 / 0.322 | [980455](https://mempool.space/block/000000000000000000012ceb88b80f6547b182a3fe01fb2c693f50a6f8be960f) | `000000000000000000012ceb88b80f6547b182a3fe01fb2c693f50a6f8be960f` |
| 215 | `2026-12-16T20:07:11Z` | 304 | `b3c4801bc141581660a4349c54f63a53126afced93a059b960067db1bc1f3fb9` | 9.003 / 0.114 | [980455](https://mempool.space/block/000000000000000000012ceb88b80f6547b182a3fe01fb2c693f50a6f8be960f) | `000000000000000000012ceb88b80f6547b182a3fe01fb2c693f50a6f8be960f` |
| 216 | `2026-12-16T21:07:01Z` | 305 | `76591b3afe65dc84971904231fab9898039b2ee162c20cb530b6d51dcdb31b02` | 1.574 / 0.06 | [980459](https://mempool.space/block/00000000000000000000e8e50c2f92029f1e5a20b39694615707ce88e9ea442d) | `00000000000000000000e8e50c2f92029f1e5a20b39694615707ce88e9ea442d` |
| 217 | `2026-12-16T22:07:15Z` | 306 | `51a2b8b60077c14a52513112ea0661a42714001d61dadbb42571f5d4351017fc` | 3.365 / 0.123 | [980464](https://mempool.space/block/0000000000000000000011f45ed129c2543f8ae50fa8760edfe7db8bf65c59b4) | `0000000000000000000011f45ed129c2543f8ae50fa8760edfe7db8bf65c59b4` |


