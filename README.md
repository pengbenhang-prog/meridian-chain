# MERIDIAN (MRD)

**子午线 — a self-contained research chain that ships its own three-lock signature stack,
its own miner console and wallet, and nothing else.**

> 一条经线穿过整张账本，任何一点都能定位到时间

No presale. No investors. No listing. No price. This repository is a technical
record, not an offering.

## What it is

MERIDIAN is a single-file-per-concern implementation of a Bitcoin-shaped chain: a
SHA-256 hash chain with a Merkle root per block, leading-zero proof of work with
an auto-adjusting target, and an account model with per-account nonce so a
replayed transaction is rejected. It runs entirely on 127.0.0.1: a mining
console on `8899` and a wallet on `8900`, both served from the same local
process, both reading the same SQLite chain.

## The part that is not Bitcoin

Bitcoin's ownership check is one signature family. MERIDIAN requires three, and
verifies all three on every spend:

| Lock | Primitive | Fails when |
|---|---|---|
| 1 | ECDSA secp256k1 | elliptic-curve discrete log falls |
| 2 | ML-DSA-87 (FIPS 204, level 5) | module-LWE lattice problems fall |
| 3 | WOTS+ / Merkle hash signature | SHA-256 one-wayness falls |

There is no code path that accepts a single signature. Replace any one of the
three signatures with a fresh one and verification fails; this is asserted in
the self-test, not just asserted in prose. Because the address is
`SHA-256(prefix || pk_ecdsa || pk_pq || hash_root)`, swapping an algorithm
behind a key does not change the address format.

Keys never touch disk in the clear: Argon2id (256 MiB, t=4, p=4) derives the
key, AES-256-GCM encrypts the vault, and the blob carries the magic
`MRDVAULT1`. The local auto-unlock passphrase protects a stolen *file*, not a
compromised *machine* — that boundary is written down instead of hand-waved.

## Supply, and why it is this number

| Parameter | Value |
|---|---|
| Total supply | 21,000,000 MRD |
| Smallest unit | 1 grain = 10^-18 MRD |
| Premine | 1% (210,000 MRD, protocol account, unspendable address format) |
| Halving | every 210,000 blocks |
| First-epoch reward | 49.500 MRD per block |
| Target block time | 25 seconds |
| Initial difficulty | ~2^19 hashes per block |
| Accounts on this machine | 50, rotating |

The emission curve is a formula, not a table: epoch *e* pays
`mineable / 2^(e+1) / 210000`. Anyone holding the two constants `210000` and
`49.5` can walk all forty epochs to zero without trusting a spreadsheet. That
is the whole argument for 21 million: it is small enough to check by hand.

## Mining, honestly

Proof of work here is SHA-256 over (prev, merkle, timestamp, target, miner, nonce).
The demo target is deliberately reachable on one laptop core — a few hundred
thousand hashes per second, blocks in seconds, difficulty then climbs as the
retarget window fills. This is a research chain; it is not competing for
hashrate and it says so.

Block rewards are split evenly across the 50 local accounts, so the wallet
page and the console's cumulative figure are the same number by construction.

## Read the whitepaper

`docs/` carries the 1.0 whitepaper in Chinese and English, plus the full
address/key listing for the 50 accounts generated on this machine. The text
edition of the whitepaper is reproduced below in condensed form for readers
who do not open Word files.

### Condensed whitepaper (1.0)

**Design premise.** A ledger needs three things to survive: an unambiguous
history, an ownership check that does not rest on a single mathematical
assumption, and a supply schedule a stranger can verify with a pen. MERIDIAN
answers each in the smallest form that still works.

**History.** Blocks are SHA-256 over a canonical header, chained by `prev`, with
a Merkle root over the transactions. Nodes recompute; nothing is trusted.

**Ownership.** Three independent signature families, all required. The design
assumes at least one of them outlives the others, and states plainly that if
SHA-256 itself falls, all three fall together.

**Supply.** 21,000,000 MRD, halving every 210,000 blocks, 1% withheld in an
unspendable protocol account so the curve can be audited against a fixed
ceiling.

**What could end it.** A working P=NP construction; a break of SHA-256
one-wayness; or a lattice break that takes ML-DSA-87 — the last one is the
only event that removes two locks in the same afternoon. The chain does not
claim to survive these; it claims to make the migration window measurable.

## Boundary

This is a **proof of concept**. No transaction was broadcast to any public
chain, no contract was deployed, no NFT was minted, no private key was spent.
The unit has no price, no liquidity, and confers no rights. Virtual-currency
business activity is regulated or prohibited in several jurisdictions;
technical feasibility is not legal permission. No "unbreakable" claim is
made anywhere in this repository — if that sentence ever appears in a fork,
it did not come from here.

## Repository layout

```
mrd_address.py      address derivation (prefix MRD, 43 chars, 1-byte checksum)
mrd_chain.py        headers, Merkle, PoW target, difficulty, SQLite, audit
mrd_crypto.py       three-lock keygen/sign/verify, Argon2id+AES-GCM vault, self-test
mrd_wallets.py      50-account generation and sealed keystore
mrd_app.py          hub + mining thread + two loopback HTTP servers
mrd_ui.py           the two pages, inlined CSS/JS, offline-capable
make_logo.py        the mark, drawn at 1024 and downsampled
docs/               whitepapers (zh / en) and the key listing
```

See `SOURCE.md` for exactly which of these files are committed here.
