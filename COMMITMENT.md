# Cryptographic commitment

## Current release: v1.2

`HASHES.sha256` lists the SHA-256 of every file in this release: the paper, the proof, the scripts, the data and the Lean file. It excludes only itself, its `.ots` proof and this file. Its own SHA-256 is the single fingerprint of the release:

```
14df5aa4a55cc915a8083a2d28adedace88f536f17dac6d234f4820b9c3dab44
```

`HASHES.sha256.ots` is the OpenTimestamps proof of that file. It was submitted on 2026-11-28 to four public calendars (alice and bob at opentimestamps.org, eternitywall, catallaxy), which anchor it in Bitcoin. Until a Bitcoin block confirms it, `ots verify` reports it as pending. The upgraded, self-contained proof will be committed once it is confirmed.

## Earlier releases

v1.1 was stamped with fingerprint `e54ceb53a25b73987978916d3032022e610a109bf9ad94ea3d33205ce79828a2`. v1.2 corrects the author list: Angel Miranda is the sole author. It changes only the paper (the author line), README and CITATION; the proof, scripts, data and Lean file are byte-identical.

### v1.0

v1.0 was stamped earlier the same day with fingerprint `fd5dc3b0defcf702338a9cc7c8b8fdab0b6cf357a314c39748ac41d4331cdbef`. Its manifest and `.ots` are at tag `v1.0` and in the v1.0 release assets.

v1.1 changes only the paper (authors, layout, a figure), README, RESULTADO and CITATION. The proof, scripts, data and Lean file are byte-identical. You can check this by diffing the two manifests.

## Verify

```sh
shasum -a 256 -c HASHES.sha256     # every file matches the commitment
shasum -a 256 HASHES.sha256        # prints the fingerprint above
ots verify HASHES.sha256.ots       # Bitcoin-anchored date (pip install opentimestamps-client)
```
