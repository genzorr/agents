---
name: design-experiment
description: Freeze an experiment Protocol (question, baseline, units, metrics, gates, commands, artifacts, abort conditions, deviation policy) before anything runs, and distinguish exploratory, confirmatory, and regression commitments. Use when the user asks to design an experiment, invokes design-experiment or /design-experiment, wants to freeze a Protocol before running or comparing against a baseline, or needs a portable Protocol identity ahead of execution.
---

# Design Experiment

Freeze one [Protocol](templates/protocol.md), its [baseline manifest](templates/baseline-manifest.md), and the [experiment ledger](templates/experiment-ledger.md) before execution. For completed work, use Review Experiment. For one feasibility question, use an authorized disposable probe directly or through Prepare Change where installed.

Read the [portable contract](docs/experiment-protocol-readout-contract.md#2-frozen-protocol-identity) for frozen fields, closed run sets and compatible formatting. For decision-bearing work or reusable guidance, read [Claim Discipline](docs/claim-discipline.md) and choose the weakest useful claim the measurements could actually distinguish.

1. Identify the decision, comparator and possible outcomes. Use exploratory mode for learning with explicitly limited gates, confirmatory for a predeclared falsifiable threshold, and regression for a predeclared tolerance against an existing baseline. Resolve choices that affect the claim, risk or resources with the responsible person. Take established commands and constraints from the project.
2. Fill the existing template fields. Identify the experimental unit, intervention, control, planned variation, covered conditions and why they suffice. Name primary, guardrail, diagnostic and resource metrics as applicable. Record practical gates, exclusions, uncertainty and missing-run treatment, evidence destinations and abort rules before observing results. An unresolved consequential choice blocks a confirmatory or regression freeze. An exploratory Protocol may record a genuine unknown with an explicit limit on what it can establish.
3. Use a reproducible baseline with immutable source, data, config and environment references. Freeze the exact commands and a finite, ordered `run_set`. An unscheduled set may be empty at freeze and is still closed. Use the [canonical digest recipe](docs/experiment-protocol-readout-contract.md#compute-the-protocol-digest) from the contract. Keep the template marker `<!-- Frozen by design-experiment.` and the exact section names for Harness. Give the Protocol a fresh identity, conventionally `<slug>-<YYYYMMDD>-<digest-prefix>`, and report the id, digest, mode and all three artifact paths.

Any change to a frozen field requires a successor Protocol. The ledger records what ran against the identity. For an execution handoff, pass the id, digest, path and routing or stop conditions to Goal Prompt where available. The Protocol owns the scientific commitments. Never run the experiment or write its Readout here. Never mutate an Area Brief. Never authorize adoption or a default change. Those are separate decisions.
