# Find support for the task

Start with the [project guide](project-foundations.md) or go straight to the work. The [catalog](../catalog.json) lists optional methods by provider. Discovery, tools and permissions can differ.

## Understand and frame

[Explain](../shared/skills/explain/SKILL.md) traces a decision. [Surface Unknowns](../shared/skills/surface-unknowns/SKILL.md) identifies important open questions. [Archify](../codex/skills/archify/SKILL.md) produces editable diagrams.

## Define work and approach

- For unsettled work identify an outcome, likely failure and deciding check. Keep probes isolated. [Prepare Change](../codex/skills/prepare-change/SKILL.md) goes deeper. Request [Architecture Review](../codex/skills/architecture-review/SKILL.md) explicitly in Codex.
- Before a decisive experiment freeze the question, baseline and gates with the [portable protocol](experiment-protocol-readout-contract.md#compute-the-protocol-digest) or [Design Experiment](../shared/skills/design-experiment/SKILL.md).

## Execute and investigate

- Reproduce the [failing command](project-work.md#diagnose-rather-than-repeat-blindly). For recurrence or interacting failures request the systemic lens in Diagnose for [Codex](../codex/skills/diagnose/SKILL.md) or [Claude](../claude/skills/diagnose/SKILL.md).
- [Piecemeal growth](../shared/skills/piecemeal-growth/SKILL.md) keeps complexity tied to current requirements and credible failures. Activate it by name or by explicitly requesting “piecemeal growth”, “piecemeal mode” or “piecemeal mentality”. Discussion alone leaves it inactive. The existing workflow and full contract still apply.

## Assess the result

- [Review](project-work.md#review-and-finish) the requested scope through callers and tests. Review Change offers additional modes for [Codex](../codex/skills/review-change/SKILL.md) and [Claude](../claude/skills/review-change/SKILL.md).
- Compare execution with the frozen plan. Record evidence, limits and adoption separately at the [scientific owner](experiment-protocol-readout-contract.md#1-choose-the-scientific-record-owner). [Review Experiment](../shared/skills/review-experiment/SKILL.md) is optional.

## Coordinate sustained work

Delegation requires user authorization. Keep the assigned route. For missing tools check the catalog, installed bundle and invocation controls before reporting a gap.

| Need | Route |
| --- | --- |
| BB delegation | BB's own `bb-orchestrate` |
| Separate owner | [Codex Feature](../codex/skills/orchestrate-feature/SKILL.md) · [Pi Feature](../pi/skills/orchestrate-feature/SKILL.md) · [Sample requests](orchestration-prompts.md#start-a-bounded-codex-feature) |
| Bounded help | [Codex Workers](../codex/skills/orchestrate-workers/SKILL.md) · [Pi Workers](../pi/skills/orchestrate-workers/SKILL.md) |
| Claude Code session | [Workflow handoff](claude-workflow-handoff.md) |

## Assess sources and improve guidance

[Ask Pro](../shared/skills/ask-pro/SKILL.md) handles requests and replies. [Answer Pro](../shared/skills/answer-pro/SKILL.md) assesses a reply separately. For any report compare claims with the original question and current evidence. Separate advice from decisions and update only authorized owners. [Distill Source](../codex/skills/distill-source/SKILL.md#choose-the-intake) offers a longer method.

[Repair a missed instruction](project-maintenance.md#improve-a-specific-instruction) or request a [skill inventory or retirement assessment](../shared/skills/skill-lifecycle/SKILL.md).

## Deliver, continue and retain

- [Babysit PR](../shared/skills/babysit-pr/SKILL.md) distinguishes monitoring from authorized repair. Use [handoff notes](project-work.md#leave-a-descriptive-handoff) for an open decision, [Goal Prompt](../codex/skills/goal-prompt/SKILL.md) for resumable execution and [Replace Orchestrator](../codex/skills/replace-orchestrator/SKILL.md) for an explicitly authorized role transfer.
- Check [storage and retention](project-documents.md#settle-storage-and-cleanup-at-setup) before removal. Confirm authority, dependencies and active users. Optional cleanup procedures cover [Codex](../codex/skills/storage-cleanup/SKILL.md) and [Claude](../claude/skills/storage-cleanup/SKILL.md).

## Provider setup and migration

[Preview each home](installation.md#preview-the-selected-provider). Provider guides live under `docs/`. Copies inside skills have separate owners. Review [Codex permissions](codex-thread-bridge.md), [Claude auto-mode](claude-auto-mode.md), [Pi setup](pi-setup.md), [permissions](pi-permissions.md) and [migration](pi-distribution.md) separately. [Pi accounts](https://github.com/genzorr/pi-accounts#readme) owns accounts and hourly maintenance.

| Older name | Current route |
| --- | --- |
| Fix Build, Zoom Out, Grill With Docs | Ordinary repair or Diagnose, Explain, Prepare Change (Claude `/prepare-change`) respectively |
| `tdd`, `test-audit` | [Testing guide](test-suite/README.md). Old `test-audit` copies belonged to Codex and Claude. |
| `docker-optimize`, `logging-optimize` | [Docker](docker-rebuilds.md), [logging](logging-diagnostics/README.md). Check shared and Claude homes for old logging copies. |
| `systemic-diagnosis`, `thermo-nuclear-code-quality-review` | Systemic lens in Diagnose, structural lens in Review Change |
| `session-handoff`, `codex-project-init`, `integrate-research` | Handoff notes, [Context File Authoring](context-file-authoring.md), source assessment above |
| `babysit-pr` | Restore and verify Codex's copy before pruning the old shared copy. |
| `gtsam-doc` | [Check the version](project-documents.md#leave-versioned-dependency-pointers). Preserve useful notes and provenance in `skills/gtsam-doc/cache/`. The catalog never owned them. |

[Preserve customized bundles](installation.md#keep-a-customized-retired-skill) before pruning each home.
