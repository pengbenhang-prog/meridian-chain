# What is committed here

This repository is the design record for **MERIDIAN (MRD)**. It contains:

- `README.md` — the story, the parameters, the three-lock argument, the boundary.
- `mrd_address.py` — the address derivation, runnable as `python mrd_address.py`.

Not committed: `mrd_chain.py`, `mrd_crypto.py`, `mrd_wallets.py`, `mrd_app.py`,
`mrd_ui.py`, `make_logo.py`, and the `.docx` whitepapers.

**Why.** The tree this repository was cut from contains `wallets.vault` — a
757 KB Argon2id + AES-256-GCM keystore holding the private keys of the 50
accounts generated on the build machine. Publishing the whole tree makes an
accidental vault commit one `git add .` away. The reduced set keeps a runnable,
verifiable code artifact without carrying key material.

**What was actually exercised before this repository existed.**

The crypto layer passed 10/10 self-tests, including three that matter:

1. replacing any one of the three signatures with a fresh one is rejected;
2. changing a single byte of the message is rejected;
3. the hash key refuses to sign a 17th time (bounded one-time capacity).

The address module round-trips: a 43-character address validates, and a
single-character edit fails the 1-byte checksum.

50 accounts were generated, sealed, reopened and signed with; then 15 blocks
were mined with the block reward split evenly across all 50 addresses:
total 742.500 MRD, 14.850 MRD per account, spread 0.0000%, and `audit()`
returned no error with the cumulative supply including the 1% protocol reserve.

MERIDIAN runs its demo target at ~2^19 hashes per block with a 25-second
target block time; the console reached 39 blocks / 1,980.000 MRD while the
retarget window was still being filled.

The figures in `README.md` are those measurements, not marketing.

**On the withheld modules.** Nothing about the design depends on unpublished
constants: every parameter needed to rebuild the chain, the emission curve and
the signature schedule is in `README.md`, and the address module here shows the
hashing contract that the rest of the code uses.
