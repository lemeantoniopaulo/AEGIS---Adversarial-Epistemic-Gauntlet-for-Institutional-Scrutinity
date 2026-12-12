# AEGIS
**Adversarial Epistemic Gauntlet for Institutional Scrutiny**

*Nulla auctoritas supra probationem.*

Open research project for symmetrical, evidence-based adversarial auditing of arguments, forensic reports, scientific research and institutional decisions.

## Status
- **v0.6.0:** procedural LLM-hosted baseline.
- **v0.7.0:** proposed experimental validation roadmap; not empirically validated.
- No autonomous agents, certified forensic instrument, independent replication or automatic legal determination is claimed.

## Architecture
Five auditability gates (G00–G04), eight epistemic engines (Van Dijk, Lakatos, Mayo, Pearl, Haack, Laudan, Albert, Toulmin), three adversarial passes, source integrity and Forensic Epistemic Assurance.

## Start here
- [Consolidated specification (Portuguese)](docs/specification/AEGIS-v0.6.0-Consolidated.md)
- [Host-neutral procedural skill](plugins/aegis-audit/skill.md)
- [Traceability](docs/architecture/TRACEABILITY.md)
- [Release Integrity Protocol (RIP v1.1.0)](docs/governance/AEGIS-RIP.md)
- [Release SHA-256 manifest](releases/v0.6.0/SHA256SUMS) | [Verification report](releases/v0.6.0/verification-report.json)
- [Experimental validation proposal](docs/roadmap/AEGIS-SPEC-005.md)
- [Benchmark datasheet](benchmark/DATASHEET.md)
- [Schemas](schemas/)
- [Contributing](CONTRIBUTING.md) | [Security](SECURITY.md)

## Run local structural checks
```sh
python -m unittest discover -s tests -v
```
These checks do not execute an LLM audit or establish epistemic accuracy.

## Principles
Apply identical evidential scrutiny to institutions, their critics and AEGIS itself. Separate documented text from external fact, inference, hypothesis, legal interpretation and value. Preserve uncertainty and counterevidence. Do not infer intent from a lack of corroboration.

Maintainer: [lemeantoniopaulo](https://github.com/lemeantoniopaulo). Documentation primarily in Portuguese. Repository slug retained as created.

## Status review (2026-12-11)
See [project status and release readiness](docs/PROJECT-STATUS-2026-12-11.md). This review does not change the v0.6.0 operational payload or certify a new release.
