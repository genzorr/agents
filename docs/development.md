# Develop and maintain Agents

Use the [assigned checkout](../AGENTS.md). Public contributions need no private records.

## Checks

From the repository root run the checks relevant to the change.

```bash
python3 scripts/validate_catalog.py
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests
bash scripts/test-prune-safety.sh
```

[CI](../.github/workflows/validate.yml) covers Python 3.9 and 3.13. Try the minimum with `uv run --python 3.9 --no-project python -m unittest discover -s tests`. Check [build availability](https://github.com/actions/python-versions/blob/main/versions-manifest.json) before changing runners.

### Maintainer checks

With registered siblings run `python3 scripts/check_cross_repo_consistency.py`. If this checkout has an ignored `docs/harness/` ledger, run `harness check`. The Claude project wrapper imports `@AGENTS.md` before provider additions.

## Local outputs and retention

Test installers in [disposable homes](installation.md#preview-the-selected-provider). Keep substantial attempts and logs separate in ignored `.scratch-home/` or another scratch location. Link the host, command, path, result, remaining owner and retention decision from the issue, PR or task. Protect installed homes, ledgers and evidence needed for review or recovery.

## Diagnosis and recovery

For missing sources run the validators. For an install conflict, keep the target intact.

1. With appropriate access preview the owning installer with `--dry-run --diff` against the affected home. Check any partial prune or uninstall effects.
2. Compare the desired `catalog.json` files with the home's `.agents-install-state.json` signatures. The [installer contract](skill-installer-contract.md) covers local edits, foreign files, invalid ledgers and adapter conflicts.
3. Preserve local changes. Preview a known-good revision or ask the operator how to reconcile the conflict. There is no force option. After authorized repair repeat the preview, verify the destination and report remaining uncertainty.

## Check guidance and distribution

Check links and literal paths in the [portable copy](project-guide-distribution.md), provider home or installed skill. Try an affected path without personal skills.

| Case | Expected decision |
| --- | --- |
| [Shelf Report](examples/shelf-report/AGENTS.md) repair | Reach local checks directly. |
| Save may have committed | Check `docs/codex-implementation.md` before changing retries. |
| Project or instruction rewrite | Find `docs/project-foundations.md` or `docs/context-file-authoring.md` respectively. |
| Disputed finding | Identify the owner, caller effect and repair check. |
| Consultation missing an attachment and proposing a goal change | Flag both without publishing or adopting the proposal. |
| Research pickup | Compare execution to the frozen plan, keep contrary evidence and separate validity from adoption. |
