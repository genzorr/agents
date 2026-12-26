---
name: architecture-review
description: Find architecture, module-boundary, interface, and refactor opportunities in a codebase. Use when the user asks about scalability, modularity, large files, bad seams, testability, refactoring, deepening modules, or whether a design/codebase shape is good, or explicitly requests a comprehensive, exhaustive, repo-wide, or entire-codebase architecture audit. Audit-only by default.
---

# Architecture Review

Assess design. Edit code only on an explicit implementation request.

## Workflow

Use the user's concern, planned change or upcoming work. For ordinary work in a Harness project check the canonical owner's `harness snapshot`, task and parent slice. If none supplies a scope, use recent Git path history to prioritize repeatedly changed paths. Treat churn as a priority signal, not evidence of an architecture defect.

For independent review use the exact candidate, selected requirements, constraints and original evidence. Skip status, snapshots, prior findings and resume notes. If builder reasoning or prior verdicts leak before assessment, or you cannot isolate the target, preserve evidence and report independent review pending for a clean context.

Resolve `docs/` inside the installed skill or from the Agents root in source.

- If the user explicitly asks for a comprehensive, exhaustive, repo-wide, or entire-codebase audit, follow `docs/comprehensive-codebase-audit.md`. Architecture Review owns selection. All ordinary scoped reviews continue with this workflow.
- For changed topology, shared infrastructure, coordination or failure containment use `docs/whole-system-review.md`. Skip it for local refactors.
- When the reviewed change adds an entrypoint or touches durable behavior reachable from two or more entrypoints, use `docs/multi-entrypoint-capability-review.md`. Skip it when work stays behind one existing interface, entrypoints share only a product-free primitive, or the project already has one proven behavior path and the new work does not change it.

## Principles

Trace a real caller with Grep or Glob. Check requirements, prior design decisions, data, configuration, effects and tests. Identify knowledge that leaks into callers or changes that cross unrelated owners.

**Deletion test.** Imagine removing a module. Does its complexity disappear or spread to callers? Prefer hiding a real decision behind an interface callers can test. For example, if every client handles a lost acknowledgement differently, move reconciliation to the writer and test each public caller. A file split alone proves little. Prefer a safe vertical change over rearranging layers.

## Vocabulary

A module earns its place when it hides behavior behind a simpler interface. Count everything callers need to know, including ordering, failures and side effects.

Classify each dependency by how the caller can exercise it. For in-process behavior test the interface. For local-substitutable resources use a real temporary substitute. At a remote-owned boundary compare production and in-memory adapters. For true-external services isolate third-party effects behind a testable boundary. Introduce abstraction only for real variation, hidden complexity or an established pattern.

When consolidating calculations or rules compare guards, defaults, units, rounding, clamps, refusals and intentional variants. A correction needs a named domain authority. Leave unsupported choices open. Put discriminating inputs and evidence in Risk, Verification and any selected acceptance criteria. Baseline equivalence alone cannot establish scientific correctness.

## Output

Rank concrete opportunities by the cost to callers. It is valid to return no candidates, so do not fill a quota.

```markdown
Verdict: <short overall judgment>

Candidates:
1. <name>
   Files: <paths>
   Problem: <current friction>
   Proposed shape: <plain-English change>
   Dependency shape: <in-process | local-substitutable | remote-owned | true-external>
   Why it helps: <locality/leverage/testability>
   Risk: <main risk or migration concern>
   Verification: <focused checks>

Recommended next step: <select one candidate for proportional preparation | No action>
```

When no candidate clears the bar, give the verdict, `Candidates: None` with the reason and `Recommended next step: No action`.

## Rules

Stop for selection. Resolve one user-selected candidate at a time with the project's requirements, evidence and record owners. `/prepare-change` is optional. After selection, do not develop implementation detail for or schedule unselected candidates.

Do not create tasks directly during the review. If asked to retain other candidates, use the active writer's proposal route without elaborating or scheduling them. For Harness inbox items use `harness add-inbox` at the record root or `/harness-record` when available.

Create reports or diagrams only on request. For diagrams use the requested format directly or `/archify` when available.
