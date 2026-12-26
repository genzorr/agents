# Install and update Agents assets

For docs alone, open the [project guide](project-foundations.md). For installation, run from the selected checkout with Python 3.9+ and the standard library.

## Preview the selected provider

Try Codex in a disposable home. The first preview leaves the destination absent. After installation, the second should report zero file and adapter actions.

```bash
trial=$(mktemp -d) || exit 1
(
  set -e
  export CODEX_HOME="$trial/codex"
  bash scripts/install-codex.sh --dry-run --diff
  bash scripts/install-codex.sh
  bash scripts/install-codex.sh --dry-run --diff
)
```

For other homes substitute both the installer and variable. Check the [catalog](../catalog.json) and any tools required by the selected skills.

| Home | Script under `scripts/` | Override | Default |
| --- | --- | --- | --- |
| [Codex](../codex/AGENTS.md) | `install-codex.sh` | `CODEX_HOME` | `~/.codex` |
| [Shared](../shared/skills/) | `install-agents.sh` | `AGENTS_HOME` | `~/.agents` |
| [Claude](../claude/CLAUDE.md) | `install-claude.sh` | `CLAUDE_HOME` | `~/.claude` |
| [Devin](../devin/AGENTS.md) | `install-devin.sh` | `DEVIN_HOME` | `${XDG_CONFIG_HOME:-~/.config}/devin` or `%APPDATA%\devin` |
| [Pi](../pi/AGENTS.md) | `install-pi-assets.sh` | `PI_CODING_AGENT_DIR` | `~/.pi/agent` |

**Before using a real home**, preserve any local edits and the ownership ledger. Without a file entry, an old Codex, Claude or Devin global with its exact managed header and marker can be replaced even if the body changed.

Finish the [scratch checks](skill-installer-contract.md#4-scratch-home-testing-and-live-gate). Confirm the destination **outside the subshell**. Preview that home with `bash scripts/install-codex.sh --dry-run --diff` or its equivalent. Resolve [conflicts](#recover-a-conflict). Each live change needs operator approval. Remove only the preview flags to apply. Repeat the preview and verify loading in a fresh session.

On Windows set the corresponding `$env:` variable and use the matching PowerShell script. Pi requires POSIX.

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts\install-codex.ps1 --dry-run --diff
```

### Provider differences

- Codex, Devin and Pi discover shared skills separately. Install shared assets first when needed. Claude supplies its own copies and merges notification hooks, preserving unrelated settings.
- Devin enables project rules and disables foreign-tool imports. It merges [defaults](../devin/config.json) into strict JSON. Conflicts, local changes to managed values and invalid JSON including comments block installation. It leaves unrelated model choices, permissions and credentials alone.
- [Codex permissions](codex-thread-bridge.md), [Claude auto-mode](claude-auto-mode.md) and [Pi configuration](pi-setup.md) have separate setup.

## Update, prune or remove

Update the source and repeat the install. Existing copies change only through installation. Before pruning, [check old names](toolbox.md#provider-setup-and-migration) and [preserve edited bundles](#keep-a-customized-retired-skill). Preview removal for **each** affected home.

```bash
bash scripts/install-codex.sh --prune --dry-run --diff
bash scripts/install-codex.sh --uninstall --dry-run --diff
```

Choose one. `--prune` installs current assets and removes retired ones. `--uninstall` removes managed assets, including managed Claude hooks or Devin settings. Both preserve foreign files and edits to recorded outputs. **Either can finish safe changes and still exit 2 with a conflict.** Inspect the resulting state before retrying.

<a id="keep-a-customized-logging-skill"></a>

### Keep a customized retired skill

An ordinary update keeps retired skills. Pruning works file by file. An edited skill may survive without its dependencies.

1. With approval, close sessions using the skill. Move the entire bundle to a private location outside discovery. Verify local changes and relative references. Recover missing files from backup or a scratch install of the previous revision.
2. With the path empty, preview prune for the owning home. Check for unrelated changes before applying. Keep the bundle aside until reconciliation succeeds.
3. Restore the complete bundle to the still-empty path. Verify invocation and references in a fresh session. The restored files are user-owned. Confirm a repeat preview leaves them alone.

## Recover a conflict

On an ordinary install a conflict stops planned changes. Preserve the files and `.agents-install-state.json`. Follow [conflict recovery](development.md#diagnosis-and-recovery) with the same home. Never erase ownership to get past a refusal.
