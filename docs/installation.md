# Install and update Agents assets

Use this page for normal shared/provider installation. Run commands from the selected Agents source checkout. Source edits do not update runtime copies. Use the action's existing authority for live changes and use scratch homes for verification. The [installer contract](skill-installer-contract.md) owns reconciliation, state, adapters and recovery details.

## Preview the selected provider

Requires Python 3.9 or newer. The installer uses the Python standard library; no Python packages are required.

Review the [Codex instructions](../codex/AGENTS.md), [Claude instructions](../claude/CLAUDE.md), [Devin instructions](../devin/AGENTS.md), [Devin defaults](../devin/config.json), [Pi instructions](../pi/AGENTS.md), and [asset catalog](../catalog.json) before installing. These are opinionated workflows and global defaults. Some skills require separately installed tools or services; see each skill's `SKILL.md` for its requirements.

Portable skills have one managed runtime location at `~/.agents/skills`, which Codex, Devin and Pi discover natively. Claude receives managed copies under `~/.claude/skills`; its current documented discovery paths do not include the global shared directory. Provider-specific skills remain complete, unique assets under their provider home and are never overlaid on a same-name shared skill. Skills that require another runtime skill remain provider assets until their complete dependency chain is proven portable; for example, `babysit-pr` remains a Codex/Claude asset with its own review requirements.

From a local checkout, preview the changes first:

```bash
bash scripts/install-codex.sh --dry-run --diff
bash scripts/install-claude.sh --dry-run --diff
bash scripts/install-agents.sh --dry-run --diff
bash scripts/install-devin.sh --dry-run --diff
bash scripts/install-pi-assets.sh --dry-run --diff
```

Then run the installer for the platform you use:

```bash
bash scripts/install-agents.sh
bash scripts/install-codex.sh
bash scripts/install-devin.sh
bash scripts/install-pi-assets.sh
# Claude does not consume ~/.agents/skills, so its provider installer includes managed skill copies:
bash scripts/install-claude.sh
```

The default destinations are `~/.agents`, `~/.codex`, `~/.claude`, `${XDG_CONFIG_HOME:-~/.config}/devin` (or `%APPDATA%\devin` on Windows), and `~/.pi/agent`. Set `AGENTS_HOME`, `CODEX_HOME`, `CLAUDE_HOME`, installer-specific `DEVIN_HOME`, or `PI_CODING_AGENT_DIR` to use another directory. The shared installer is deliberately independent: provider install, prune, and uninstall commands never mutate `~/.agents`, so provider homes can be installed or removed in either order without competing for shared state. For an isolated trial:

```bash
CODEX_HOME="$PWD/.scratch-home/codex" bash scripts/install-codex.sh
CLAUDE_HOME="$PWD/.scratch-home/claude" bash scripts/install-claude.sh
AGENTS_HOME="$PWD/.scratch-home/agents" bash scripts/install-agents.sh
DEVIN_HOME="$PWD/.scratch-home/devin" bash scripts/install-devin.sh
PI_CODING_AGENT_DIR="$PWD/.scratch-home/pi" bash scripts/install-pi-assets.sh
```

Pi asset setup uses the POSIX entrypoint; native Windows Pi setup is unsupported. For the other providers on native Windows, use the PowerShell entry points:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts\install-codex.ps1 --dry-run --diff
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts\install-codex.ps1
# For Claude, use scripts\install-claude.ps1 instead.
# The shared and Devin twins are scripts\install-agents.ps1 and scripts\install-devin.ps1.
```

Set `$env:AGENTS_HOME`, `$env:CODEX_HOME`, `$env:CLAUDE_HOME`, or `$env:DEVIN_HOME` to override the corresponding Windows destination.

When migrating an existing Codex installation, install and verify the shared surface first. The Codex installer still supplies `babysit-pr`. If it is missing from the Codex home, restore it with the Codex installer before pruning the old shared copy.

Preview `install-codex.sh --prune` before applying it. Prune removes unchanged owned files from retired skills, including the former `thermo-nuclear-code-quality-review` invocation. Request the named thermo-nuclear lens in Review Change. Before pruning a customized retired invocation, follow [Keep a customized retired skill](#keep-a-customized-retired-skill) to preserve the complete bundle and its references.

## Update, prune or remove

Re-run the installer after updating your checkout. Install is copy-based and idempotent. Edit source files in this repository rather than installed copies; locally modified destinations are reported as conflicts and preserved.

If you customized a retired skill and still need its relative references, follow [Keep a customized retired skill](#keep-a-customized-retired-skill) before pruning its owning home.

`--dry-run` and `--diff` are read-only. `--prune` removes unchanged, previously managed files no longer in that home's catalog. `--uninstall` removes unchanged managed assets and reconciles managed Claude hook settings or Devin config values. Both preserve modified and foreign files. Preview either operation before applying it:

```bash
bash scripts/install-codex.sh --uninstall --dry-run --diff
```

The Claude installer merges its notification hooks while preserving unrelated settings. See the [installer contract](skill-installer-contract.md) for conflict handling and recovery.

<a id="keep-a-customized-logging-skill"></a>

### Keep a customized retired skill

An ordinary update keeps the old bundle available while you adopt its replacement. The [diagnostic logging guide](logging-diagnostics/README.md) replaces `logging-optimize`; the [test suite guide](test-suite/README.md) replaces `test-audit` and covers test-first work. Explicit prune reconciles individual files. It can keep an edited `SKILL.md` and remove the unchanged files it links to. Preview `--prune --dry-run --diff` on the actual owning home to see that plan.

If you still need the customized invocation, keep its complete bundle through the migration:

1. Close sessions using the selected copy and move its entire `skills/<name>/` directory to a private holding location outside all skill discovery roots. Keep its relative layout and verify the edited body, referenced files and any local additions are present before continuing. If you lack a complete copy, recover the missing shipped files from a backup or a scratch install of the previously installed Agents revision before restoring or invoking it. Preserve local edits.
2. Leave the original path empty. Preview and apply `--prune` with the installer for that home. For logging, select `install-agents` for the shared copy or `install-claude` for the Claude copy. The old test-audit used `install-codex` and `install-claude` for their separate provider homes. The installer can then clear the absent paths from its ownership ledger. Check that the preview has no unrelated actions you did not intend and that prune finishes successfully before restoring the bundle. Keep the held copy if reconciliation fails.
3. With the original path still empty, return the full directory to that path. Open a fresh session and verify that the customized invocation and its relative references resolve. The restored directory is now user-owned. A repeat preview should leave it alone. When you have adopted the new guide and no longer need the customized invocation, retire the directory and any separate backup yourself under your normal local storage policy.

The former GTSAM skill could write documentation notes under `skills/gtsam-doc/cache/` in the selected provider home. The catalog never owned those generated notes. Keep useful notes with their provenance and confirm the project’s library version before reusing their API details. [Versioned dependency pointers](project-documents.md#leave-versioned-dependency-pointers)

## Recover a conflict

Use [diagnosis and recovery](development.md#diagnosis-and-recovery). Preserve modified/foreign bytes and the ownership ledger. A preview reports the actual conflict; it does not authorize broad replacement or erase historical ownership.
