# Agents

Edit [catalog sources](catalog.json) here. Installed copies are generated. For Codex defaults edit [codex/AGENTS.md](codex/AGENTS.md), then verify the [installed routes](docs/development.md#check-guidance-and-distribution) and [conflict recovery](docs/development.md#diagnosis-and-recovery) in scratch homes.

## Purpose of the project guide

The [portable guide](docs/project-foundations.md) teaches authors how instructions, optional skills, specs, architecture and commands fit together. A [Shelf Report](docs/examples/shelf-report/README.md) contributor should be able to make a change using just that project's entry and affected docs.

## Boundary

The [installer](docs/skill-installer-contract.md) manages physical catalog sources and this repository's recorded assets only. Preserve foreign files and provider differences in tools, permissions and support files. Never overlay provider skills on shared skills. [Claude auto-mode](docs/claude-auto-mode.md) stays manual. The Claude wrapper imports `@AGENTS.md` before local additions.

## Stop / Ask gates

Ask the operator before live mutation of provider or shared homes, Pi accounts or permissions, including installation, migration and pruning. Require specific approval for GitHub changes, pushes, branch deletion, reading app-private settings, auth, caches, raw session logs or private transcripts, moving Harness-coupled `harness-*` sources across repositories or changing installer ownership.

## Commands

Use [development checks](docs/development.md#checks) and [provider previews](docs/installation.md#preview-the-selected-provider). Local maintainers check sibling ownership with `python3 scripts/check_cross_repo_consistency.py` and ignored `docs/harness/` with `harness check` when present. Public work needs no private records.

## Branching and publishing

Use this checkout unless the operator requests a worktree. Default to `main` and use short feature branches for substantial changes.
