# Find support for the task

The [project guide](project-foundations.md) works without installed skills. Use an available skill where its method changes the work; ordinary implementation needs no skill for every phase. The catalog owns actual provider membership.

## Understand and frame

- Trace one path through an unfamiliar system or explain a decision with [Explain](../shared/skills/explain/SKILL.md). Use [Surface Unknowns](../shared/skills/surface-unknowns/SKILL.md) when important questions are still unclear. For an editable or exportable diagram, use [Archify](../codex/skills/archify/SKILL.md) where installed.

## Define work and approach

- For unsettled work, identify the intended outcome, likely failure and deciding evidence. Use [Prepare Change](../codex/skills/prepare-change/SKILL.md) for a deeper assessment where available. Keep disposable probes isolated and within scope.
- Request [Architecture Review](../codex/skills/architecture-review/SKILL.md) explicitly in Codex for a critique of boundaries or competing designs.
- Freeze the project’s question, baseline and gates before a decision-bearing experiment. See the [portable protocol](experiment-protocol-readout-contract.md#compute-the-protocol-digest) or use [Design Experiment](../shared/skills/design-experiment/SKILL.md) if selected.

## Execute and investigate

- Start with [the failing command and a deciding check](project-work.md#diagnose-rather-than-repeat-blindly). Optional methods include [Diagnose](../codex/skills/diagnose/SKILL.md) or its [Claude counterpart](../claude/skills/diagnose/SKILL.md) when a failure needs investigation. Ask for the systemic lens when recurrence, feedback or interacting components are the question.
- Use [Check a Docker image rebuild](docker-rebuilds.md) or [Improve diagnostic logging](logging-diagnostics/README.md) for work on those mechanisms. Use [versioned dependency pointers](project-documents.md#leave-versioned-dependency-pointers) for APIs such as GTSAM.
- Invoke [piecemeal-growth](../shared/skills/piecemeal-growth/SKILL.md) by name or explicitly request “piecemeal growth”, “piecemeal mode”, or “piecemeal mentality” as the approach to design, implementation, refactoring, or review. This task-scoped lens grounds complexity in present requirements and credible failures while preserving the full contract; the current workflow stays in charge. Concept discussion and ordinary coding requests do not activate it. It installs in the shared Agents home for Codex and Devin discovery and as a Claude copy.

## Assess the result

- [Review](project-work.md#review-and-finish) the requested scope through affected callers and tests. [Review Change](../codex/skills/review-change/SKILL.md) and its [Claude counterpart](../claude/skills/review-change/SKILL.md) offer additional review modes. For a suite audit see [Change tests without losing detection](test-suite/README.md).
- Compare what actually ran with the frozen plan and baseline. Record the evidence, limits and result separately from adoption at the [scientific owner](experiment-protocol-readout-contract.md#1-choose-the-scientific-record-owner). [Review Experiment](../shared/skills/review-experiment/SKILL.md) can guide this review.

## Coordinate sustained work

In BB use its own `bb-orchestrate` for authorized assignments. The Codex skills below cover separate native routes. For an explicit-only skill missing from discovery, check the selected provider catalog, installed bundle and invocation controls before assuming retirement. Keep the assigned route or report the gap. A skill name, UI suggestion or installation grants no delegation authority.

- For an authorized separate owner, use [Codex Orchestrate Feature](../codex/skills/orchestrate-feature/SKILL.md) or the [Pi counterpart](../pi/skills/orchestrate-feature/SKILL.md). For settled work, copy the [short Codex request](orchestration-prompts.md#start-a-bounded-codex-feature). For bounded assistance under the current assignment use [Codex Orchestrate Workers](../codex/skills/orchestrate-workers/SKILL.md) or the [Pi counterpart](../pi/skills/orchestrate-workers/SKILL.md). To hand off work to an authorized Claude Code session, see [the workflow handoff](claude-workflow-handoff.md).

## Assess sources and improve guidance

- [Ask Pro](../shared/skills/ask-pro/SKILL.md) handles consultation requests and replies. [Answer Pro](../shared/skills/answer-pro/SKILL.md) remains available for a standalone assessment. For other reports compare the claims with the original question, current evidence and agreed scope. [Distill Source](../codex/skills/distill-source/SKILL.md#choose-the-intake) offers a longer method.
- [Improve a specific instruction](project-maintenance.md#improve-a-specific-instruction) when a reader missed an action or decision. Use [Skill Lifecycle](../shared/skills/skill-lifecycle/SKILL.md) where installed for a requested overlap, retirement or inventory assessment.

## Deliver, continue and retain

- [Babysit PR](../shared/skills/babysit-pr/SKILL.md) separates watching CI from authorized repair. [Goal Prompt](../codex/skills/goal-prompt/SKILL.md) prepares a resumable execution assignment. Leave [descriptive pickup notes](project-work.md#leave-a-descriptive-handoff) when the next actor still needs to choose what to do. [Replace Orchestrator](../codex/skills/replace-orchestrator/SKILL.md) transfers an active Codex role when explicitly authorized.
- Start storage work with the [project's storage and cleanup guidance](project-documents.md#settle-storage-and-cleanup-at-setup). For bounded inventory, retention and cleanup, use Storage Cleanup in [Codex](../codex/skills/storage-cleanup/SKILL.md) or [Claude](../claude/skills/storage-cleanup/SKILL.md). Actual removal depends on authority, active readers and writers, and what the project must retain.

The [request examples](orchestration-prompts.md) distinguish direct work, preparation-only work and a supervised owner. BB's runtime-specific skill stays at BB's maintained source; provider counterparts are complete procedures with real differences, not overlays. A task list neither activates absent tools nor authorizes agent creation.

For older prompts, route Fix Build to Diagnose or ordinary repair, Zoom Out to Explain, and a design challenge from Grill With Docs to Prepare Change. Start preparation in Claude with `/prepare-change`. A settled repair can proceed directly under its existing mandate.

The former `tdd` and `test-audit` entries use the testing guide above. For `session-handoff`, use the descriptive handoff route. For `gtsam-doc`, start from the selected project's versioned dependency pointers. [Update and prune](installation.md#update-prune-or-remove)

For the former `systemic-diagnosis` entry, request the systemic lens in Diagnose. For the former `thermo-nuclear-code-quality-review` entry, request the named structural lens in Review Change. Both apply only to the corresponding task.

## Provider setup and migration

[Select a home and preview changes](installation.md#preview-the-selected-provider). Each provider receives the project guide under `docs/` for reading on demand. Skill-relative copies have separate catalog ownership. Compare [shared](../shared/skills/), [Codex](../codex/skills/) and [Claude](../claude/skills/) procedures before assuming equivalent invocation, tools or permissions.

- [Codex permissions and thread bridge](codex-thread-bridge.md) and [Claude auto-mode](claude-auto-mode.md) require separate setup. Review the individual permissions before enabling any option.
- [Pi setup](pi-setup.md) covers assets, automatic updates and [permissions](pi-permissions.md). See [migration and recovery](pi-distribution.md) for earlier layouts. [Pi accounts](https://github.com/genzorr/pi-accounts#readme) owns accounts and hourly maintenance.
- For `codex-project-init`, use [Context File Authoring](context-file-authoring.md). For `integrate-research`, use Distill Source if available. Otherwise check the original question against current evidence, distinguish proposals from decisions and update only authorized owners.
- The [Docker](docker-rebuilds.md) and [logging](logging-diagnostics/README.md) pages replace `docker-optimize` and `logging-optimize`. Preview [pruning](installation.md#update-prune-or-remove) separately for shared and Claude homes. [Preserve customized bundles](installation.md#keep-a-customized-retired-skill) first.
