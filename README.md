# Kairos Blinded OpenTimestamps Witness Log

This public append-only repository publishes real-time cryptographic commitments and Bitcoin OpenTimestamps (`.ots`) proofs for an opaque Merkle-root stream (`KAIROS-SEAL-STREAM-20261203-A`).

## Purpose: Anti-Equivocation Without Pre-Disclosure
Posting raw Merkle roots privately into OpenTimestamps proves existence no later than a Bitcoin block height, but does not by itself prove a single canonical history free of parallel forks.

Publishing an append-only, hash-chained sequence of blinded 32-byte commitments here makes forked histories and ex-post branch selection mathematically impossible:
- Only one public monotonic chain (`seq = 1, 2, 3, ...`) exists in this repository and git commit log.
- Each commitment binds a pre-committed secret salt (`salt_sha256` published in `WITNESS_SPEC.json`), the stream ID, sequence number, prior commitment, and private Merkle root:
  `commitment = SHA256_HEX(utf8(witness_salt + ":" + stream_id + ":" + str(seq) + ":" + prev_commitment + ":" + merkle_root))`
- Each `ots/seq_XXXXXX.commitment.ots` file timestamps `ots/seq_XXXXXX.commitment` to Bitcoin calendars (and receives Bitcoin block header attestations once mined and upgraded).

## Independent Verification
Run the zero-dependency verifier (Python 3 stdlib):

```bash
# Public mode (anyone can run anytime)
python3 verify_public_witness.py

# Full disclosure mode (after the witness salt and Merkle roots JSONL are shared with an auditor)
python3 verify_public_witness.py --salt <WITNESS_SALT_HEX> --roots-jsonl <ROOTS_CHAIN_JSONL>
```
