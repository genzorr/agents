---
name: prepare-change
description: Prepare a development change when intended behavior, success evidence or approach is unsettled, or consequential work needs reviewed preparation. Also use for a disposable feasibility probe or prototype when requested. Reuse sufficient preparation and skip this method for small settled changes; usable directly or within an existing owner assignment.
---


# Prepare Change

**Composition role: helper.** Use this method when a change needs clearer requirements, examples or a plan. Reuse preparation that already answers those questions. A small settled fix can proceed directly. This method does not authorize implementation, delegation or a new approval stage.

<a id="establish-the-need-and-contract"></a>

## Read what the change needs to do

Read how the result will be used, the affected current spec, relevant source and prior decisions. Resolve repository facts and ordinary reversible technical choices yourself. Separate existing promises, proposed behavior and implementation suggestions. Test a disputed design with an ordinary example and the smallest failure case that could change the decision. When evidence is missing, name what would distinguish the options and use the cheapest appropriate check, prototype or consultation. Retain an unresolved choice with its owner and evidence needed if it cannot be resolved yet.

Ask the person responsible when a choice would change the intended result or require permission you do not have. Explain the known facts, your recommendation and its consequences. Continue work that does not depend on the answer. For example, adding a filter must preserve an existing promise to validate the whole input; filtering alone is no reason to reopen that promise.

Use the existing spec/task and concrete ordinary, boundary and failure examples to decide how to check the result. Add a capability spec only when the behavior needs a shared written agreement. When a spec needs writing, open `docs/project-documents.md` from the installed skill's directory, or repository-root `docs/` in the source checkout. Its complete example separates requirements from design. Do not resolve supporting docs from the consumer project's cwd.

For a substantial replacement, follow “Replace an existing workflow” in `docs/project-work.md` under the installed skill directory or the Agents repository root in a source checkout. Settle intended ownership and review retained, revised and retired requirements before dependent implementation. Reconcile displaced tasks and duties, then review the plan with shared criteria, applicable revisions and independently testable outcomes. Name each caller, what survives, what disappears and how to expose the old path. Plan separate fresh integrated review for a multi-task replacement. Keep decisions and execution authority distinct.

## Run a disposable feasibility probe when useful

State one question that the prototype must answer. When authorized to build it, use the smallest runnable scratch script, isolated UI or workflow step that lets the operator observe the uncertain behavior. For a state question, print the state after representative actions. For a UI or workflow question, expose only the alternatives or uncertain step. Follow the project's scratch convention and keep dependencies and persistence out of production unless the question requires them.

Leave one command or URL to exercise it, the actual observation, the decision it informs and the limit of that observation. Retain the evidence with the existing task or decision owner. Treat the prototype as disposable and follow the project's custody and cleanup guidance. Route evidence of a durable architecture issue to architecture review when useful. If the result warrants a decision-bearing experiment, use `design-experiment` to freeze its Protocol before that execution. The probe produces no confirmatory or regression claim, Protocol, Readout or adoption decision.

<a id="plan-and-challenge-proportionately"></a>

## Plan the work and check the risks

Before splitting substantial work, start from the complete outcome the user authorized. Which steps truly depend on earlier results? Which follow habit? Where would a missing check make failure hard to detect? Prefer the largest coherent change you can independently verify. Reuse existing checks or add a focused one when it removes a bottleneck.

For example, a migration can compare every source ID, state and relationship against the destination in one pass. If two records have conflicting owners, isolate those records and any dependent work. Proceed with the rest when it can be verified and recovered independently.

Plan the results, dependencies and checks. Separate prerequisites for safe integration from closure and release criteria. For temporary breakage or repeated failures use “Stay aligned with the intended result” in `docs/project-work.md` under the installed skill directory or Agents root. Include resources, environment, recovery and stop limits where they affect the work. Preserve scientific freezes, privacy, permission for external/destructive actions and the project's review requirements. Use the project's active record writer. Follow the workspace's current entry when task history is separate from source. Leave continuing behavior in the source owner's spec and record an agreed decision or next action in the existing task. This method requires no universal form or new task tree.

Creating an independent reviewer requires explicit permission to delegate that review and supported tools. Check relevant failure and recovery paths first or name gaps. Seek review for a required checkpoint, explicit request or consequential uncertainty. When authorized, use a fresh independent context for each substantive request, including correction review; clarification can retain its issued report's context. An advisor who shaped the result cannot certify it. If required review is unavailable, report what is missing. Do not claim that review is complete or take a step that requires it; continue other authorized work. Self-review is not independent review, and optional advice creates no extra approval gate.

## Reassess the approach

When progress reveals a consequential problem or an existing checkpoint calls for it, read [focused approach review](references/approach-review.md). Diagnose an ordinary bug/environment failure before deciding that the architecture or intended outcome is wrong. Continue implementation, repair, retesting and affected-doc maintenance within scope. Ask the person responsible before changing an agreed promise unless the assignment already authorizes that change.

<a id="return-or-continue-under-the-mandate"></a>

## Finish preparation or continue implementation

If asked only to prepare the change, return the proposed change, examples and checks, initial plan, review results or missing coverage, important assumptions/limits and remaining decisions. Say what is proposed versus agreed and who needs to decide what. Keep supporting evidence in the project's existing records, and stop before implementation.

If implementation is already requested and preparation is sufficient, continue implementing, diagnosing failures, fixing them and running relevant checks without asking again for the same work. Revisit the affected plan when assumptions, scope, dependencies or limits change; continue work that does not depend on the unresolved question. The requesting orchestrator/user still decides whether to accept the feature and close its task; the feature owner cannot create nested ordinary owners.
