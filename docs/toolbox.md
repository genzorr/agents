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

To create or maintain project `AGENTS.md` and provider-specific context, use [Context File Authoring](context-file-authoring.md). It covers inspecting the real project, verified commands, current documentation versus historical records, and maintaining guidance when behavior changes. The separate `codex-project-init` skill is retired in favor of this standalone route. Existing installed copies are reconciled by the normal Codex installer `--prune` ownership checks; modified or foreign copies are preserved for operator review.

Provider global instructions route documentation setup to the project guide and instruction authoring to Context File Authoring. Ordinary code changes follow the project's own spec and command routes. Each provider installer delivers the guide and its conditional reference dependencies under that provider home's `docs/`; skill-relative copies keep their existing separate catalog ownership. The guide is read on demand, without an automatic startup import. The former `integrate-research` invocation is the completed-research route in Distill Source. If the relevant skill is unavailable, compare the answer with the original question and current evidence, separate proposals from decisions, and update only authorized owners.

Browse the [shared skills](../shared/skills/), [Codex skills](../codex/skills/), and [Claude skills](../claude/skills/). Same-name provider skills can intentionally differ. A catalog entry is shared only when its complete installed behavior is provider-neutral; tool names, frontmatter, permissions, invocation, model behavior, and runtime metadata are reasons to retain complete provider twins.

For unsettled development, optional [prepare-change](../codex/skills/prepare-change/SKILL.md) clarifies the need, necessary agreement and evidence before the next commitment. Reuse sufficient preparation and skip it for small settled changes. The [human usage guide](orchestration-prompts.md) shows direct use, preparation before/during a separate-owner assignment and a supervised `orchestrate-feature` request; these examples change no default owner/team settings.

The Devin installer copies a complete [Devin-specific global instruction layer](../devin/AGENTS.md) to `AGENTS.md` in the Devin home (by default `~/.config/devin/AGENTS.md`); it is a provider twin, not a symlink or forced copy of the Codex or Claude source. Project `AGENTS.md` files remain the repository-specific instruction surface. The installer also leaf-merges [safe defaults](../devin/config.json) into `config.json`: standard `AGENTS.md` project rules stay enabled, and foreign-tool imports are disabled to avoid duplicate rules, skills, hooks, and MCP configuration. Unrelated strict-JSON settings, including an operator-selected model or permission mode, are preserved. A differing unmanaged value, a modified managed value, invalid JSON, or JSON-with-comments is preserved as a conflict rather than reformatted or overwritten. Authentication and credentials are never managed. Model and permission selection belong to the invoking workflow rather than this global interoperability config.

Invoke [piecemeal-growth](../shared/skills/piecemeal-growth/SKILL.md) by name or explicitly request “piecemeal growth”, “piecemeal mode”, or “piecemeal mentality” as the approach to design, implementation, refactoring, or review. This task-scoped lens grounds complexity in present requirements and credible failures while preserving the full contract; the current workflow stays in charge. Concept discussion and ordinary coding requests do not activate it. It installs in the shared Agents home for Codex and Devin discovery and as a Claude copy.

Optional [Codex permission profiles](../scripts/install-codex-permissions.py) and [Claude auto-mode settings](claude-auto-mode.md) have separate setup paths and are not applied by the asset installer. The Codex installer validates its complete prospective config in an isolated temporary `CODEX_HOME` before writing, and `--dry-run` validates without creating a destination or backup.

[Pi setup](pi-setup.md) covers catalog assets, optional Linux permissions and native automatic updates. [catalog.json](../catalog.json) defines skill membership; skills own their prerequisites. Harness assets remain with their owning repository. The separate [pi-accounts package](https://github.com/genzorr/pi-accounts#readme) owns accounts and hourly maintenance. See the [permission contract](pi-permissions.md) before relying on enforcement and [legacy migration/recovery](pi-distribution.md) only for earlier layouts. Live changes require operator authorization.

```bash
CODEX_HOME="$HOME/.codex" python3 scripts/install-codex-permissions.py
CODEX_HOME="$HOME/.codex" python3 scripts/install-codex-permissions.py --configure-thread-bridge
CODEX_HOME="$HOME/.codex" python3 scripts/install-codex-permissions.py --configure-app-defaults
CODEX_HOME="$HOME/.codex" python3 scripts/install-codex-permissions.py --approve-codex-app-tools
```

`--configure-thread-bridge` patches the existing bridge server's created-task defaults and approval mode. `--configure-app-defaults` patches only `apps._default`. `--approve-codex-app-tools` approves the bundled Codex App MCP tools that otherwise prompt. Each option preserves unrelated app, tool, and MCP settings. See the [bridge and permission configuration contract](codex-thread-bridge.md).

The former `docker-optimize` and `logging-optimize` invocations now have on-demand pages in the table above. Existing owned copies are retired through an explicit prune of the shared Agents home and the Claude home. Codex, Devin and Pi discover the shared copy and their provider installers leave it to the shared installer. If you still use a customized logging invocation, preserve its complete bundle before pruning. [Keep a customized retired skill](installation.md#keep-a-customized-retired-skill) · [Update and prune](installation.md#update-prune-or-remove)
