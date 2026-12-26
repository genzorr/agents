# Write project documents people can use

## Start with one useful path

Give a new reader a purpose, a first command, an expected result and one consequential failure. For example:

> [Shelf Report](examples/shelf-report/README.md) helps a workshop decide what to restock. It reads a stock CSV and writes a Markdown report. Invalid input leaves the last good report intact. Try the sample CSV below.

For research, start with the question and deciding evidence. A small project can keep behavior, usage, checks and design in one README. Split out a page when a reader needs it. During implementation, exercise the path. Label proposals and illustrative commands clearly.

## Settle storage and cleanup at setup

Give the supported source, environment, commands, inputs, outputs, build and cache locations and limits where applicable. Keep portable defaults with source. Route readers to optional [local bindings](context-file-authoring.md#local-bindings) before machine-specific work. See the [Shelf Report example](examples/shelf-report/docs/development.md#setup-and-run).

- **Build and install.** Use a stable working checkout per developer. Give each execution target one ordinary product installation and build location. Select datasets and their settings through that product. Separate writable locations when concurrent work needs isolation. Use normal tool caches and test cleanup.
- **Data and results.** Give live state, required inputs and unique outputs durable owners outside disposable work. Protect private data. A checkout backing an editable install remains a live dependency. The producer preserves the candidate and evidence until the responsible owner decides whether to select it.
- **Evidence.** A routine check can leave just the command and outcome. Keep decisive and contrary results, plus selected visuals when useful. Link the actual locations, basis, limits and retention duties from the existing record. Use native maintenance commands for releases, live state and shared caches.
- **Cleanup.** Let tools retire their own scratch. Before other removal, confirm the requested scope. Clarify only ambiguities that would materially change deletions. Check unique commits, pending and ignored files, retained evidence, active readers and writers, installed dependencies and recovery. Use the owner's supported removal commands. For disk or workspace cleanup, measure the same roots before and after, including selected external destinations. Explain significant survivors.

## Find the document before reading it

Keep useful filenames stable. Prefer descriptive names like `export-stock-report.md` to `phase-2.md`. A directory listing or `rg --files docs -g '*.md' -g '!docs/harness/**'` can reveal the current pages without reading their contents. Narrow the root in large projects. Search by term if needed. Read the relevant section with its conditions and exceptions. Omitted subtrees may still matter.

For a change to invalid-input handling, follow the entry to the export spec, validation and publication design, and check command. Follow historical claims to original evidence when the change depends on them.

## Give each page a question

| Location | Reader’s question |
| --- | --- |
| README | Who uses this, what works today and how do I start? |
| Agent entry | What must I know before acting and where are the relevant checks? |
| Behavior spec | Which outcomes, errors, non-events and quality limits are promised? |
| Architecture | How do responsibilities, data and control flow support those promises? |
| Development or operations | How do I set up, run, diagnose, retry and recover? |
| Existing work record | What changed, against which source and evidence, and what remains? |
| Retained report | What did the original author or execution establish, with what limits? |

One page can answer several questions. Link to the maintained procedure instead of copying it.

## Write the behavior before the design

> With an existing report and a CSV containing `Adapter,three`, export exits with code 2, identifies the invalid row on stderr and preserves the report bytes.

Derive the expectation from the agreed requirement or an independent reference. If an algorithm, interface or format is mandatory, name the source of that constraint. An ordinary repair may restore an existing promise unchanged.

Use stable clause IDs where callers need them. Keep the ID when clarifying the same promise. Give a new one to a new promise. Retired IDs stay retired. A link to a test helps readers find evidence, but they still need to check its coverage.

## Write the architecture as an explanation

> Validate the whole CSV before filtering so a malformed row cannot disappear. Render into a temporary file beside the destination. The publisher owns replacement. The CLI passes the input and reports the outcome.

Trace a representative input, including a failure. Identify the state owner, authorized writers and consequential tradeoffs. Name useful files or symbols without duplicating a module inventory. Distinguish current design from proposed changes. Resolve conflicts with an agreed spec by repairing the product or obtaining a behavior decision.

## Write commands people can use

State the working directory, prerequisites, inputs, side effects, resource costs and expected output. Put operational restrictions before the command. Explain how to recognize failure, retry safely and recover. [Shelf Report’s development page](examples/shelf-report/docs/development.md) illustrates this with fictional commands.

Derive actual commands from the launcher, configuration, help, tests and operations guidance. Keep recurring setup and dependency selection executable. Leave task inputs and resource choices explicit.

- **New setup.** From a fresh shell, make earlier disposable outputs unavailable. Use declared inputs and a fresh output.
- **Update.** Use the normal launcher on the affected target. Confirm the executable, loaded implementation and effective settings. Exercise the selected feature. A stale binary on PATH can survive a successful build.
- **Refusal.** Check that a missing required feature fails visibly. If a defined alternative exists, check when it is eligible and report what actually ran.

State the verification limits. A build alone establishes neither scientific validity nor adoption. For [Docker rebuilds](docker-rebuilds.md), check cache behavior and the image smoke test. For [diagnostic logging](logging-diagnostics/README.md), preserve the project's acknowledgment, loss and recovery rules.

## Leave versioned dependency pointers

Link the release or commit the target actually uses. Start from the lockfile, vendored source or build manifest. Check matching headers, bindings and tests for API behavior. For example, [GTSAM 4.2](https://github.com/borglab/gtsam/tree/4.2) may match a locked Python project while a native build selects a fork. Keep local source paths private and say which version details remain unverified.

## Write the agent entry last

Use the project's own instructions to reach essential constraints even without personal globals. For example, route export changes to the spec and focused CLI checks. Link this guide only for documentation work. See [Context File Authoring](context-file-authoring.md) for instruction scope, provider loading and imports.

## Improve an existing project

Follow one reader through the assigned checkout, including pending work. Repair the actual obstacle, such as a missing prerequisite or conflicting retry rules. Update affected callers together. Preserve others' work and useful filenames, IDs, commands and examples.

For a broad redesign, map the selected entries, source reports, commands, records and readers. Leave unrelated projects alone. [Maintain docs with the change](project-maintenance.md#maintain-docs-with-the-change) and verify the reader can still complete the task.

## Projects, repositories, checkouts and workspaces

| Boundary | What to identify |
| --- | --- |
| Project | Continuing purpose, decisions and requirements |
| Repository | Versioned source, instructions and history. A nested repo is independent. |
| Checkout | Assigned branch and actual working files, including uncommitted changes |
| Workspace | Selected sources and record bindings, established explicitly |
| Record owner | Current assignment, decisions, evidence links and continuation |
| Artifact owner | Actual bytes, retention and recovery. A link supplies no backup or deletion authority. |

One repository can serve all these roles. When projects share records across checkouts, verify that the chosen system supports the arrangement. A joint study can name both source revisions and link each project's specs and retained data. Add area pages only where readers face real choices.
