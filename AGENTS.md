# Agents

## Boundary

Edit [catalog sources](catalog.json). Verify [Codex defaults](codex/AGENTS.md) and other [delivered files](docs/development.md#check-guidance-and-distribution) in scratch homes. Preserve foreign files and provider differences. Never overlay provider skills on shared skills. [Claude auto-mode](docs/claude-auto-mode.md) stays manual.

## Purpose of the project guide

A contributor should be able to change [Shelf Report](docs/examples/shelf-report/README.md) using only its project files. Use the [portable guide](docs/project-foundations.md) when writing those instructions.

## Stop / Ask gates

Ask the operator before live mutation of provider or shared homes, Pi accounts or permissions. Require specific approval for GitHub changes, pushes, branch deletion, reading private settings, credentials, caches or raw sessions and transcripts, changing installer ownership or moving Harness-coupled skills across repositories.

## Commands

Run [checks](docs/development.md#checks) and [installer previews](docs/installation.md#preview-the-selected-provider) as applicable. Local maintainers also check sibling ownership and private Harness records [when present](docs/development.md#maintainer-checks).

## Branching and publishing

Use this checkout unless asked for a worktree. Use short branches from `main` for substantial work.
