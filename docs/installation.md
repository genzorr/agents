# Install and update Agents assets

Run from the selected source checkout with Python 3.9 or newer. The installer uses only the standard library. If you only need the [project guide](project-foundations.md), read it directly.

## Preview the selected provider

Review the [catalog](../catalog.json) and the instructions for the home you intend to change. Some skills require tools or services listed in their `SKILL.md`.

| Home | Installer in `scripts/` | Override | Default |
| --- | --- | --- | --- |
| [Shared skills](../shared/skills/) | `install-agents.sh` | `AGENTS_HOME` | `~/.agents` |
| [Codex](../codex/AGENTS.md) | `install-codex.sh` | `CODEX_HOME` | `~/.codex` |
| [Claude](../claude/CLAUDE.md) | `install-claude.sh` | `CLAUDE_HOME` | `~/.claude` |
| [Devin](../devin/AGENTS.md) | `install-devin.sh` | `DEVIN_HOME` | `${XDG_CONFIG_HOME:-~/.config}/devin` or `%APPDATA%\devin` |
| [Pi](../pi/AGENTS.md) | `install-pi-assets.sh` | `PI_CODING_AGENT_DIR` | `~/.pi/agent` |

Codex, Devin and Pi discover shared skills from `~/.agents/skills`. Select the shared installer separately if you want those skills. Provider installers never alter the shared home. Claude installs its own managed copies. Each provider skill must stand alone, including its dependencies and permissions.

Try one provider in a fresh disposable directory. This example installs Codex assets there, then checks that the repeat preview reports zero actions.

```bash
trial=$(mktemp -d) || exit 1
CODEX_HOME="$trial/codex" bash scripts/install-codex.sh
CODEX_HOME="$trial/codex" bash scripts/install-codex.sh --dry-run --diff
```

For actual setup select the intended home and run its installer with `--dry-run --diff`. For example, `bash scripts/install-codex.sh --dry-run --diff` uses the selected Codex home. Review the paths and changes. Resolve [conflicts](#recover-a-conflict) first. With permission to install, repeat **only that command** without the preview flags. Repeat the preview to verify. Source edits alone leave installed copies unchanged.

On Windows use the matching `.ps1` script and `$env:CODEX_HOME` or the corresponding override above. Pi assets require the POSIX entrypoint.

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts\install-codex.ps1 --dry-run --diff
```

### Provider differences

- **Codex migration.** Install and verify shared assets first. Codex still supplies `babysit-pr`. Restore it with the Codex installer before pruning any former shared copy. The former `thermo-nuclear-code-quality-review` procedure is a named lens in Review Change.
- **Devin.** The installer merges [defaults](../devin/config.json) into strict JSON. Project rules stay enabled and foreign-tool imports stay disabled. It leaves unrelated model and permission choices alone. Conflicting values, edited managed settings, invalid JSON and JSON with comments stop reconciliation. Credentials are outside installer ownership.
- **Claude and Pi.** See [Claude auto-mode](claude-auto-mode.md) and [Pi setup](pi-setup.md) for separate configuration. The optional [Codex permission installer](codex-thread-bridge.md) is also separate.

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
