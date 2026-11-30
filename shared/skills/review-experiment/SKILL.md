---
name: review-experiment
description: Review a completed experiment run against its frozen Protocol and baseline, separating execution validity, observations, interpretation, scope/caveats, and reuse/do-not-repeat from the Area Brief impact and adoption/ADR decisions. Use when the user asks to review an experiment, invokes review-experiment or /review-experiment, wants to write or validate a Readout for a Protocol's closed run set, or needs to hand a completed run off toward an Area Brief update or ADR decision without prejudging it.
---

# Review Experiment

Review completed execution against its frozen Protocol and baseline. Produce one Readout that separates execution, observations, interpretation and decisions. If the work still needs a Protocol, use Design Experiment first. Open the [portable contract](docs/experiment-protocol-readout-contract.md) for identity, canonical writes and corrections.

1. Verify the original Protocol id and [canonical digest](docs/experiment-protocol-readout-contract.md#compute-the-protocol-digest). Review only runs already in its closed set. Use the complete ordered set for a Harness Runs packet. Stop on an identity or run-set mismatch. Changing the Protocol requires its own successor.
2. Inspect the baseline manifest, raw observations and execution evidence. Record whether execution was valid, invalid or partial before judging the result against the gates. Link measured facts to artifacts. Record missing or invalid runs and counterevidence. Obtain any missing measurements or the decision owner's interpretation when needed. Preserve uncertainty where the evidence is incomplete. Use [Claim Discipline](docs/claim-discipline.md) when the result may inform reusable guidance.
3. State what the evidence supports under the tested conditions, the important limitations and what to reuse or avoid repeating. Record Area Brief and adoption dispositions separately, with the decision owner. Use the exact field vocabulary in the [portable contract](docs/experiment-protocol-readout-contract.md#3-flat-portable-fields). Link baseline and commands through the Protocol identity.

In an authorized Harness project, [use the canonical writer](docs/experiment-protocol-readout-contract.md#use-the-canonical-harness-writer). For a Harness Runs packet, retain its date, complete ordered runs and exact deterministic destination. Stop if the receipt differs. A material correction creates a successor through Harness and keeps its predecessor. If no canonical project owns the work, fill the [traveling Readout](templates/readout.md). The contract governs a later one-way import.

Never run the experiment or fabricate observations. Never mutate an Area Brief. Never authorize adoption or a default change. An Area Brief update or ADR has its own owner and explicit action. A successfully written record proves that the workflow completed. Scientific support depends on the evidence.
