# Develop and maintain Agents

Work in the task-selected source checkout and read [AGENTS.md](../AGENTS.md). The [installer contract](skill-installer-contract.md) owns catalog and reconciliation behavior. No private record store is needed for public contributions.

## Checks

From the selected source root, run the checks relevant to the change:

```bash
python3 scripts/validate_catalog.py
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests
bash scripts/test-prune-safety.sh
```

[CI](../.github/workflows/validate.yml) runs these checks on Python 3.9 and 3.13. Before moving the runner, check [Python build availability](https://github.com/actions/python-versions/blob/main/versions-manifest.json) for both. To try the minimum version locally use `uv run --python 3.9 --no-project python -m unittest discover -s tests`. See [maintainer checks](#maintainer-checks) for sibling ownership and local records.

### Maintainer checks

With the registered sibling repositories present, run `python3 scripts/check_cross_repo_consistency.py`. If this checkout has an ignored `docs/harness/` ledger, run `harness check` here. For a provider change check the [installer contract](skill-installer-contract.md), including [conflict recovery](#diagnosis-and-recovery). The Claude project wrapper imports `@AGENTS.md` before provider additions.

## Local outputs and retention

Test installer changes in [disposable homes](installation.md#preview-the-selected-provider) before live use. Unit tests create their own fixtures. For substantial work, separate attempts in ignored `.scratch-home/` or another selected scratch directory. Keep bulky logs there. Record the command, host, path, decisive result and remaining owner in the issue, PR or local task. Retain needed evidence through review and recovery and state when it can be retired. Keep installed homes and their ownership ledgers out of scratch cleanup.

## Diagnosis and recovery

For a missing source or broken reference, run the validators above from this checkout. For an install conflict, keep the destination intact.

1. With appropriate access, [preview](installation.md#preview-the-selected-provider) the owning installer with `--dry-run --diff` against the **same home**. A conflict preserves the file and exits nonzero. A clean scratch preview says nothing about an existing conflict elsewhere.
2. Compare `catalog.json` (desired files) with that home's `.agents-install-state.json` (ownership and last installed signatures). The [installer contract](skill-installer-contract.md) distinguishes local edits, foreign files, invalid ledgers and adapter conflicts. Never erase state to get past a refusal. Pruning and uninstall depend on it.
3. Preview a known-good source revision or ask the operator how to reconcile the conflicting file. There is no force option. Require permission before live changes. Repeat the preview and verify the actual destination. Record the cause or remaining uncertainty with the result.

## Check guidance and distribution

Follow a reader through the delivered files. Check links and code-formatted paths in the [portable copy](project-guide-distribution.md), provider home or skill directory as applicable. Exercise affected installers in scratch homes. A working source link can still be absent from an installed copy.

| Try | What should happen |
| --- | --- |
| [Shelf Report](examples/shelf-report/AGENTS.md) filter repair | Reach local checks without compulsory general reading, preparation or review skills. |
| Retry a Save that might have committed | Reach `docs/codex-implementation.md` before changing retries. |
| Reorganize docs or edit agent instructions | Reach `docs/project-foundations.md` for organization and `docs/context-file-authoring.md` for instruction writing. |
| Dispute a review finding | Identify the decision owner, caller effect and correction check without a review skill. |
| Assess a consultation with a missing attachment and a proposed goal change | Identify both gaps without publishing or silently adopting the proposal. |
| Resume research without experiment skills | Compare the frozen plan to actual execution, retain contrary results and separate validity from adoption. |
