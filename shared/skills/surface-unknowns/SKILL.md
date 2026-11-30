---
name: surface-unknowns
description: Surface consequential unknowns in a problem or active task, build enough orientation to distinguish what is known, assumed, missing, and decision-relevant, and route each material gap to the cheapest reliable resolution. Use only when the user explicitly invokes this skill or asks to identify unknowns or blind spots. Ordinary work keeps its active driver's normal evidence checking and uncertainty handling without starting a separate surface-unknowns pass.
disable-model-invocation: true
---

# Surface Unknowns

Run a bounded uncertainty pass that improves the user's or current agent's model of the problem and selects what should happen next. Surface consequential gaps; never promise a complete map. This pass is explicit: ordinary ambiguity, source checking, and assumption handling stay with the active workflow unless the user requests this skill.

## Composition Boundary

- **Explicit discovery pass:** Driver for the bounded orientation task. Own framing, inspection, minimum teaching, uncertainty triage, and one next-move recommendation, then stop.
- Keep exactly one driver active. If the requested pass overlaps a workflow that already owns implementation, diagnosis, mapping, or a decision, return the bounded finding to that driver rather than creating a parallel driver.
- Treat the four known/unknown quadrants from Thariq Shihipar's practitioner field guide as hypothesis-generating prompts, not empirically validated, exhaustive categories or mandatory stages. An item can move as evidence changes.
- Prefer the smallest intervention that can change the decision. The goal is useful orientation and safer progress, not maximum questioning.

## Scope

Use when the user invokes the skill or explicitly asks to identify unknowns or blind spots. Build a visible problem orientation and uncertainty map before recommending one next move. If the request is ordinary implementation, explanation, diagnosis, review, or system mapping without that request, leave it to the applicable active workflow.

## Workflow

1. **Frame the target.** Identify the goal or decision at stake, current phase, user's apparent starting point, decision authority, and bounded source surface. Infer low-risk context; ask only when a wrong frame would materially change the pass.
2. **Inspect before asking.** Read the available territory: project instructions, authoritative docs, source, tests, data, references, prior attempts, and current primary sources when the domain requires them. Record what was inspected and what remains inaccessible. Do not ask the user for facts the evidence can answer.
3. **Build minimum orientation.** Explain the problem in plain language, the few terms and mechanisms needed to reason about it, the main tensions, and what good could look like. When the user has little domain knowledge, teach enough structure before asking them to choose; do not interview them about facts they cannot yet evaluate. For a novice explicit pass, finish only when the user has enough structure to understand the next decision and why its plausible alternatives differ; use one concrete contrast or example when vocabulary alone is insufficient.
4. **Generate candidate unknowns.** Use four prompts:
   - What is settled by observed evidence or an explicit decision?
   - Which questions are already visible?
   - What tacit context, preference, or criterion may emerge only through concrete alternatives, examples, references, or prototypes?
   - Which failure paths, counterexamples, adjacent systems, external constraints, prior failed attempts, or missing coverage suggest blind-spot hypotheses?
5. **Prioritize by decision leverage.** Keep a gap when plausible resolutions would lead to different actions or a missing fact or authority blocks safe progress. Weigh consequence if wrong, difficulty of reversal, evidence gap, and resolution cost; prefer the route with the highest expected decision value net of inspection, delay, and interruption cost. Use qualitative judgment without invented probabilities.
6. **Assign authority and route.** Distinguish facts the territory owns, reversible discretion the agent owns, product or value choices the user owns, and external gates another authority owns. Select the cheapest reliable route from the table below.
7. **Hand off or return.** Produce the explicit-pass output contract and recommend one next move. If another workflow owns the resulting action, return the finding to that driver; do not absorb its lifecycle into this skill.

## Resolution Routes

| Unknown concerns | Route |
|---|---|
| Facts, existing behavior, or constraints | Inspect authoritative sources, code, tests, runtime evidence, or official current sources. |
| A consequential plan or product decision | Recommend an answer and ask one pointed question; use `prepare-change` where available when an unsettled design needs evidence and consequential choices resolved. |
| Tacit taste or “I will know it when I see it” | Present concrete alternatives or run an authorized disposable probe. |
| Feasibility | Use `prepare-change` where available. Otherwise run the authorized disposable probe directly for one question, with one entry command or URL and a bounded observation. Keep adoption and confirmatory claims with their owners. |
| A quantitative or causal claim | Use `design-experiment`. |
| Broken or unexplained runtime behavior | Use `diagnose`. |
| Architecture quality | Use `architecture-review`. |
| A bounded code or reference example answering one active question | Inspect it directly and return a semantics map to the current driver. |
| A substantive external source requiring keep/reject/defer adaptation | Use `distill-source`. |
| Implementation correctness | Use tests and `review-change`. |
| A code or system map | Use `explain` for a quick orientation. |
| The user's learning outcome is the task | Use `explain`. |

Use this skill when orientation serves to expose decision-changing gaps and select a next move. Use `explain` when the requested outcome is a map or an explanation.

## Phase Rules

- **Before work:** Find only the uncertainties likely to change scope, solution shape, evidence requirements, or user-visible behavior. Use cheap inspection or probes before expensive implementation.
- **During work:** When new evidence invalidates the plan, stop for user-owned, high-impact, or difficult-to-reverse changes. For contained reversible deviations, choose a defensible default, record the evidence and reason in the current workflow's notes or handoff, and continue.
- **After work:** Separate correctness gaps from comprehension gaps. Tests and review establish implementation evidence; explanation and transfer questions probe understanding. Neither substitutes for the other.

## Output Contracts

For an explicit discovery pass, return:

```markdown
## Problem orientation

Problem: <plain-language formulation>
Why it is difficult: <important mechanisms and tensions>
Minimum vocabulary: <only terms needed to reason about it>
What good could look like: <criteria, examples, and source of each>
Coverage: <what was and was not inspected>

## Current knowledge

Observed:
- <claim with evidence>

Decided:
- <explicit decision and owner>

Inferred or assumed:
- <claim, basis, and consequence if wrong>

## Consequential unknowns

| Unknown | Why it matters | Authority | Resolution or trigger |
|---|---|---|---|

Blind-spot hypotheses:
- <hypothesis and why it deserves attention>

Recommended next move: <one action>
```

Create a durable ledger only when the user requests it or the active project workflow already owns one.

## Guardrails

- Never claim exhaustive discovery of unknown unknowns. Report coverage and residual limits.
- Do not force every quadrant, technique, or phase onto every task.
- Do not turn ordinary reversible implementation discretion into a user approval gate.
- Do not close a material user-owned decision silently; do batch locally answered facts instead of making the user approve each one.
- Cite real evidence for territory claims and label invented examples or synthetic data.
- Do not use HTML, subagents, or persistent artifacts by default.
- Do not treat model self-report, confidence, a polished artifact, or a same-session quiz as correctness evidence.
