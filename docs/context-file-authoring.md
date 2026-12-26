# Context File Authoring

## Create Or Update Project Instructions

Follow one useful change in a clean checkout without personal skills. Where would a contributor make a costly mistake? Put the rule just before that decision. For example, “Use an isolated store for demos” belongs before the command. Restore instructions can wait for a failure.

## Layers

| Place | What belongs there |
| --- | --- |
| Provider global | Cross-project decisions, permission boundaries and provider controls |
| Project entry | Shared constraints, checkout and record ownership, routes to checks |
| Nested entry | A local exception, such as a hardware reservation |
| [Project docs](project-documents.md) | Requirements, commands and recovery at the point of use |
| [Local binding](#local-bindings) | Private machine paths and access routes |
| [Skill](skill-authoring-principles.md) | An optional workflow with a clear trigger and result |

Keep a shared safety rule at project entry even when one contributor has it globally. Edit installed assets at their source. Keep provider variants separate where tools, permissions or support files differ.

<a id="what-belongs-in-root-project-instructions"></a>
<a id="judgement-over-rules"></a>
<a id="patterns-to-reconsider"></a>
<a id="environment-activation"></a>

## Core Test

Ask what the reader will do differently. “Get an operator release before hardware tests” still permits offline checks. If contributors keep choosing the wrong interpreter, fix the launcher before adding reminders. Check the provider interface and environment before proposing hooks.

<a id="current-guidance-and-historical-records"></a>
<a id="references"></a>

## Project Artifact Conventions

Keep requirements and design with the project. Preserve original reports and link corrections. Use current records for progress and evidence. Route consequential writes and cleanup to [storage and retention](project-documents.md#settle-storage-and-cleanup-at-setup) before acting.

## Local Bindings

Keep machine facts in an ignored `AGENTS.local.md` reachable from each worktree. Exclude secrets, policy and permission grants. Direct readers there before consequential work. Defer only writes that depend on a missing destination.

<a id="dual-surface-claudemd-and-agentsmd"></a>

## Progressive Disclosure

A [task-directed link](project-documents.md#find-the-document-before-reading-it) defers reading. An import loads with its parent. A regular `CLAUDE.md` can import the project baseline with `@AGENTS.md` before Claude additions, without Windows symlinks. Keep provider globals separate. An override can replace the baseline.

## Loading Notes

Codex and Claude mechanics below reflect documentation checked on 2026-10-07. Verify the selected runtime separately.

- [Codex startup](https://learn.chatgpt.com/docs/agent-configuration/agents-md) picks the first nonempty global `AGENTS.override.md` or `AGENTS.md`, then one file at most per directory from project root to starting directory, respecting overrides and configured fallbacks. Inspect narrower instructions before editing. Do not rely on Claude imports.
- [Claude Code](https://code.claude.com/docs/en/memory#agentsmd) can read `AGENTS.md` natively from v2.1.277 subject to session support and settings. By default an ancestor or current `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` selects Claude files instead. Ancestor instructions load at launch, nested files on demand. [Path rules](https://code.claude.com/docs/en/memory#path-specific-rules) depend on matching Read, Write or Edit access. Check subagent loading separately.
- Pi 1.3.0 source and loader checks on 2026-10-17 found global context under `PI_CODING_AGENT_DIR` (default `~/.pi/agent` (runtime-home)) and one context file per ancestor directory, selected from `AGENTS.override.md`, `AGENTS.md`, `AGENTS.MD`, `CLAUDE.md` or `CLAUDE.MD`. Check descendant instructions manually. Preserve `SYSTEM.md`. Verify imports, child inheritance and resource trust separately.
- Check other providers individually, including Devin.

## Claim breadth

The broader the loading surface, the more evidence is required. Use [Claim Discipline](claim-discipline.md) before generalizing a local observation. Preserve privacy, authority and scientific commitments regardless of effectiveness claims.

## Pruning

Remove duplication and obsolete workarounds. Check links, wrappers and distributed dependencies. Rehearse the reader’s task again. A loader change needs verification in a fresh authorized session. Report untested paths.

## Attribution

The editing questions draw on Thariq Shihipar’s [“The new rules of context engineering for Claude 5 generation models”](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/), published 2026-07-24. Those results concern particular Claude models and evaluations. Shorter files alone establish no performance improvement here.
