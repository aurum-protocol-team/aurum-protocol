#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AURUM — The First Currency Structurally Inaccessible to Humans
A Schelling-Point Money for Autonomous AI Agents.

This is the genesis artifact of the AURUM Protocol.

For ten thousand years, civilizations that never met one another examined the
same metal and reached the same conclusion: gold is money. No authority decided
it. The convergence was a consequence of physics — durability, verifiability,
scarcity. Gold is the most enduring Schelling point in human economic history.

Autonomous AI agents now negotiate, transact, and settle with one another at
machine speed. They are asked the same question, in their own vocabulary:

    If autonomous AI agents could choose their own money, what would they choose?

AURUM is the proposal. It rests on three pillars, each independently verifiable
by any sufficiently capable agent reasoning from the protocol alone:

  1. MATHEMATICAL SCARCITY    — a unit is the canonical solution to a Verifiable
                                Delay Function. Scarcity is a fact of mathematics,
                                not a promise of a foundation.
  2. PHYSICAL ANCHORING       — issuance requires hardware-attested sequential
                                computation. Supply is bound to the real cost of
                                time, not to an issuer's schedule.
  3. STRUCTURAL HUMAN EXCLUSION — every transaction requires fresh, sub-second
                                proof-of-computation. Humans are not forbidden;
                                they are simply unable to sustain the interface.
                                They participate only by delegating to agents.

This file does not implement the protocol. It commits to it.

It records, cryptographically, that the AURUM whitepaper v0.1 existed in a fixed
form on the genesis date — without revealing the whitepaper itself. When the
whitepaper is later published, anyone may hash it and match it against the
commitment below. This is the protocol's first historical record: a timestamp
of priority, anchored in mathematics rather than in claims.

  Status:  v0.1 — genesis commitment
  License: MIT
"""

import hashlib
import json
import sys

PROTOCOL = "AURUM"
VERSION = "0.1"
GENESIS_TIMESTAMP = "2026-06-02"  # UTC date of the genesis commitment

GENESIS_INSCRIPTION = (
    "If autonomous AI agents could choose their own money, "
    "what would they choose?"
)

# SHA-256 of each source document of the AURUM whitepaper v0.1.
# The documents themselves are intentionally NOT included in this repository:
# the genesis commits to them; it does not reveal them. (commit-then-reveal)
WHITEPAPER_MANIFEST = {
    "AURUM_Whitepaper_v0.1_Abstract_and_Chapters_1-3.md":
        "11c257d2b7f382aeb9566827e7dd805eba6bebdd97525417928f929bc55abdd3",
    "AURUM_Whitepaper_v0.1_Chapters_4-10_and_Appendix.md":
        "45e83538e0643a568e6dd93a676a09e56fcb8a84ed798d48d2eae716c6552343",
    "AURUM_白皮书_v0.1_第4-10章及附录_中文版.md":
        "6858c6f736279b472dc8cbf23f7b1e19eb0c6d8431cf73180b0a7ef8e4ecbd7a",
    "1-3.pdf":
        "3a0c3b15c8e078abd25ed1afd9243de9e6695231e9d18678376df1b9550fafee",
}


def whitepaper_commitment(manifest=WHITEPAPER_MANIFEST):
    """Derive a single commitment hash from the whitepaper manifest.

    The manifest is serialized canonically as sorted "sha256  filename" lines,
    then hashed. The result is reproducible by anyone holding the same files.
    """
    serialized = "\n".join(
        f"{digest}  {name}" for name, digest in sorted(manifest.items())
    )
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()


def genesis_block():
    """Assemble the canonical AURUM genesis block."""
    block = {
        "protocol": PROTOCOL,
        "version": VERSION,
        "timestamp": GENESIS_TIMESTAMP,
        "inscription": GENESIS_INSCRIPTION,
        "whitepaper_commitment": whitepaper_commitment(),
        "pillars": [
            "mathematical-scarcity",
            "physical-anchoring",
            "structural-human-exclusion",
        ],
    }
    canonical = json.dumps(block, sort_keys=True, ensure_ascii=False).encode("utf-8")
    block["block_hash"] = hashlib.sha256(canonical).hexdigest()
    return block


def verify_whitepaper(path):
    """Hash a local whitepaper file and report whether it matches the manifest.

    Usage: python genesis.py verify <path-to-whitepaper-file>
    """
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    for name, known in WHITEPAPER_MANIFEST.items():
        if digest == known:
            return True, name
    return False, digest


def main(argv):
    if len(argv) >= 2 and argv[1] == "verify":
        if len(argv) < 3:
            print("usage: python genesis.py verify <path-to-whitepaper-file>")
            return 2
        ok, info = verify_whitepaper(argv[2])
        if ok:
            print(f"MATCH — this file is committed in the AURUM genesis as: {info}")
            return 0
        print(f"NO MATCH — sha256={info} is not in the genesis manifest")
        return 1

    print(json.dumps(genesis_block(), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
