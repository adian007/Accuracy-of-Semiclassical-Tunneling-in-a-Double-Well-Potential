# M6 runner handoff

## Authorized execution

The owner authorized a commit-only runner. It staged the three already-reviewed D003 paths as baseline commit `dbdf399f2385dd29f28194a0f4d4de2e2bf67d82`, then staged exactly the 99 allowlisted paths as research commit `aac740e20b8267b80d07d115307aafe1dcacd85c`. Neither commit contains the original report. The research commit contains no protected paths. The staged path sets were checked before each commit and the committed path sets afterwards. A Git archive of the research revision passes the protection check.

## Verified producing replay

M6 passes. Replayed the DVR scan, isolated blind HO solve, and comparison from source at the research commit. The calculation records and the threshold classifications match the archived data exactly after excluding fresh run metadata and input digests derived from it. Replayed the low-barrier, high-precision, and independent benchmark commands. Their numerical records match. D003 changes the comparison reference for the low-barrier case and preserves the computed energies. Rebuilt the manuscript from a Git archive and confirmed that its rendered pages match the audited PDF.

The manuscript claim rows name the research commit as the verified producing **replay** revision. The historical artifacts retain their original run metadata. Git's LF normalization changed the committed byte representation of some text files. The archived input digests can be reproduced from the committed blobs with their original CRLF line endings. The fresh comparison records digests of its actual replay inputs.

Windows fast suite: `16 passed, 1 deselected in 20.60s`. Protection: `PROTECTED OK` in both the working tree and the Git archive. M0 remains open. There is no configured GitHub remote and no hosted run was started. `state/DONE` remains absent.

## Pre-authorization record

The notes below record the pre-authorization state and the constraints the scoped runner observed.

The index is empty and HEAD is the scaffold. The working tree contains the research, an explicitly excluded original report, and a pre-existing protected-file delta from D003. Both checked-in runners fall back to planning when the backlog is complete and stage the entire working tree. The PowerShell dry-run flag skips the agent invocation but still reaches Git mutations. Neither runner supports a commit from an explicit allowlist. No runner or Git mutation was started.

[m6_commit_allowlist.txt](m6_commit_allowlist.txt) contains the exact repository-relative paths for the non-protected research snapshot, including the source, configuration, output artifacts, manuscript, tests, and audit records. A maintainer-authorized commit-only runner needs to stage precisely those files and verify the resulting index. The original report, ignored outputs and caches, and protected paths are outside this list.

The present green working tree includes a prior D003 change to `tests/test_oracles.py`, `tests/golden/reference_values.json`, and `state/protected.sha256`. These files were preserved byte for byte in this audit. The scaffold lacks that change. For a green clean checkout, the owner-controlled runner must first carry those existing D003 bytes as a separate reviewed baseline change or supply a base that already contains them. The research allowlist cannot establish a clean-checkout pass by relying on uncommitted protected bytes.

The manuscript audit traced all cited IDs to accepted ledger rows, producing commands, and present artifacts. The archived independent comparison's input hashes match the scan and blind result, and the blind result's manifest hash matches the coordinate file. All manuscript-producing commit fields remain pending. A snapshot commit alone establishes where the artifacts are stored. The runner must also tie each cited artifact to the corresponding producing source revision, using the original version where it can be recovered or recording and validating a replay from a committed checkout where sources have advanced.

M0 requires the intended GitHub repository remote and hosted Windows and Ubuntu workflow success on the producing revision. This checkout supplies neither a remote nor a producing revision. M6 requires the commit provenance above. The audit and local fast tests pass. Project sign-off remains withheld and `state/DONE` is absent.
