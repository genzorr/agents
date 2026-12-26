# Carry useful work through

Use this page when establishing or revising how a project's instructions and documents support implementation, correction and investigation. It explains the working behavior those materials should preserve, with examples of changed intent and evidence. Keep essential instructions at the appropriate global or project entry and use skills for a selected reusable procedure; detailed rules need not be copied into every surface.

Ordinary development starts from the project's existing instructions, affected specs and commands. Open this page when its explanation helps resolve a question; the whole authoring guide is not a prerequisite for every change. The project's actual requirements and permission boundaries still apply, and no particular skill or task system is required.

## Make a behavior change

Start from the result the person needs. Read the affected current behavior and enough implementation to know what changes. Reuse a sufficient spec or plan. Resolve ordinary technical choices from the project; ask only about a choice that changes the intended result or exceeds the work you may do.

For example, adding a low-stock report to [Shelf Report](examples/shelf-report/docs/export-stock-report.md) preserves EXP-2: validate every input row before filtering. A filter cannot hide an invalid row. This is an existing promise to trace through the change; allowing partial acceptance would be a separate explicit behavior amendment. The architecture explains the ordering, and the [change record](examples/shelf-report/history/change-12-low-stock.md) shows the related doc and check updates.

Choose relevant evidence before implementing. Exercise the supported interface with an ordinary case and a failure that could otherwise pass unnoticed. Expected values should come from the requirement, an independent fixture or a justified reference. Preserve exact assertions when exact text, shape or values are themselves a public protocol, safety boundary or compatibility promise.

A small transformation can use a focused check. Shared state, queues, retries, permissions and recovery need a view of the whole affected path, including failure between components. A component passing alone may miss an unsafe retry. Existing adequate checks can be reused; add or broaden them for a changed consequence, conflicting evidence, a remaining risk or a required project gate.

When removing a check, explain what defect it used to detect and what still protects that behavior. A check for a private temporary filename can change with the design; a check that invalid input preserves the last good report still matters. If coverage is uncertain, try a plausible defect or a legitimate implementation variation to see whether the scenario distinguishes them. That is a useful investigation, not a compulsory exercise for every edit.

If the user requests test-first work or a suite audit, follow [Change tests without losing detection](test-suite/README.md). Choose the production consequence before choosing the test's shape.

## Keep going within the request

When asked to build or fix something, carry it through implementation, relevant execution, diagnosis and necessary retesting within the agreed limits. A failed check or progress update does not mean the person must authorize the same work again. Repair the problem, rerun the affected case and continue toward the requested result.

A request for preparation or review ends with that deliverable unless it also authorizes changes. Permission to edit source does not by itself authorize publication, installation, spending money, deleting data, operating hardware or changing a scientific protocol. Reuse authority already given for the exact action and scope. Hold the dependent action when that authority is missing, and continue independent work where useful.

Use progress messages for findings, consequential changes and real blockers. Return a decision with the known facts, your recommended choice and its effect. Do not ask the person to choose routine variable names, approve every page or release each ordinary test run.

## Working through a manager

Agree which outcome needs the lead next, how it will arrive and who can write the record. Give the manager the whole authorized stretch between decisions. A question worth sending identifies the decision it changes. A milestone that only confirms the plan needs no exchange unless reporting is required.

The manager runs the work and watches it. Combine related inspections and return a bounded summary from the job when it completes. Keep timely checks for safety, cancellation, failure, resource limits and recovery. If delivery is unreliable, agree a bounded check or other return route before relying on silence.

The lead can do distinct work in parallel. With a reliable return, leave the manager’s investigation alone until a decision, material risk, requested update or handoff. Verify decisive evidence through the intended caller. Dig further if evidence conflicts or coverage is missing.

Give the next reader the current position. Change progress when a handoff would change. Record a conclusion once with the relevant evidence and limits. Keep measurements and logs together at their owner. Preserve unique failures, required custody records and recovery information as they arise, even when the outcome is unresolved.

## Diagnose rather than repeat blindly

Reproduce the problem through the supported command or a narrower check that preserves the relevant failure. Retain the symptom, source/configuration and useful failed output. Name the plausible causes, then choose the cheapest observation that separates them.

If an export fails, distinguish invalid input, rendering failure and publication failure before changing retry behavior. If a write may already have committed, inspect the actual state or the operation's receipt before retrying. Keep the original request identity where the project requires exact retry.

After fixing the cause, rerun the failed case and affected regressions. If the cause remains unknown, retain the live explanations and the next observation needed. A negative or unresolved investigation can be complete when it answers the assigned question honestly.

## Stay aligned with the intended result

At a useful checkpoint or repeated consequential failure, ask whether the approach still serves the goal. A passing helper test, a tidy repository or a polished report can leave the real user path broken. Inspect that path before adding another mechanism or review round.

Prefer existing project commands, libraries, platform capabilities and supported configuration where they meet the need. Simplify repeated knowledge or unnecessary layers within the requested change. Moving hidden setup into every caller does not simplify the system. A sound no-change decision is useful; there is no reduction quota.

Keep unrelated improvements as proposals at the existing record owner. Do not add a new requirement merely because it would make the implementation easier to assess. When a different approach materially changes the outcome or commitments, follow the decision boundary below.

Work toward the earliest safe integration test. Distinguish prerequisites for the next action from conditions for task closure, integrated acceptance and release. In an authorized isolated rewrite, name any temporarily broken caller, its owner and the integration check where it must work again. Keep that task open. Preserve explicit ordering, live and shared use, safety, data and recovery throughout.

After two consecutive failed repair and verification cycles on the same underlying problem, reassess before another attempt. Act sooner on drift, threatened limits or rotating findings without progress. Tell the lead which assumption failed, what to change and which check could distinguish the explanations. Change course within authority. The lead resolves conflicts and decisions outside the assignment before dependent work resumes. Continue independent work. Record the decision and why the next check matters with the existing evidence. No automatic waiver, review cap or approval step follows.

## Replace an existing workflow

For a substantial replacement, agree the intended behavior and who owns it before selecting a design. Separate proposals from decisions. Reuse an adequate spec. Mark affected promises retained, revised or retired, resolve conflicts and review the revised set before dependent changes. Agreement on direction grants no additional execution authority. A settled small repair can use its existing checks directly.

Reconcile the plan. Close finished work and mark displaced work superseded with a successor or reason for none. Route open findings, dependencies and recovery duties explicitly and keep negative evidence. Trace the last caller before removal. For temporary dependencies name the consumer, responsible owner and exit condition.

Keep shared criteria and spec revisions together on the slice or in the existing plan. Give each independently verifiable outcome its own task with affected clauses, callers, preservation and removal criteria, scoped exceptions and tests that expose the old behavior. Review the plan before execution.

When authorized, delegate outcomes with decision bounds and required evidence. Follow [Working through a manager](#working-through-a-manager) for ownership and returns. The manager tests, removes old paths, arranges authorized independent reviews, repairs and rechecks. At material checkpoints compare evidence to the agreement and name the next uncertainty. Escalate drift, conflicting ownership, threatened limits and reserved choices to the lead. Routine iterations need no further approval. Pause only dependent work if a promise changes.

For example, when Save becomes opt-in, test omission, explicit Save and refusal from CLI, API and Console. A Console default can still enable writes after CLI and API pass. Remove the obsolete default even if disabled, but keep the writer that reconstruction uses. Check failure, recovery and reconstruction on the same installed build. Explain material complexity or cost increases.

An independent reviewer can group tasks. Before closing each replacement task require its explicit pass and lead verification of preservation and removal against the same candidate and current requirements. Keep earlier reports as history and renew affected review and verification when either changes. For a substantial multi-task replacement obtain a separate fresh independent review of the final combined candidate against the original baseline. Supply requirements and original evidence without prior verdicts or producer interpretations. Include unchanged helpers, installed callers, obsolete configuration, fallbacks, tools, tests, guidance and recovery. Missing evidence, unmet promises or surviving displaced paths keep the slice open. Repair, recheck affected tasks and reassess the combined result. Record the lead’s decision separately with the candidate, review, evidence, rationale and limits. Use existing records and review routes without requiring new infrastructure.

## When the intended result changes

Distinguish a repair from a new promise. Fixing invalid-input data loss restores Shelf Report's existing behavior. Allowing partial acceptance of invalid batches would change it: downstream readers and retry behavior may depend on all-or-nothing output.

Record the old promise, proposed replacement, reason and deciding person. If the current assignment already authorizes that amendment, proceed within it; otherwise return the consequential choice before dependent implementation. Update the affected spec, design, commands, checks and consumers once the change is agreed.

Keep old results against their original requirements and source basis. Add a later qualification when their use changes. Do not rewrite an old failed attempt or acceptance report to make it appear that it covered the new behavior.

## Research and experiments

A research task starts with a question that the evidence can answer. Use the project's existing protocol and record format. Name the baseline/candidate, data, metric or correctness reference, conditions, resource budget and stopping rule when they affect interpretation. Preserve any frozen dataset, evaluator, analysis plan or scientific commitment. If the project needs a portable format, the [Protocol and Readout contract](experiment-protocol-readout-contract.md) covers the freeze before work, evidence review afterward and the optional Harness path.

For example, when Workbench tracks an experiment, use the task to find the frozen Protocol before execution and the retained Readout afterward. Follow those links to compare the declared executions with what ran. If the scientific owner issues a correction, find it through a later task result or the owner's existing index. See [who owns the records](experiment-protocol-readout-contract.md#1-choose-the-scientific-record-owner).

Suppose an experiment asks whether an incremental index reduces search latency without changing results. A tested candidate can match the correctness oracle and still miss the latency target. Check that the measurement is valid, retain the adverse result and conclude only about that candidate and those conditions. A failed run caused by broken measurement is invalid evidence of method quality. One failed implementation does not reject a whole family of methods.

Separate the observation, its interpretation and a decision to adopt or try something else. Use [Claim Discipline](claim-discipline.md) when a result is becoming a broader claim or reusable rule. Existing scientific review and independent validation requirements remain in force; a concise guide does not waive them.

Before substantial execution, resolve the actual host, input/output destinations, resource ownership and retention responsibilities through project configuration and any explicitly routed local bindings. A missing mount must not silently redirect a large run elsewhere. Preserve useful partial results and original failed attempts. Task completion or an ignored directory grants no cleanup permission.

## Leave a descriptive handoff

When asked for pickup notes or a brief for a fresh session, describe what the user wanted, what changed the understanding of the task, and where the work paused. Include the selected checkout, revision and pending paths where relevant, plus the results, actual checks, gaps, useful evidence and its location. Include a meaningful dead end if a new reader might repeat it. Link the existing issue or work record and use its own command if the user also asks to persist state.

Distinguish the user's agreed decisions and still-current authorization from your candidate next steps and choices awaiting the user. For example, if one retry passed and cross-tab behavior remains undecided, say which retry passed, what it exercised and who still needs to decide about cross-tab behavior. A descriptive brief carries context and does not grant execution authority. For a requested autonomous handoff, write a bounded execution brief with the goal, inputs, checks and authority. Goal Prompt can help where installed. Transfer an active orchestrator role only with explicit authority and through a runtime that supports the transfer. Use Replace Orchestrator where installed for that purpose.

For a prompt the user will paste into another session, return the brief in a copyable block. If the user asks for saved notes, use the project's selected output or a unique scratch file and give its path. For a compaction prompt with a saved copy, include the path inside the prompt so the next session can reread it. Rehearse the handoff as if the earlier conversation were unavailable. A fresh reader should be able to find the actual work state, tell what remains undecided and recover the relevant evidence.

## Review and finish

Use required independent review at the boundary selected by the project or assignment. Keep ordinary implementation feedback inside the development loop. Check failure and recovery first or state the gap. Request review at a required coherent checkpoint or for a named consequential uncertainty. A phase change or routine edit creates no review duty. If independent review is required but unavailable, report that gap and hold the dependent readiness claim, while continuing unaffected work. Self-review is not independent review.

For each finding identify the supported conditions, promise or credible hazard, caller consequence and decision blocked. Reproduction alone cannot expand scope. Keep written promises, credible risks and missing proof visible even without a reproduction. Weigh likelihood and cost for optional improvements. For disputes compare the requirement with the actual caller consequence and contrary evidence. The decision owner records the reason for fixing, dismissing or explicitly deferring the finding. Leave unsettled findings open. Verify fixes and retain required independent confirmation.

Use fresh independent review initially, for explicit full repeat or blind reviews, after material scope or architecture changes, for stalled repairs, and at a required final integrated review. After two failed repair and verification cycles on the same problem or earlier drift, reassess before retrying. For focused verification of related fixes on unchanged scope prefer the original reviewer when available, still independent of solution design, authorized and reachable through a verified current route. Otherwise use authorized fresh independent coverage or leave verification pending.

Group repairs. Supply the original failures, exact reviewed basis, current requirements, complete intervening change and affected callers. Link maintained regression cases and contrary evidence. Explain why retained coverage still applies and renew affected verdicts. Repeat the full review when requested, required or needed to restore reliable coverage. Keep prior conclusions and producer interpretations out of blind inputs.

The lead checks scope, authority, delivered files, decisive evidence and intended use. Investigate gaps, conflicts and consequential unreviewed claims without routinely repeating the technical audit. A worker's summary or a review verdict is evidence for that assessment, not a substitute for it. Review, acceptance, merge and operational adoption remain separate where the project distinguishes them. Delegation itself needs the authority and runtime support selected for the task.

Finish at the existing issue, task or report. State what changed, the actual source/working-file basis, checks and limits, where useful evidence and outputs remain, and the next owner/action for unresolved work. Update current documentation with the change using [maintenance guidance](project-maintenance.md). Do not create a second history store or a standing instruction for every completed task.
