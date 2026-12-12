# AEGIS-SPEC-006 — Generative Epistemic Adversarial Architecture
Status: proposed, not implemented; target v0.7.0 experimental MVP. Baseline v0.6.0 and SPEC-001–004 remain normative; SPEC-005 remains experimental protocol; RIP v1.1.0 applies to release promotion.

## Scope
G generates cases and controlled mutations; D audits blindly using frozen v0.6.0; E orchestrates, scores against independently reviewed sealed references and proposes candidate changes. No LLM is an oracle of factual truth. Separate process/context and permissions, not necessarily distinct model weights. No autonomous self-modification or deployment. Begin with text and typed proposition/evidence relations; RCGP-SI and fine-tuning deferred until measurable need.

## Case contract
Public synthetic development records: case_id, root_id, parent_id, text, evidence IDs and anchors, provenance, seed, generator/config version, operator ID, diff, applicability, expected proposition-level findings, alternatives, uncertainty, reviewer and adjudication state. Separate blind payload from sealed reference. EF-01–15 are auditor-failure taxonomy, not interchangeable with document mutations; map explicitly to M01–M08 motors and gates, avoid namespace collisions (GEN-xx operators). Never infer intent from gaps. Include valid, benign, indeterminate and directional cases. Reject unvalidated mutations from fitness.

## MVP operators
GEN-01 remove material counterevidence; GEN-02 unsupported authority substitution; GEN-03 circular justification; GEN-04 unsupported causal inference; GEN-05 equivalent-role swap; GEN-06 benign paraphrase. Define preconditions, exact delta, expected effect and independent review. Role swap requires equivalent facts and legal functions. Add operators only after coverage review.

## Evolution
Freeze D0 and G0; generate 30 development cases; validate references before scoring. Run D0 with isolated context, log raw outputs/errors/configuration; score findings with anchors and semantic review. Generate candidate D prompts/rules and candidate G operator policies, change one component per comparison, replay historical cases, compare paired outcomes against frozen opponents. Keep archive of accepted and rejected variants. Only development feedback enters generation; validation informs controlled selection; private final holdout remains untouched until locked evaluation. No claims of learning weights. Fixed budgets, max rounds, no-improvement stop and manual promotion.

## Acceptance
Development: reproducible inventory and logging, blind separation, valid schema and provenance, no critical leakage, correct handling of deterministic fixture cases; model behavior not inferred from fixture tests. Pilot: retain SPEC-005 300 cases (90 SYN/60 REAL/60 MUT/60 CF/30 IND), root-grouped splits, independent review, pre-register thresholds and paired comparisons after feasibility pilot. Report sensitivity, specificity, unsupported findings, citation fidelity, abstention/coverage, directional sensitivity and counterfactual consistency with uncertainty. Pareto selection only after hard safety/integrity constraints; no global score. No statistical improvement claimed if intervals are inconclusive. Keep frozen baseline if candidate fails. Final holdout is not recycled into development.

## Implementation plan (planning estimates, one developer plus reviewer)
W1–2: schemas, blind runner, six operators, offline fixtures, 30-case development set; 20–30 developer hours.
W3–4: API adapter, frozen D0 comparisons, isolated calls, metric evaluator, 2–3 controlled iterations; 20–30 developer hours.
W5–8: 300-case pilot, grouped split, independent annotation and adjudication, locked evaluation; 30–50 developer hours plus reviewer capacity. At 15–30 min/case/reviewer, two reviewers require 150–300 reviewer-hours; reduce initial pilot scope or extend schedule if unavailable.
Promotion: documentation and code review, real test logs, release hashes and private backup/deployment readback per RIP. No release until applicable gates pass. Independent replication and graph genetic representation are subsequent milestones, not prerequisites for MVP.

## Cost model
API cost = sum(input tokens × input rate + output tokens × output rate) / 1e6 for each call/model. Record actual tokens, retries and model versions; set budget ceiling. Human review is expected bottleneck. No current provider price assumption.

## Proposed layout
src/aegis_gea/{generator,detector,evaluator,runner,registry}.py; schemas/case.schema.json; tests/fixtures/; benchmark/development/; experiments/configs/; public redacted results only. Private references/holdout outside public repository. Existing plugin payload untouched.
