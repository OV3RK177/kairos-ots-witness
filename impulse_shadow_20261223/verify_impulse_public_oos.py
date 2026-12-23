#!/usr/bin/env python3
"""Zero-Dependency Public Verifier for Kairos Triad + Impulse Shadow (impulse_shadow_20261223).

Run:
    python3 verify_impulse_public_oos.py
    python3 verify_impulse_public_oos.py --ots-info --check-bitcoin-api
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


def ots_attests_to_file(ots_path: Path, data_path: Path) -> bool:
    if not ots_path.exists() or not data_path.exists():
        return False
    ob = ots_path.read_bytes()
    db = data_path.read_bytes()
    if len(ob) < 65:
        return False
    return (
        ob[:31] == OTS_MAGIC
        and ob[31] == 0x01
        and ob[32] == 0x08
        and ob[33:65] == hashlib.sha256(db).digest()
    )


def fetch_bitcoin_block(height: int, timeout: float = 10.0) -> dict | None:
    for base in ESPLORA_BASES:
        try:
            req = urllib.request.Request(f"{base}/block-height/{height}", headers={"User-Agent": "KairosImpulseVerify/1.0"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                bhash = resp.read().decode("utf-8").strip()
            req2 = urllib.request.Request(f"{base}/block/{bhash}", headers={"User-Agent": "KairosImpulseVerify/1.0"})
            with urllib.request.urlopen(req2, timeout=timeout) as resp2:
                blk = json.loads(resp2.read().decode("utf-8"))
            return {"height": height, "hash": bhash, "timestamp": blk.get("timestamp"), "merkle_root": blk.get("merkle_root")}
        except Exception:
            continue
    return None


def verify_dir(base: Path, *, check_ots_info: bool = False, check_bitcoin_api: bool = False, ots_bin: str = "ots") -> dict:
    errors: list[str] = []
    spec_p = base / "WITNESS_SPEC.json"
    wchain_p = base / "witness_chain.jsonl"
    pub = base / "public_oos"
    prereg_p = pub / "PREREGISTRATION_LOCK.json"
    sums_p = pub / "SHA256SUMS.frozen"
    schain_p = pub / "seal_chain.jsonl"
    hd_p = pub / "decisions" / "hourly_decisions.jsonl"
    ie_p = pub / "decisions" / "impulse_events.jsonl"

    for p in (spec_p, wchain_p, prereg_p, sums_p, schain_p, hd_p):
        if not p.exists():
            errors.append(f"Missing required file: {p.relative_to(base)}")
    if errors:
        return {"ok": False, "errors": errors}

    # 1. Verify frozen SHA256SUMS map
    sums_map: dict[str, str] = {}
    for ln in sums_p.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            h, fn = ln.split(None, 1)
            sums_map[fn.strip()] = h.strip()
    prereg_sha = sha256_bytes(prereg_p.read_bytes())
    if sums_map.get("PREREGISTRATION_LOCK.json") != prereg_sha:
        errors.append("PREREGISTRATION_LOCK.json SHA-256 mismatch vs SHA256SUMS.frozen")

    # 2. Verify blinded witness commitment chain + OTS headers
    spec = json.loads(spec_p.read_text(encoding="utf-8"))
    stream_id = spec["stream_id"]
    prev_c = spec["genesis_prev_commitment"]
    w_entries = [json.loads(ln) for ln in wchain_p.read_text(encoding="utf-8").splitlines() if ln.strip()]
    for idx, e in enumerate(w_entries, 1):
        if int(e["seq"]) != idx:
            errors.append(f"Witness chain seq mismatch at {idx}: {e['seq']}")
        if e["stream_id"] != stream_id:
            errors.append(f"Witness chain stream mismatch at {idx}")
        if e["prev_commitment"] != prev_c:
            errors.append(f"Witness chain broken prev_commitment at seq={idx}")
        c_p = base / e["commitment_file"]
        o_p = base / e["ots_file"]
        if not c_p.exists() or c_p.read_text(encoding="utf-8").strip() != e["commitment"]:
            errors.append(f"Commitment file mismatch at seq={idx}")
        if not ots_attests_to_file(o_p, c_p):
            errors.append(f"OTS header mismatch for witness commitment seq={idx}")
        prev_c = e["commitment"]

    # 3. Verify unblinded seal_chain Merkle roots, frozen file consistency, and OTS headers
    seals = [json.loads(ln) for ln in schain_p.read_text(encoding="utf-8").splitlines() if ln.strip()]
    seals_by_seq: dict[int, dict] = {}
    prev_root = None
    prev_eid = None
    frozen_checked = 0
    btc_confirmed = 0
    btc_pending = 0
    for idx, s in enumerate(seals, 1):
        seq = int(s["seq"])
        if seq != idx:
            errors.append(f"Seal chain seq mismatch at {idx}: {seq}")
        tsv_p = pub / "leaves" / f"seq_{seq:06d}.tsv"
        root_p = pub / "ots" / f"seq_{seq:06d}.root"
        ots_p = pub / "ots" / f"seq_{seq:06d}.root.ots"
        if not tsv_p.exists() or not root_p.exists() or not ots_p.exists():
            errors.append(f"Missing seal artifacts for seq={seq}")
            continue
        lines = [ln for ln in tsv_p.read_text(encoding="utf-8").splitlines() if ln.strip()]
        digests = [hashlib.sha256(ln.encode("utf-8")).digest() for ln in lines]
        calc_root = merkle_root(digests).hex()
        if calc_root != s["merkle_root"] or root_p.read_text(encoding="utf-8").strip() != calc_root:
            errors.append(f"Merkle root mismatch at seq={seq}")
        if not ots_attests_to_file(ots_p, root_p):
            errors.append(f"OTS header mismatch at seal seq={seq}")
        if idx == 1:
            if not lines or not lines[0].startswith(f"GENESIS_IMPULSE_SEAL\t{stream_id}\t1"):
                errors.append("Invalid genesis leaf in seq=1")
        else:
            if not lines or lines[0] != f"PREV_IMPULSE_SEAL\t{prev_eid}\t{prev_root}":
                errors.append(f"Broken PREV_IMPULSE_SEAL link at seq={seq}")
        for ln in lines:
            parts = ln.split("\t")
            if parts[0] == "IMPULSE_FROZEN_FILE" and len(parts) == 4:
                if sums_map.get(parts[1]) != parts[3]:
                    errors.append(f"Frozen file hash drift in seq={seq}: {parts[1]}")
                frozen_checked += 1
        ba = s.get("bitcoin_anchor") or {}
        if ba.get("status") == "confirmed":
            btc_confirmed += 1
            if check_bitcoin_api and ba.get("block_height"):
                blk = fetch_bitcoin_block(int(ba["block_height"]))
                if not blk or blk["hash"] != ba.get("block_hash"):
                    errors.append(f"Bitcoin block mismatch at seq={seq} height={ba.get('block_height')}")
        else:
            btc_pending += 1
        if check_ots_info:
            r = subprocess.run([ots_bin, "info", str(ots_p)], capture_output=True, text=True, timeout=20)
            if r.returncode != 0:
                errors.append(f"ots info failed for seq={seq}: {r.stderr.strip()}")
        prev_root = s["merkle_root"]
        prev_eid = s["event_id"]
        seals_by_seq[seq] = s

    # 4. Verify hourly decision Merkle inclusion proofs
    hd_rows = [json.loads(ln) for ln in hd_p.read_text(encoding="utf-8").splitlines() if ln.strip()]
    hd_ok = 0
    for row in hd_rows:
        seq = int(row["sealed_seq"])
        leaf = row["merkle_leaf"]
        path = row["merkle_inclusion_path"]
        exp_root = row["sealed_merkle_root"]
        if seq not in seals_by_seq or seals_by_seq[seq]["merkle_root"] != exp_root:
            errors.append(f"Hourly tick {row.get('tick')} references invalid seal seq={seq}")
            continue
        if not verify_merkle_proof(hashlib.sha256(leaf.encode("utf-8")).digest(), path, exp_root):
            errors.append(f"Hourly tick {row.get('tick')} Merkle inclusion proof FAILED")
        else:
            hd_ok += 1

    # 5. Verify impulse event Merkle inclusion proofs (if any)
    ie_ok = 0
    ie_total = 0
    if ie_p.exists():
        ie_rows = [json.loads(ln) for ln in ie_p.read_text(encoding="utf-8").splitlines() if ln.strip()]
        ie_total = len(ie_rows)
        for row in ie_rows:
            seq = int(row["sealed_seq"])
            if not verify_merkle_proof(
                hashlib.sha256(row["merkle_leaf"].encode("utf-8")).digest(),
                row["merkle_inclusion_path"],
                row["sealed_merkle_root"],
            ):
                errors.append(f"Impulse event row {row.get('row_num')} inclusion proof FAILED")
            else:
                ie_ok += 1

    return {
        "ok": len(errors) == 0,
        "stream_id": stream_id,
        "witness_entries": len(w_entries),
        "seals": len(seals),
        "frozen_files_pinned": len(sums_map),
        "frozen_leaf_checks": frozen_checked,
        "hourly_inclusion_ok": f"{hd_ok}/{len(hd_rows)}",
        "impulse_events_ok": f"{ie_ok}/{ie_total}",
        "bitcoin_confirmed": btc_confirmed,
        "bitcoin_pending": btc_pending,
        "errors": errors,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify Kairos Triad + Impulse public OOS witness stream.")
    ap.add_argument("--ots-info", action="store_true")
    ap.add_argument("--check-bitcoin-api", action="store_true")
    ap.add_argument("--ots-bin", default="ots")
    args = ap.parse_args()
    res = verify_dir(Path(__file__).resolve().parent, check_ots_info=args.ots_info, check_bitcoin_api=args.check_bitcoin_api, ots_bin=args.ots_bin)
    print(json.dumps(res, indent=2))
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
