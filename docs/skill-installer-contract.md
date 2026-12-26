# Skill Installer Contract

Use [command behavior](#2-command-surface) to predict a change, [scratch checks](#4-scratch-home-testing-and-live-gate) before live use and [recovery](#9-idempotency-conflict-handling-and-rollback) on conflict. Paths to scripts and sources below are relative to the Agents repository.

## 1. Purpose and ownership

`catalog.json` defines desired Agents assets. Each home's `.agents-install-state.json` records what Agents previously installed there. The engine, wrappers and validators share the catalog. Only files present in this repository can ship from it.

- Shared `agents` owns provider-neutral skill directories. Codex, Devin and Pi discover them independently. Their installers leave the shared home untouched. Claude installs its own copies.
- A runtime must never receive both a shared and a provider-specific skill under the same name. Keep distinct variants when tool names, frontmatter, permissions, invocation, behavior or support files differ. Sharing source does not select a shared installation.
- Agents also owns its provider instructions, commands, subagents, rules, Claude notifications, Devin defaults and explicitly selected documents. Preserve foreign assets such as `codex-primary-runtime`, Harness skills and stop gates, and `harvest-sessions`. See [repository boundaries](#10-per-repository-applicability).

## 2. Command surface

| Command | Writes | Effect |
| --- | --- | --- |
| Validate | No | Check catalog, sources, targets, metadata, references, boundaries and state compatibility. |
| `--dry-run` or `--diff` | No | Show proposed file and adapter changes. Diff implies dry run. No directories, file or mode changes, state migration or settings writes. |
| Install or update | Yes | Create missing outputs, adopt exact matches and update unchanged recorded files. Preserve conflicts. |
| `--prune` | Yes | Install current assets **and** retire eligible stale outputs. |
| `--uninstall` | Yes | Reconcile all recorded outputs including retired ones and managed settings. Delete state only after successful reconciliation. |

Choose at most one of prune and uninstall. **Both can finish safe actions despite conflicts.** Inspect the resulting files and ledger before retrying.

| Platform | POSIX wrapper under `scripts/` | Home variable | Default |
| --- | --- | --- | --- |
| `agents` | `install-agents.sh` | `AGENTS_HOME` | `~/.agents` (runtime-home) |
| `codex` | `install-codex.sh` | `CODEX_HOME` | `~/.codex` (runtime-home) |
| `claude` | `install-claude.sh` | `CLAUDE_HOME` | `~/.claude` (runtime-home) |
| `devin` | `install-devin.sh` | `DEVIN_HOME` | Platform XDG/AppData Devin directory |
| `pi` | `install-pi-assets.sh` | `PI_CODING_AGENT_DIR` | `~/.pi/agent` (runtime-home) |

Wrappers resolve this checkout and execute the standard-library engine `scripts/install-assets.py <platform>`. `scripts/lib/python.sh` probes interpreters by execution to enforce `requires-python` and reject nonworking aliases. Failure gives one diagnostic.

On native Windows use the four matching PowerShell wrappers. Pi requires POSIX. WSL Bash selects a different home. The wrappers dot-source `scripts\lib\python.ps1`, probe Python, forward options and propagate exit status.

```powershell
$env:CLAUDE_HOME = "$PWD\.scratch-home\claude"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts\install-claude.ps1 --dry-run --diff
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts\install-claude.ps1
$env:CODEX_HOME = "$PWD\.scratch-home\codex"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts\install-codex.ps1 --dry-run --diff
$env:AGENTS_HOME = "$PWD\.scratch-home\agents"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts\install-agents.ps1 --dry-run --diff
$env:DEVIN_HOME = "$PWD\.scratch-home\devin"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts\install-devin.ps1 --dry-run --diff
```

Pi's asset installer owns only cataloged skills, global guidance and documents. `scripts/install-pi.py` manages separate permissions with `.agents-pi-setup.json`. `genzorr/pi-accounts` owns accounts and maintenance. Only explicit legacy retirement reconciles unchanged historical account outputs. Asset operations leave auth, pools, sessions, permission settings, service units and optional setup state alone. Only `scripts/migrate-pi-assets.py` handles exact provisional Codex links and the selected Codex skills setting, with reversible state.

## 3. Ownership and prune invariant

Prune removes a file only if all three checks pass.

1. This home's ledger proves Agents ownership with a trusted baseline.
2. The current catalog no longer selects the target.
3. Its SHA-256 and mode match the installed signature.

Ordinary install retains stale records. Uninstall also requires recorded ownership and a matching signature but includes current targets. It never adopts a file. Install can adopt an exact unrecorded match. For unrecorded global instructions check the exact exceptions in section 5. Preserve and report other differing unmanaged contents. A legacy filename alone proves nothing.

## 4. Scratch-home testing and live gate

Exercise every mutating command in isolated homes before live use. Start with absent destinations. Prove that dry run and diff leave them absent. Test installation, repeat with zero changes, update, prune and uninstall. Install Codex and Devin in both orders and verify the shared files and ledger remain byte-identical.

```bash
CLAUDE_HOME="$PWD/.scratch-home/claude" bash scripts/install-claude.sh --dry-run --diff
CLAUDE_HOME="$PWD/.scratch-home/claude" bash scripts/install-claude.sh
CLAUDE_HOME="$PWD/.scratch-home/claude" bash scripts/install-claude.sh --prune --dry-run
CODEX_HOME="$PWD/.scratch-home/codex" bash scripts/install-codex.sh --dry-run --diff
CODEX_HOME="$PWD/.scratch-home/codex" bash scripts/install-codex.sh
CODEX_HOME="$PWD/.scratch-home/codex" bash scripts/install-codex.sh --prune --dry-run
AGENTS_HOME="$PWD/.scratch-home/agents" bash scripts/install-agents.sh --prune --dry-run
DEVIN_HOME="$PWD/.scratch-home/devin" bash scripts/install-devin.sh --prune --dry-run
```

**Each live install, update, prune, uninstall or Pi migration needs explicit operator approval.** Repository checks use scratch homes exclusively.

## 5. Platform adapter safety

Codex and Devin install provider-specific `AGENTS.md` and Claude installs `CLAUDE.md`. Install into an absent path, adopt an exact match or update a file that matches its recorded signature. Only for unrecorded files, an empty file or the exact historical platform header plus managed marker also permits replacement, even after edits to the body. Preserve and report other instructions. Keep real files in separate provider homes. In projects a Claude wrapper imports `@AGENTS.md` and adds only Claude-specific differences. Codex permissions stay with `scripts/install-codex-permissions.py`.

- **Pi** installs cataloged `pi/AGENTS.md` under normal ownership rules. Leave `SYSTEM.md` and project instructions alone. A provisional link remains a conflict until explicit migration. Never write through it.
- **Devin** respects project instructions and session model and permissions. Merge cataloged `config.json` leaves, recording exact paths and values. Preserve unrelated settings. Conflicting unmanaged values, edited or moved managed values, non-object roots, invalid JSON and comments leave original bytes intact and report conflict. Credentials, authentication, MCP and permissions stay outside this adapter.
- **Claude** merges only its hooks into `settings.json`. Preserve unrelated settings, commands and existing mode. Use normal creation mode for new files. Record exact commands and script target. Invalid JSON, malformed adapter data, missing prerequisites or changed historical commands report failure. Uninstall removes only exact recorded or safely inferred Agents commands.

A malformed current hook fragment or a command missing the managed notifier blocks merging and preserves installed wiring. Uninstall ignores the current fragment. Prune can retire recorded leaves that no current fragment claims.

The hook catalog requires one `posix-script` and one `windows-script` with matching `<name>.sh` and `<name>.ps1` targets, plus one `settings-hooks` fragment. Install both scripts. Wire exactly one using the sole token `__CLAUDE_NOTIFY__` with JSON-safe escaping. POSIX uses the shell script. Native Windows calls `powershell.exe` with the double-quoted native path. For cross-platform recovery derive the command from the recorded `script_target`, independent of today's host. Derive the twin from its name so state cannot claim extra files.

## 6. Desired catalog and source layers

Each entry requires `id`, `kind`, `platforms`, `owner`, `source` and `install_target`. Only `handling`, `tags` and `$comment` are optional. Use the five platforms above. A file or directory source includes nested files, support assets, metadata and modes. Ordered layers use `path`, `target` and `role` for distinct destinations or adapter inputs.

Use home-relative targets without a home prefix. Reject unknown keys, invalid platforms, traversal, absolute targets, missing or escaping sources, symlinked trees, duplicate or reserved IDs, colliding targets or layers and incomplete physical coverage.

Ship documents where readers resolve them. A skill's `docs/<name>.md` and its operative dependencies travel as explicit layers under `skills/<skill-id>/docs/`. A home-root reader such as Claude's model rule needs `kind: traveling_document` and its own explicit platform target. Add a home copy only for a real home reader. Runtime text scanning cannot select assets.

## 7. Historical install state

Validate `schema_version`, `owner`, `platform`, path-keyed `files` and historical `adapters` before mutation. Reject malformed or foreign state and platform mismatches. Each file records asset ID, kind, SHA-256, mode, owner and baseline trust. Adapters retain structural hook leaves or Devin paths and values.

- Import `.agents-doc-manifest` once and record baseline trust. Remove the old manifest only after successful migration. Untrusted baselines cannot authorize deletion.
- Only a `settings-hooks` notifier can change catalog identity. Require intact Agents hook state, a trusted baseline, a non-foreign ID and a signature matching either installed bytes or current source. Reject all other mismatches.

Write state atomically on mutation. Retain unresolved entries for retry. Clean empty directories only after removing owned files.

## 8. Validation behavior

`scripts/validate_catalog.py` and the engine use `scripts/agent_catalog.py`. Check schema, identities, bidirectional coverage, complete expansion, frontmatter names and descriptions, safe paths, collisions, ownership and state compatibility. Validate traveling references in skills, commands, subagents, rules and global instructions. `scripts/validate_skills.py` checks portability and catalog-backed text references. Shared layers must be byte-identical across consumers. Provider variants can differ.

## 9. Idempotency, conflict handling, and rollback

Identical sources and modes yield zero file actions. On destination conflict ordinary install stops before applying planned changes, though it may save recovered migration state. Prune and uninstall can finish safe actions while reporting conflicts. Inspect the ledger and affected paths even on exit 2.

Preview a known-good revision in scratch. With approval rerun against the selected live home or restore a prior backup. No force flag can replace an unproven destination. Resolve it separately with the operator.

## 10. Per-repository applicability

| Repository | Managed set | Validate | Install | Update | Prune | Uninstall |
|---|---|---|---|---|---|---|
| agents | `catalog.json` assets, explicit traveling documents, and historical state | yes | yes via shared engine | re-run install | yes | yes |
| harness | physically present `harness-*` assets and coupled files | repository-native | yes | re-run install | yes | deferred unless its contract changes |
| session-harvester | `skills/harvest-sessions/` complete directory | repository-native | yes | re-run install | yes within owned directory | yes |

## References

- `catalog.json` — Agents desired-state catalog.
- `scripts/agent_catalog.py` — shared catalog model, validation, and expansion.
- `scripts/install-assets.py` — shared stdlib installer engine.
- `scripts/validate_catalog.py` and `scripts/validate_skills.py` — repository validation surfaces.
