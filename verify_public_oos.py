#!/usr/bin/env python3
"""Zero-Dependency Public Out-of-Sample & Bitcoin OTS Verifier.

Anyone can clone https://github.com/OV3RK177/kairos-ots-witness and run:
    python3 verify_public_oos.py
    python3 verify_public_oos.py --ots-info --check-bitcoin-api

Verifies end-to-end:
  1. Day-4 Pre-Registration Arm Lock (primary + stress companion vs 20 controls).
  2. Byte-exact 15/15 frozen code/policy SHA-256 digests pinned in every seal.
  3. Hash-chained unblinded Merkle roots (seq=1..N) and OTS binary headers.
  4. Per-decision Merkle inclusion proofs for every hourly tick and intra-hour risk event.
  5. Optional OpenTimestamps (`ots info`) and live Bitcoin mainnet Esplora block headers.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import urllib.request
from pathlib import Path

OTS_MAGIC = b"\x00OpenTimestamps\x00\x00Proof\x00\xbf\x89\xe2\xe8\x84\xe8\x92\x94"
ESPLORA_BASES = ("https://blockstream.info/api", "https://mempool.space/api")


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def merkle_root(leaves: list[bytes]) -> bytes:
    if not leaves:
        return b"\x00" * 32
    layer = list(leaves)
    while len(layer) > 1:
        if len(layer) % 2:
            layer.append(layer[-1])
        layer = [hashlib.sha256(layer[i] + layer[i + 1]).digest() for i in range(0, len(layer), 2)]
    return layer[0]


def verify_merkle_proof(leaf_digest: bytes, path: list[dict], expected_root_hex: str) -> bool:
    cur = leaf_digest
    for step in path:
        sib = bytes.fromhex(step["sibling"])
        side = step.get("side")
        if side == "right":
            cur = hashlib.sha256(cur + sib).digest()
        elif side == "left":
            cur = hashlib.sha256(sib + cur).digest()
        else:
            return False
    return cur.hex() == expected_root_hex


def ots_attests_to_root(ots_path: Path, root_path: Path) -> bool:
    if not ots_path.exists() or not root_path.exists():
        return False
    ob = ots_path.read_bytes()
    rb = root_path.read_bytes()
    if len(ob) < 65:
        return False
    return (
        ob[:31] == OTS_MAGIC
        and ob[31] == 0x01
        and ob[32] == 0x08
        and ob[33:65] == hashlib.sha256(rb).digest()
    )


def fetch_bitcoin_block(height: int, timeout: float = 10.0) -> dict | None:
    for base in ESPLORA_BASES:
        try:
            req = urllib.request.Request(
                f"{base}/block-height/{height}",
                headers={"User-Agent": "KairosPublicOOSVerify/1.0"},
            )
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                bhash = resp.read().decode("utf-8").strip()
            req2 = urllib.request.Request(
                f"{base}/block/{bhash}",
                headers={"User-Agent": "KairosPublicOOSVerify/1.0"},
            )
            with urllib.request.urlopen(req2, timeout=timeout) as resp2:
                blk = json.loads(resp2.read().decode("utf-8"))
            return {
                "source": base,
                "height": int(blk.get("height", height)),
                "hash": blk.get("id", bhash),
                "merkle_root": blk.get("merkle_root"),
                "timestamp": int(blk.get("timestamp") or 0),
            }
        except Exception:
            continue
    return None


def _read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    out: list[dict] = []
    for ln in path.read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if s:
            out.append(json.loads(s))
    return out


def verify_repo(
    repo_dir: Path,
    *,
    check_ots_info: bool = False,
    check_bitcoin_api: bool = False,
    all_blocks: bool = False,
    ots_bin: str = "ots",
) -> dict:
    errors: list[str] = []
    pub_dir = repo_dir / "public_oos"
    prereg_p = pub_dir / "PREREGISTRATION_LOCK.json"
    sums_p = pub_dir / "SHA256SUMS.frozen"
    seal_chain_p = pub_dir / "seal_chain.jsonl"
    hourly_p = pub_dir / "decisions" / "hourly_decisions.jsonl"
    risk_p = pub_dir / "decisions" / "risk_decisions.jsonl"

    for req_p in (prereg_p, sums_p, seal_chain_p):
        if not req_p.exists():
            return {
                "ok": False,
                "errors": [f"Missing required public_oos file: {req_p}"],
                "seals_verified": 0,
                "hourly_decisions_verified": 0,
                "risk_decisions_verified": 0,
            }

    prereg_raw = prereg_p.read_bytes()
    prereg_sha = sha256_bytes(prereg_raw)
    prereg = json.loads(prereg_raw.decode("utf-8"))

    sums_raw = sums_p.read_bytes()
    sums_sha = sha256_bytes(sums_raw)

    # 1. Verify Pre-Registration Lock & Frozen 15-file SHA256SUMS
    if prereg.get("primary_candidate_arm") != "kairos_real_v6_base":
        errors.append("PREREGISTRATION_LOCK primary_candidate_arm != kairos_real_v6_base")
    if prereg.get("mandatory_stress_companion_arm") != "kairos_real_v6_stress":
        errors.append("PREREGISTRATION_LOCK mandatory_stress_companion_arm != kairos_real_v6_stress")
    controls = prereg.get("diagnostic_ablations_and_negative_controls") or {}
    if len(controls) < 20 or any(bool(v.get("eligible_for_headline_promotion")) for v in controls.values()):
        errors.append("PREREGISTRATION_LOCK diagnostic controls violated headline eligibility lock")

    anchor_meta = prereg.get("code_immutability_anchor") or {}
    if anchor_meta.get("sha256sums_digest") != sums_sha:
        exp_d = anchor_meta.get("sha256sums_digest")
        errors.append(f"SHA256SUMS.frozen digest mismatch vs PREREGISTRATION_LOCK: {sums_sha} != {exp_d}")

    frozen_map: dict[str, str] = {}
    for ln in sums_raw.decode("utf-8").splitlines():
        s = ln.strip()
        if not s:
            continue
        digest, fname = s.split(None, 1)
        frozen_map[fname.strip()] = digest.strip()

    expected_frozen = anchor_meta.get("frozen_files_sha256") or {}
    if frozen_map != expected_frozen or len(frozen_map) != 15:
        errors.append(
            f"Frozen SHA256SUMS mismatch vs PREREGISTRATION_LOCK (got {len(frozen_map)} files, expected {len(expected_frozen)})"
        )

    # Load blinded witness chain for cross-check if present
    witness_by_seq: dict[int, dict] = {}
    wchain_p = repo_dir / "witness_chain.jsonl"
    if wchain_p.exists():
        for w in _read_jsonl(wchain_p):
            witness_by_seq[int(w["seq"])] = w

    # 2. Verify Seal Chain, Unblinded Merkle Roots, Leaves & OTS proofs
    seals = _read_jsonl(seal_chain_p)
    if not seals:
        errors.append("Empty public_oos/seal_chain.jsonl")

    seal_map: dict[int, dict] = {}
    tsv_lines_by_seq: dict[int, list[str]] = {}
    expected_prev_eid = None
    expected_prev_root = None
    confirmed_seals = 0
    pending_seals = 0
    btc_check_targets: dict[int, tuple[str, str | None]] = {}

    for idx, entry in enumerate(seals, 1):
        seq = int(entry.get("seq") or 0)
        eid = str(entry.get("event_id") or "")
        if seq != idx:
            errors.append(f"Non-contiguous seq in seal_chain.jsonl at row {idx}: got {seq}")
            break
        if entry.get("prev_event_id") != expected_prev_eid or entry.get("prev_merkle_root") != expected_prev_root:
            errors.append(f"Broken prev linkage in seal_chain.jsonl at seq={seq}")

        tsv_rel = str(entry.get("tsv_file") or f"public_oos/leaves/seq_{seq:06d}.tsv")
        root_rel = str(entry.get("root_file") or f"public_oos/ots/seq_{seq:06d}.root")
        ots_rel = str(entry.get("root_ots_file") or f"public_oos/ots/seq_{seq:06d}.root.ots")
        tsv_p = repo_dir / tsv_rel
        root_p = repo_dir / root_rel
        ots_p = repo_dir / ots_rel

        if not tsv_p.exists() or not root_p.exists() or not ots_p.exists():
            errors.append(f"Missing seal artifact(s) for seq={seq} ({eid})")
            expected_prev_eid = eid
            expected_prev_root = entry.get("merkle_root")
            continue

        tsv_bytes = tsv_p.read_bytes()
        if entry.get("tsv_sha256") and sha256_bytes(tsv_bytes) != entry["tsv_sha256"]:
            errors.append(f"tsv_sha256 mismatch at seq={seq}")

        tsv_lines = [ln for ln in tsv_bytes.decode("utf-8").splitlines() if ln.strip()]
        if not tsv_lines:
            errors.append(f"Empty TSV leaves file at seq={seq}")
            continue

        stream_id = str(entry.get("stream_id") or "KAIROS-SEAL-STREAM-20261203-A")
        if seq == 1:
            exp_hdr = f"GENESIS_V6_SEAL\t{stream_id}\t1"
            if not tsv_lines[0].startswith(exp_hdr):
                errors.append(f"Invalid GENESIS_V6_SEAL header at seq=1")
        else:
            exp_hdr = f"PREV_V6_SEAL\t{expected_prev_eid}\t{expected_prev_root}"
            if tsv_lines[0] != exp_hdr:
                errors.append(f"Invalid PREV_V6_SEAL header at seq={seq}")

        # Verify PREREG_ADDENDUM, V6_SHA256SUMS, and all 15 V6_FROZEN_FILE leaves inside every seal
        seen_frozen_in_seq: dict[str, str] = {}
        saw_prereg = False
        saw_sums = False
        for ln in tsv_lines:
            parts = ln.split("\t")
            tag = parts[0]
            if tag == "PREREG_ADDENDUM" and len(parts) == 4:
                saw_prereg = True
                if int(parts[2]) != len(prereg_raw) or parts[3] != prereg_sha:
                    errors.append(f"PREREG_ADDENDUM leaf mismatch in seq={seq}")
            elif tag == "V6_SHA256SUMS" and len(parts) == 4:
                saw_sums = True
                if int(parts[2]) != len(sums_raw) or parts[3] != sums_sha:
                    errors.append(f"V6_SHA256SUMS leaf mismatch in seq={seq}")
            elif tag == "V6_FROZEN_FILE" and len(parts) == 4:
                seen_frozen_in_seq[parts[1]] = parts[3]
        if not saw_prereg or not saw_sums or seen_frozen_in_seq != frozen_map:
            errors.append(f"Frozen code/prereg leaf set mismatch in seq={seq}")

        leaf_digests = [hashlib.sha256(ln.encode("utf-8")).digest() for ln in tsv_lines]
        comp_root = merkle_root(leaf_digests).hex()
        rec_root = root_p.read_text(encoding="utf-8").strip()
        if comp_root != rec_root or comp_root != entry.get("merkle_root"):
            errors.append(f"Merkle root mismatch at seq={seq}: comp={comp_root} rec={rec_root}")

        if not ots_attests_to_root(ots_p, root_p):
            errors.append(f"OTS proof binary header does not attest to root at seq={seq}")

        if entry.get("root_ots_sha256") and sha256_bytes(ots_p.read_bytes()) != entry["root_ots_sha256"]:
            errors.append(f"root_ots_sha256 mismatch at seq={seq}")

        if seq in witness_by_seq:
            wc = witness_by_seq[seq].get("commitment")
            if entry.get("blinded_witness_commitment") and entry["blinded_witness_commitment"] != wc:
                errors.append(f"Witness commitment mismatch at seq={seq}")

        btc = entry.get("bitcoin_anchor") or {}
        if btc.get("status") == "confirmed" and btc.get("earliest_block_height") and btc.get("bitcoin_block_hash"):
            confirmed_seals += 1
            eh = int(btc["earliest_block_height"])
            btc_check_targets[eh] = (str(btc["bitcoin_block_hash"]), btc.get("bitcoin_block_merkle_root"))
        else:
            pending_seals += 1

        if check_ots_info:
            cp = subprocess.run([ots_bin, "info", str(ots_p)], capture_output=True, text=True, timeout=20)
            if cp.returncode != 0:
                errors.append(f"ots info failed at seq={seq}: {cp.stderr.strip()}")
            elif btc.get("status") == "confirmed":
                txt = (cp.stdout or "") + "\n" + (cp.stderr or "")
                heights = sorted({int(h) for h in re.findall(r"BitcoinBlockHeaderAttestation\((\d+)\)", txt)})
                if not heights:
                    errors.append(f"Missing BitcoinBlockHeaderAttestation in {ots_rel} for confirmed seq={seq}")
                elif btc.get("earliest_block_height") not in heights:
                    errors.append(f"Confirmed block height mismatch in {ots_rel} for seq={seq}")

        seal_map[seq] = entry
        tsv_lines_by_seq[seq] = tsv_lines
        expected_prev_eid = eid
        expected_prev_root = comp_root

    # 3. Verify Hourly Decision Records & Merkle Inclusion Proofs
    hourly_rows = _read_jsonl(hourly_p)
    hourly_verified = 0
    prev_cutoff = -1
    for idx, hrec in enumerate(hourly_rows, 1):
        tick = int(hrec.get("tick") or 0)
        if tick != idx:
            errors.append(f"Non-contiguous tick in hourly_decisions.jsonl at line {idx}: got {tick}")
            break
        cutoff_ms = int(hrec.get("cutoff_ms") or 0)
        if cutoff_ms <= prev_cutoff:
            errors.append(f"Non-monotonic cutoff_ms at tick={tick}")
        prev_cutoff = cutoff_ms

        fseq = int(hrec.get("first_sealed_seq") or 0)
        froot = str(hrec.get("first_sealed_merkle_root") or "")
        if fseq not in seal_map:
            errors.append(f"Hourly tick={tick} references unknown first_sealed_seq={fseq}")
            continue
        if seal_map[fseq].get("merkle_root") != froot:
            errors.append(f"Hourly tick={tick} first_sealed_merkle_root mismatch vs seal seq={fseq}")
            continue

        expected_leaf = "V6_HOURLY_LEDGER\t{0}\t{1}\t{2}".format(
            hrec.get("ledger_file"), hrec.get("ledger_bytes"), hrec.get("ledger_sha256")
        )
        if hrec.get("merkle_leaf") != expected_leaf:
            errors.append(f"Hourly tick={tick} merkle_leaf reconstruction mismatch")
            continue

        lidx = int(hrec.get("merkle_leaf_index", -1))
        seq_lines = tsv_lines_by_seq.get(fseq) or []
        if lidx < 0 or lidx >= len(seq_lines) or seq_lines[lidx] != expected_leaf:
            errors.append(f"Hourly tick={tick} leaf not at merkle_leaf_index={lidx} in seq={fseq}")
            continue

        leaf_digest = hashlib.sha256(expected_leaf.encode("utf-8")).digest()
        if not verify_merkle_proof(leaf_digest, hrec.get("merkle_inclusion_path") or [], froot):
            errors.append(f"Hourly tick={tick} Merkle inclusion proof failed")
            continue

        hourly_verified += 1

    # 4. Verify Intra-Hour Risk Decision Records & Merkle Inclusion Proofs
    risk_rows = _read_jsonl(risk_p)
    risk_verified = 0
    for idx, rrec in enumerate(risk_rows, 1):
        rno = int(rrec.get("row_index") or 0)
        if rno != idx:
            errors.append(f"Non-contiguous row_index in risk_decisions.jsonl at line {idx}: got {rno}")
            break
        fseq = int(rrec.get("first_sealed_seq") or 0)
        froot = str(rrec.get("first_sealed_merkle_root") or "")
        if fseq not in seal_map or seal_map[fseq].get("merkle_root") != froot:
            errors.append(f"Risk row={rno} invalid seal anchor seq={fseq}")
            continue

        expected_leaf = "V6_RISK_EVENT_ROW\t{0}\t{1}\t{2}".format(
            rno, rrec.get("raw_row_bytes"), rrec.get("raw_row_sha256")
        )
        if rrec.get("merkle_leaf") != expected_leaf:
            errors.append(f"Risk row={rno} merkle_leaf reconstruction mismatch")
            continue

        lidx = int(rrec.get("merkle_leaf_index", -1))
        seq_lines = tsv_lines_by_seq.get(fseq) or []
        if lidx < 0 or lidx >= len(seq_lines) or seq_lines[lidx] != expected_leaf:
            errors.append(f"Risk row={rno} leaf not at merkle_leaf_index={lidx} in seq={fseq}")
            continue

        leaf_digest = hashlib.sha256(expected_leaf.encode("utf-8")).digest()
        if not verify_merkle_proof(leaf_digest, rrec.get("merkle_inclusion_path") or [], froot):
            errors.append(f"Risk row={rno} Merkle inclusion proof failed")
            continue

        risk_verified += 1

    # 5. Optional Live Bitcoin Mainnet Header Cross-Check
    btc_api_checked: list[dict] = []
    if check_bitcoin_api and btc_check_targets:
        heights_sorted = sorted(btc_check_targets.keys())
        if not all_blocks and len(heights_sorted) > 4:
            to_query = [heights_sorted[0], heights_sorted[1], heights_sorted[-2], heights_sorted[-1]]
        else:
            to_query = heights_sorted
        for h in to_query:
            exp_hash, exp_mr = btc_check_targets[h]
            blk = fetch_bitcoin_block(h)
            if blk is None:
                errors.append(f"Bitcoin Esplora lookup failed for height={h}")
                continue
            if blk.get("hash") != exp_hash:
                act_h = blk.get("hash")
                errors.append(f"Bitcoin block hash mismatch at height={h}: {act_h} != {exp_hash}")
            if exp_mr and blk.get("merkle_root") != exp_mr:
                act_mr = blk.get("merkle_root")
                errors.append(f"Bitcoin block merkle_root mismatch at height={h}: {act_mr} != {exp_mr}")
            btc_api_checked.append(blk)

    return {
        "ok": len(errors) == 0,
        "stream_id": seals[-1].get("stream_id") if seals else None,
        "prereg_primary_arm": prereg.get("primary_candidate_arm"),
        "prereg_stress_arm": prereg.get("mandatory_stress_companion_arm"),
        "frozen_files_verified": len(frozen_map),
        "seals_verified": len(seal_map),
        "confirmed_seals": confirmed_seals,
        "pending_seals": pending_seals,
        "latest_seq": seals[-1].get("seq") if seals else 0,
        "latest_merkle_root": seals[-1].get("merkle_root") if seals else None,
        "hourly_decisions_verified": hourly_verified,
        "risk_decisions_verified": risk_verified,
        "btc_blocks_api_verified": len(btc_api_checked),
        "errors": errors,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify Kairos Public Out-of-Sample Decisions, Merkle Roots & Bitcoin OTS.")
    ap.add_argument("--repo-dir", default=str(Path(__file__).resolve().parent))
    ap.add_argument("--ots-info", action="store_true", help="Run `ots info` on each .root.ots proof")
    ap.add_argument("--check-bitcoin-api", action="store_true", help="Cross-check confirmed BTC block hashes via Esplora")
    ap.add_argument("--all-blocks", action="store_true", help="Check every unique BTC block height instead of sample")
    ap.add_argument("--ots-bin", default="ots")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    res = verify_repo(
        Path(args.repo_dir),
        check_ots_info=args.ots_info,
        check_bitcoin_api=args.check_bitcoin_api,
        all_blocks=args.all_blocks,
        ots_bin=args.ots_bin,
    )
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        tag = "OK" if res["ok"] else "FAIL"
        print(
            f"[{tag}] public_oos={res.get('stream_id')} | primary={res.get('prereg_primary_arm')}+{res.get('prereg_stress_arm')} | "
            f"frozen={res.get('frozen_files_verified')}/15 | seals={res.get('seals_verified')} "
            f"(btc_confirmed={res.get('confirmed_seals')}, pending={res.get('pending_seals')}) | "
            f"hourly_decisions={res.get('hourly_decisions_verified')} | risk_decisions={res.get('risk_decisions_verified')} | "
            f"btc_api_checked={res.get('btc_blocks_api_verified')}"
        )
        for e in res["errors"]:
            print(f"  ERROR: {e}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
