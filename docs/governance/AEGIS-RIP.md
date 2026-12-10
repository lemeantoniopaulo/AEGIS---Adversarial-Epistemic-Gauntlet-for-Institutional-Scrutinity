# AEGIS-RIP v1.0.0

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
