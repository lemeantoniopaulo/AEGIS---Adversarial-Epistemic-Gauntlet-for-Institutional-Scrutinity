# AEGIS-RIP v1.1.0

Release Integrity Protocol. GitHub is canonical for public technical sources; private plugin manifests and corpus remain private. Drive stores controlled backups and documentation. Do not publish private data or credentials.

## Gates
- RIP-00: identify version, immutable source commit and destination release.
- RIP-01: enumerate all required paths; reject missing, extra or duplicate package entries.
- RIP-02: compare SHA-256 of raw bytes, never silently normalize. Record both hashes and any intentional transformation.
- RIP-03: check version, schemas, mappings and documentation; distinguish roadmap from released functionality.
- RIP-04: run structural and regression tests; report actual outcomes, not expected outcomes.
- RIP-05: review public payload for private corpus, credentials and personal metadata.
- RIP-06: produce full private ZIP, hash it separately, record publication and backup receipt.
- RIP-07: read back each destination, compare hashes and record limitations. Missing verification means pending, not passed.

## Procedure
Freeze source commit; generate a sorted manifest of SHA-256 per file, excluding the manifest itself. Store source commit and release ID in a separate receipt to avoid self-referential hashes. Run verifier before publication and after retrieval. Any mismatch blocks certification. Preserve earlier releases; never overwrite history. Changes require review, a new release when appropriate, and a guarded destination update. No automatic publication of private plugin manifests to public GitHub.

## Baseline
Version 0.6.0: nine shared operational files. Two terminal whitespace discrepancies were identified on 2026-12-10 and corrected in GitHub operational paths. Historical documentation copies are separate representations. Empirical validation is outside this protocol. ZIP backup and destination readback must be separately evidenced.

## Deterministic Release Reconstruction (DRR)
When the original archive cannot be retrieved, reconstruct only from the authenticated, immutable release inventory and complete file contents. Pin release ID before and after extraction; require all pages and all files, no missing or size-limited paths. For UTF-8 text, encode exactly as retrieved, check reported byte length, and retain SHA-256; for binary files require raw bytes. Reject unsafe or duplicate paths, symlinks, unsupported encodings and incomplete sources. Do not trim, normalize or regenerate content. An inventory or text response alone is not proof of original archive identity.

Distinguish payload integrity (complete path/byte digest match) from archive integrity (SHA-256 of a particular ZIP or TAR). For a reconstructed ZIP use sorted paths, fixed timestamps, fixed permissions and ZIP_STORED; compare extracted bytes and inventory against the source manifest, and repeat the build to test determinism. Preserve the manifest outside the archive to avoid self-reference. Record reconstruction method, tool version, source release, source commit, file count, per-file hashes, archive hash and verification results. Never label a reconstructed archive as the original archive. No private manifests or corpus may enter the public repository.

## Distribution order
For new releases: freeze canonical sources, resolve private distribution overlays, build and verify full private package, store it and its receipt in private Drive, read back and verify SHA-256, then publish with guarded release ID, then read back the active plugin. Record release ID and compare payload digests. If publication fails, preserve the candidate and earlier active release; do not claim completion. Public repository retains only the approved public payload and redacted receipts. A documentation revision does not imply a functional baseline revision.

## Acceptance
RIP-06/07 pass only after authenticated backup creation and byte-level readback, plus exact deployed payload comparison. Original archive identity is not required for DRR, and must be marked unverified unless measured. Structural tests do not establish empirical epistemic performance. A failed or unavailable step blocks certification for its affected scope.
