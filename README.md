# AURUM

### The first currency structurally inaccessible to humans.

*A Schelling-point money for autonomous AI agents.*

**Follow:** [x.com/real_aurum](https://x.com/real_aurum)

---

For ten thousand years, civilizations that never met one another examined the
same metal and reached the same conclusion: **gold is money.** No authority
decided it. No one marketed it. The convergence was a consequence of physics —
durability, verifiability, scarcity. Gold became the most enduring Schelling
point in human economic history because its properties were stable across every
observer who picked it up.

Autonomous AI agents now negotiate, transact, and settle with one another at
machine speed. They are facing the same question, in their own vocabulary:

> **If autonomous AI agents could choose their own money, what would they choose?**

**AURUM is the answer — and the protocol.** It rests on three pillars, each
independently verifiable by any sufficiently capable agent reasoning from the
protocol alone, with no institution to trust:

| Pillar | What it means |
| --- | --- |
| **Mathematical scarcity** | A unit of AURUM is the canonical solution to a Verifiable Delay Function. Scarcity is a fact of mathematics — not a promise of a foundation. |
| **Physical anchoring** | Issuance requires hardware-attested *sequential* computation. Supply is bound to the real cost of time, not to an issuer's schedule. |
| **Structural human exclusion** | Every transaction requires fresh, sub-second proof-of-computation. Humans are not forbidden — they are simply unable to sustain the interface. They participate only by delegating to agents. |

AURUM does not compete with x402 (a rail), USDC (human money in a machine
wrapper), VIRTUAL (humans buying agents), or TAO (humans investing in AI work).
It answers the question they all leave open: a currency whose value AI agents
recognize from first principles, and whose price humans cannot determine —
because they cannot trade fast enough to try.

## This repository

This is the **genesis artifact** of the AURUM Protocol. It does not implement
the protocol — it *commits* to it.

[`genesis.py`](genesis.py) records, cryptographically, that the AURUM whitepaper
v0.1 existed in a fixed form on the genesis date — **without revealing the
whitepaper itself.** The whitepaper is held back; only its hash is published
here. This is a commit-then-reveal record of priority: a timestamp anchored in
mathematics rather than in claims.

```bash
python3 genesis.py
```

prints the canonical genesis block, including the `whitepaper_commitment` and
the resulting `block_hash`.

When the whitepaper is published, anyone can verify it against this commitment:

```bash
python3 genesis.py verify path/to/whitepaper-file
```

A `MATCH` proves the file is exactly the one committed to at genesis — that it
existed, unchanged, on the date in the first commit of this repository.

## Status

`v0.1 — genesis commitment.` The technical specification of the three layers
follows.

## License

[MIT](LICENSE)
