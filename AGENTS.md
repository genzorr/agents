# Agents

Edit catalog sources here, never installed copies. For global Codex instructions change `codex/AGENTS.md` and test [scratch installation and recovery](docs/development.md#diagnosis-and-recovery). See the [provider map](README.md#choose-a-starting-point) and [catalog](catalog.json).

## Purpose of the project guide

The [portable guide](docs/project-foundations.md) helps authors structure, write and maintain global and project instructions, skills, specs, architecture and commands together. Test changes with [Shelf Report](docs/examples/shelf-report/README.md). The next contributor should need only that project's entry and affected docs.

## Boundary

Use the existing checkout unless the operator requests a worktree. Local records live in ignored `docs/harness/` when present. Public contributions need no private records. For substantial outputs see [retention](docs/development.md#local-outputs-and-retention).

The [installer](docs/skill-installer-contract.md) manages only physical cataloged sources and this repository's recorded assets. Never prune foreign files or overlay same-name provider skills on shared skills. Preserve provider-specific tools, permissions and supporting files. [Claude auto-mode](docs/claude-auto-mode.md) stays manual. The regular Claude project wrapper imports `@AGENTS.md` before Claude additions.

## Stop / Ask gates

Ask the operator before live mutation of `~/.agents`, `~/.codex`, `~/.claude`, `~/.config/devin`, `~/.pi/agent` or Pi accounts and permissions, including installation, migration and pruning. Also require approval for GitHub changes, remote pushes, branch deletion, reading app-private settings/auth/cache files, raw session logs or private transcripts, moving Harness-coupled `harness-*` sources across repos or changing installer ownership.

## Commands

Use [development checks](docs/development.md#checks) and [installer previews](docs/installation.md#preview-the-selected-provider). Check sibling ownership with `python3 scripts/check_cross_repo_consistency.py` and local tracking with `harness check` when available.

## Branching and publishing

Default to `main`. Use short feature branches for non-trivial changes.
