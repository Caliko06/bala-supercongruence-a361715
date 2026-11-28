# Cryptographic commitment

`HASHES.sha256` lists the SHA-256 of every file in release v1.0: the paper, the proof, the scripts, the data and the Lean file. It excludes only itself, its `.ots` proof and this file. Its own SHA-256 is the single fingerprint of the release:

```
fd5dc3b0defcf702338a9cc7c8b8fdab0b6cf357a314c39748ac41d4331cdbef
```

`HASHES.sha256.ots` is the OpenTimestamps proof of that file. It was submitted on 2026-11-28 to four public calendars (alice and bob at opentimestamps.org, eternitywall, catallaxy), which anchor it in Bitcoin. Until a Bitcoin block confirms it, `ots verify` reports it as pending. The upgraded, self-contained proof will be committed once it is confirmed.

## Verify

```sh
shasum -a 256 -c HASHES.sha256     # every file matches the commitment
shasum -a 256 HASHES.sha256        # prints the fingerprint above
ots verify HASHES.sha256.ots       # Bitcoin-anchored date (pip install opentimestamps-client)
```

The git tag `v1.0` and the GitHub release carry the same fingerprint.
