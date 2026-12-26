# Context File Authoring

## Create Or Update Project Instructions

Follow one useful change from a clean checkout through verification and recovery. Where could a contributor make the wrong decision without your personal setup? Put the rule or link at that point. See [project documents](project-documents.md) for writing the destination pages.

## Core Test

Ask what the reader will do differently. For a batch importer, “Use an isolated store for demonstrations” belongs before the command. A link to recovery procedures can wait until the reader needs to recover data.

## Layers

| Location | Use it for |
| --- | --- |
| Provider global | Cross-project decisions, permission boundaries and provider controls |
| Project entry | Shared constraints, selected checkout, record owner and directions to commands |
| Nested entry | A local difference, such as a hardware reservation required before testing |
| Conditional document | A procedure needed for a specific change or failure |
| Local binding | Private machine paths and access routes |
| [Skill](skill-authoring-principles.md) | An optional reusable workflow with a clear trigger and result |

Keep a shared safety rule at project entry even when one contributor has it globally. Change installed assets at their source and reconcile through the installer. Keep shared skills complete and provider variants separate where tools, permissions or support files differ.

## What Belongs In Root Project Instructions

State what the project owns and what a contributor must know before acting. For example, link the batch spec for import changes and the development page for focused checks. Include a short command directly when mistakes would be costly.

## Current Guidance And Historical Records

Keep current requirements, design and commands with their owners. Use the existing work system for progress and evidence. Preserve original reports and link later corrections. Update a rule when its underlying behavior changes.

## Judgement Over Rules

State the condition and consequence. “Get the bench reservation and operator release before a hardware test” still lets contributors run offline checks.

## Patterns To Reconsider

A recurring mistake may call for a better default, command or test. Retire a workaround when its cause disappears.

## Project Artifact Conventions

Before consequential execution or cleanup, route readers to [storage and retention](project-documents.md#settle-storage-and-cleanup-at-setup). Record actual hosts, outputs and retention exceptions with the task.

## Local Bindings

Use an ignored `AGENTS.local.md` only for machine facts. Exclude secrets, policy and permission grants. Explicitly route readers there before consequential work. If a destination is unknown, defer the dependent write while ordinary reading and small edits continue.

Make a shared binding reachable from each worktree. Verify how the provider loads it. An override file can replace the baseline.

## Dual Surface: CLAUDE.md And AGENTS.md

Keep one shared project baseline. A regular `CLAUDE.md` can import it with `@AGENTS.md` followed by Claude-only additions. This works without Git symlinks on Windows. Keep provider global files separate.

## Progressive Disclosure

A [task-directed link](project-documents.md#find-the-document-before-reading-it) defers reading. A runtime import loads with its parent. Nested instructions depend on discovery rules and the tool used. Keep essential boundaries visible before the first affected action.

## Loading Notes

Codex and Claude mechanics below reflect documentation checked on 2026-10-07. Verify the selected runtime separately.

- [Codex startup](https://learn.chatgpt.com/docs/agent-configuration/agents-md) picks the first nonempty global `AGENTS.override.md` or `AGENTS.md`, then one file at most per directory from project root to starting directory, respecting overrides and configured fallbacks. Inspect narrower instructions before editing. Do not rely on Claude imports.
- [Claude Code](https://code.claude.com/docs/en/memory#agentsmd) can read `AGENTS.md` natively from v2.1.277 subject to session support and settings. By default an ancestor or current `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` selects Claude files instead. Ancestor instructions load at launch, nested files on demand. [Path rules](https://code.claude.com/docs/en/memory#path-specific-rules) depend on matching Read, Write or Edit access. Check subagent loading separately.
- Pi 1.3.0 source and loader checks on 2026-10-17 found global context under `PI_CODING_AGENT_DIR` (default `~/.pi/agent` (runtime-home)) and one context file per ancestor directory, selected from `AGENTS.override.md`, `AGENTS.md`, `AGENTS.MD`, `CLAUDE.md` or `CLAUDE.MD`. Check descendant instructions manually. Preserve `SYSTEM.md`. Verify imports, child inheritance and resource trust separately.
- Check other providers individually, including Devin.

## Claim breadth

The broader the loading surface, the more evidence is required. Use [Claim Discipline](claim-discipline.md) before generalizing a local observation. Preserve privacy, authority and scientific commitments regardless of effectiveness claims.

## Environment Activation

Prefer fixing the existing launcher, `uv run` or interpreter selection to adding reminders. Before proposing a hook, check the provider interface and selected environment.

## References

Use specs for intended behavior, source and configuration for implementation, checks for exercised paths and records for provenance. Resolve disagreements at the owner.

## Pruning

Remove duplication and obsolete workarounds. Check links, wrappers and distributed dependencies. Rehearse the reader’s task again. A loader change needs verification in a fresh authorized session. Report untested paths.

## Attribution

The editing questions draw on Thariq Shihipar’s [“The new rules of context engineering for Claude 5 generation models”](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/), published 2026-07-24. Those results concern particular Claude models and evaluations. Shorter files alone establish no performance improvement here.
