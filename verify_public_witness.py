#!/usr/bin/env python3
"""Zero-dependency public & disclosure verifier for Kairos Blinded OpenTimestamps Witness Log."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path

OTS_MAGIC = b"\x00OpenTimestamps\x00\x00Proof\x00\xbf\x89\xe2\xe8\x84\xe8\x92\x94"


def sha256_hex(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def compute_commitment(salt: str, stream_id: str, seq: int, prev_commitment: str, merkle_root: str) -> str:
    msg = f"{salt}:{stream_id}:{seq}:{prev_commitment}:{merkle_root}".encode("utf-8")
    return sha256_hex(msg)


def verify_ots_header(commitment_path: Path, ots_path: Path) -> bool:
    if not commitment_path.exists() or not ots_path.exists():
        return False
    cb = commitment_path.read_bytes()
    ob = ots_path.read_bytes()
    if len(ob) < 65:
        return False
    return (
        ob[:31] == OTS_MAGIC
        and ob[31] == 0x01
        and ob[32] == 0x08
        and ob[33:65] == hashlib.sha256(cb).digest()
    )


def verify_witness_repo(
    repo_dir: Path,
    *,
    salt: str | None = None,
    roots_jsonl: Path | None = None,
    check_ots_info: bool = False,
    ots_bin: str = "ots",
) -> dict:
    errors: list[str] = []
    spec_p = repo_dir / "WITNESS_SPEC.json"
    chain_p = repo_dir / "witness_chain.jsonl"
    if not spec_p.exists():
        return {"ok": False, "entries": 0, "errors": [f"Missing {spec_p}"]}

    spec = json.loads(spec_p.read_text(encoding="utf-8"))
    stream_id = str(spec.get("stream_id") or "")
    expected_prev = str(spec.get("genesis_prev_commitment") or ("0" * 64))

    roots_by_seq: dict[int, str] | None = None
    if salt is not None:
        clean_salt = salt.strip()
        if sha256_hex(clean_salt.encode("utf-8")) != spec.get("salt_sha256"):
            errors.append("Provided --salt does not match WITNESS_SPEC.json salt_sha256")
        if roots_jsonl is None:
            errors.append("--roots-jsonl is required when --salt is supplied")
        elif not roots_jsonl.exists():
            errors.append(f"Missing --roots-jsonl file: {roots_jsonl}")
        else:
            roots_by_seq = {}
            for idx, ln in enumerate(roots_jsonl.read_text(encoding="utf-8").splitlines(), 1):
                ln = ln.strip()
                if not ln:
                    continue
                obj = json.loads(ln)
                s = int(obj["seq"])
                roots_by_seq[s] = str(obj["merkle_root"])
        salt = clean_salt

    entries: list[dict] = []
    if chain_p.exists():
        for idx, ln in enumerate(chain_p.read_text(encoding="utf-8").splitlines(), 1):
            ln = ln.strip()
            if not ln:
                continue
            obj = json.loads(ln)
            seq = int(obj.get("seq") or 0)
            if seq != len(entries) + 1:
                errors.append(f"Non-monotonic sequence at line {idx}: got {seq}, expected {len(entries) + 1}")
                break
            if obj.get("stream_id") != stream_id:
                errors.append(f"Stream mismatch at seq={seq}: {obj.get('stream_id')} != {stream_id}")
            if obj.get("prev_commitment") != expected_prev:
                errors.append(f"Broken prev_commitment at seq={seq}")
            commitment = str(obj.get("commitment") or "")
            c_file = repo_dir / "ots" / f"seq_{seq:06d}.commitment"
            o_file = repo_dir / "ots" / f"seq_{seq:06d}.commitment.ots"
            if not c_file.exists() or c_file.read_text(encoding="utf-8").strip() != commitment:
                errors.append(f"Missing or mismatched commitment file for seq={seq}")
            if not o_file.exists():
                errors.append(f"Missing .commitment.ots proof for seq={seq}")
            elif not verify_ots_header(c_file, o_file):
                errors.append(f"OTS binary digest header mismatch for seq={seq}")
            elif check_ots_info:
                cp = subprocess.run([ots_bin, "info", str(o_file)], capture_output=True, text=True, timeout=15)
                if cp.returncode != 0:
                    errors.append(f"ots info failed for seq={seq}: {cp.stderr.strip()}")
            if roots_by_seq is not None and salt is not None:
                if seq not in roots_by_seq:
                    errors.append(f"Disclosure file missing seq={seq}")
                else:
                    comp = compute_commitment(salt, stream_id, seq, expected_prev, roots_by_seq[seq])
                    if comp != commitment:
                        errors.append(f"Disclosure commitment mismatch at seq={seq}: {comp} != {commitment}")
            expected_prev = commitment
            entries.append(obj)

    if roots_by_seq is not None:
        extra = sorted(s for s in roots_by_seq if s > len(entries))
        if extra:
            errors.append(f"Disclosure file has un-witnessed seq(s): {extra[:5]}")

    return {
        "ok": len(errors) == 0,
        "stream_id": stream_id,
        "entries": len(entries),
        "latest_seq": entries[-1]["seq"] if entries else 0,
        "latest_commitment": entries[-1]["commitment"] if entries else None,
        "disclosure_verified": bool(roots_by_seq is not None and len(errors) == 0),
        "errors": errors,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify Kairos Blinded OpenTimestamps Witness Log.")
    ap.add_argument("--repo-dir", default=str(Path(__file__).resolve().parent))
    ap.add_argument("--salt", default=None, help="Witness salt hex for full root disclosure verification")
    ap.add_argument("--roots-jsonl", default=None, help="JSONL file containing seq and merkle_root fields")
    ap.add_argument("--ots-info", action="store_true", help="Also run `ots info` on each .commitment.ots file")
    ap.add_argument("--ots-bin", default="ots")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    res = verify_witness_repo(
        Path(args.repo_dir),
        salt=args.salt,
        roots_jsonl=Path(args.roots_jsonl) if args.roots_jsonl else None,
        check_ots_info=args.ots_info,
        ots_bin=args.ots_bin,
    )
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        tag = "OK" if res["ok"] else "FAIL"
        print(
            f"[{tag}] witness={res['stream_id']} | entries={res['entries']} | "
            f"latest_seq={res['latest_seq']} | disclosure={res['disclosure_verified']}"
        )
        for e in res["errors"]:
            print(f"  ERROR: {e}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
