# Develop and operate Shelf Report

All commands on this page are illustrative. This folder contains a document example, not the `shelf-report` program, its packaging or tests. In a real repository, maintain these commands against its actual launcher and check their output.

## Setup and run

The hypothetical project uses Python 3.12 and uv. Work from your usual source checkout. uv keeps the prepared environment in `.venv/`; use `uv cache dir` to locate its cache. From the source root:

```sh
uv sync
uv run shelf-report export samples/stock.csv --output report.md
```

`uv sync` prepares the project environment; `uv run` selects it. Callers need no separate activation instruction. The export reads the sample and creates or replaces `report.md`. Use an output path you own, especially during development. [The README](../README.md#try-the-ordinary-path) shows the filtered result; [the spec](export-stock-report.md) owns exact behavior and exit codes.

To check repeat use, open a fresh shell at the same checkout with the previous preview unavailable. Write to a fresh path and compare the result with the [filtered report in the README](../README.md#try-the-ordinary-path).

```sh
uv run shelf-report export samples/stock.csv --output preview.md --below 5
```

For the workshop's actual stock, use the same command with the workshop's private persistent data directory. The operator can record its absolute path in optional `AGENTS.local.md`. Set `SHELF_DATA` to that directory, keep the required CSV in `inputs/stock.csv` and create the `reports/` directory before the first real export. A successful export writes `reports/last-good.md`. Add `--below 5` when you only need items below five units.

Choose a local filesystem that supports same-directory replacement and use one writer per report destination. A scheduled export and a manual export to `reports/last-good.md` must run separately. See [EXP-3](export-stock-report.md#EXP-3).

```sh
mkdir -p "${SHELF_DATA:?set the workshop data directory}/reports" &&
uv run shelf-report export "${SHELF_DATA:?set the workshop data directory}/inputs/stock.csv" --output "$SHELF_DATA/reports/last-good.md"
```

The exporter stages publication beside the destination. Use a different output filename for each concurrent preview. The sample command is a local, rebuildable preview. Shelf Report has no service database or release store.

## Checks

The illustrative focused command is:

```sh
uv run pytest tests/test_export_cli.py
```

The suite would invoke the public CLI in isolated temporary directories, using the cases in [the spec](export-stock-report.md#examples-and-check-routes). Expected Markdown comes from those independently written fixtures, not the production renderer. For preservation cases, retain known report bytes, invoke the command with the failing input and compare the output bytes. Check exit status and the relevant stderr information as well.

Changing a private temporary filename should not break the behavior checks. Truncating OUTPUT before validation should break them. Use those distinctions if the suite's value is uncertain; do not add a mandatory mutation test to every change.

A behavior change also checks affected docs and links. Run the actual project's existing broader suite when shared code or a concrete remaining risk requires it; this example does not invent an all-project release gate.

## Diagnose an export

Start with the command, selected input/output paths and exit status. Keep user input intact.

- Code 2: correct the input or threshold identified by the error. Verify that the previous report remains unchanged before rerunning.
- Code 1: inspect the reported rendering or destination failure. Check the supported parent directory and available space. Preserve a useful failed temporary file while investigating; do not replace the good report with it.
- Code 0 with an unexpected report: compare the full input, threshold and expected spec example. A filtered report does not mean the source inventory was changed.

Use a small reproduction in an owned temporary directory. Retain the original failure and source/configuration in the existing issue; put a reusable diagnosis fact here only when future users need it. Fix a recurring setup problem in the project command when possible.

## Outputs and history

The test runner tears down successful test scratch. If an invalid production CSV reveals a defect, retain a small suitable reproduction and the failure result under the workshop's `evidence/<issue>/`; link the location, owner and review or retirement condition from the existing issue. Keep the report used by the workshop with its data.

“Clean up the exporter” starts with the export spec and source. “Reclaim disk from old previews” starts with the generated preview locations. Inspect and size the selected paths. Check for readers and active or scheduled exports, and skip any destination that may be in use during cleanup. Remove the authorized reproducible previews and measure the same locations again. Keep the working stock CSV and last good report in use, and keep evidence while its linked investigation needs it. The uv cache and installed tools follow their own maintenance commands.

For this fictional collection, [bug 07](../history/bug-07/record.md) demonstrates retained original bytes and [change 12](../history/change-12-low-stock.md) demonstrates how a later feature links them without rewriting them. These are teaching artifacts, not runtime qualification.
