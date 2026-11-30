---
name: systemic-diagnosis
description: Experimental, optional lens for recurring or cross-boundary problems that survive local fixes or plausibly involve delays, feedback, incentives, or backfiring effects. Use only when the user explicitly requests systemic diagnosis. Adds evidence labels, causal mapping, refutation, and cheapest-test selection without replacing a driver or requiring a systemic method.
---

# Systemic Diagnosis

Use this experimental lens only when the user explicitly invokes it or asks for systemic diagnosis and the problem recurs, spans components or teams, survives local fixes, or plausibly involves delayed or backfiring effects. Do not infer activation from the shape of an ordinary task. Normal uncertainty handling, source checking, and bounded software diagnosis remain with the active workflow. Do not use this lens as a mandatory global method, router, workflow, or swarm. An active driver remains responsible for sequencing, decisions, actions, and the final result.

## Lens

1. Frame the outcome gap, system boundary, relevant actors, and time horizon. Use breadth before
   depth: separate the latest event from the pattern over time, then scan structure and assumptions
   before choosing one load-bearing branch to inspect deeply.
2. Map only material structure: actors or components, rules, ownership, incentives, capacity, delays,
   and causal links. Identify reinforcing or balancing loops only when evidence supports them; never
   force a diagram, loop, or single root constraint.
3. Label load-bearing claims as **observed/measured**, **inferred**, or **hypothesized**. Seek
   disconfirming evidence, keep refuted branches visible, and name the cheapest test that would
   distinguish competing explanations.
4. Separate symptom relief from mechanism change. Run candidate interventions forward far enough to
   expose likely side effects or feedback, and quarantine plausible but untested ideas as ideas rather
   than causes or recommendations.
5. State whether the result is a supported verdict or a map of what to test next. Update the map,
   claim labels, confidence, and next test incrementally when new evidence arrives; do not rewrite
   earlier uncertainty into certainty.

When a diagnosis may support reusable guidance or a default, open `docs/claim-discipline.md` after labeling the claims. Use it to bound supported conditions, alternatives, counterevidence, explicit non-claims, and the separate downstream decision; this reference does not replace systemic causal mapping or the active driver's authority.

For a compact situational selector and progressive disclosure order, open
`docs/systemic-diagnosis-selector.md`.

When the diagnosis depends on integration topology, a shared substrate, interacting controllers, or
recovery across several components, also open `docs/whole-system-review.md`. Skip that reference when
the problem and its effects stay behind one local boundary.

## Composition boundary

Keep existing ownership: `diagnose` drives a bounded software fault; `explain` maps code context;
`architecture-review` examines module and interface shape; `prepare-change` helps resolve unsettled design decisions where available;
`design-experiment` freezes an empirical test. For branch-space or independent refutation that exceeds one context, use the host's available orchestration with explicit authorization. Claude Code can use `prepare-dynamic-workflow` when its native Workflow tool is available. This lens adds questions and evidence discipline;
it never takes lifecycle ownership or relaxes another skill's protocol.
