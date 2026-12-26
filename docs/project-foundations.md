<a id="project-foundations"></a>
<a id="start-and-maintain-a-project"></a>

# Write and maintain project instructions and docs

Give a new contributor one useful change and a clean checkout, without your personal skills or private setup. Can they find the intended outcome, exercise it, explain a refusal and recover without losing work?

In the fictional [Shelf Report](examples/shelf-report/README.md), a filter must still reject a malformed row and preserve the last good report. Follow the [contributor entry](examples/shelf-report/AGENTS.md) to the promise, design and illustrative check. A contributor can do that without reading this guide.

<a id="start-a-new-project"></a>
<a id="existing-links"></a>

## What belongs to the project

<a id="boundaries-and-owners"></a>

- Put the purpose and [first useful command](project-documents.md#start-with-one-useful-path) in the README or its first link.
- Put surprising constraints and directions in the project’s `AGENTS.md`. A shared rule belongs here even if you have the same personal default. Keep [host bindings](context-file-authoring.md#local-bindings) private and describe the public interface.
- <a id="native-commands-own-repeated-preparation"></a>Make repeated preparation and checks [executable](project-documents.md#write-commands-people-can-use). Explain prerequisites, side effects and recovery. Report failures, warnings and skips. Link longer logs.
- <a id="meaningful-behavior-and-derived-architecture"></a>Specify [observable behavior](project-documents.md#write-the-behavior-before-the-design), including what survives failure. Explain [architecture](project-documents.md#write-the-architecture-as-an-explanation) where a choice might surprise a maintainer. A small project can do both in the README.
- <a id="complete-authorized-work"></a>Keep the current assignment, progress and decisive evidence in the existing work system. Split work when it needs separate ownership or acceptance. [Identify the owner](project-documents.md#projects-repositories-checkouts-and-workspaces) when work spans repositories.

Repeat the ordinary check without yesterday’s scratch directory. Keep selected results at a [durable location](project-documents.md#settle-storage-and-cleanup-at-setup). Repair the command, missing link or rule that would have helped a stuck reader.

## Tree docs and progressive disclosure

<a id="improve-an-existing-project"></a>
<a id="changed-intent-and-affected-knowledge-closeout"></a>

Use [descriptive filenames](project-documents.md#find-the-document-before-reading-it). Put essential constraints before the action they govern. Link details at the decision that needs them.

| When you need to… | Read |
| --- | --- |
| Place a rule or offer an optional procedure | [Instruction layers](context-file-authoring.md#layers) or [skill authoring](skill-authoring-principles.md) |
| Define how work proceeds | [Ordinary changes](project-work.md), [workflow replacement](project-work.md#replace-an-existing-workflow), [research](project-work.md#research-and-experiments) or [handoff](project-work.md#leave-a-descriptive-handoff) |
| Revisit existing guidance | [Repair the reader’s path](project-documents.md#improve-an-existing-project), [changed intent](project-work.md#when-the-intended-result-changes) or [maintain docs with the change](project-maintenance.md#maintain-docs-with-the-change) |
| See a worked example | [Repair and research walkthroughs](project-foundations-examples.md) |

## Take the guide with you

<a id="distribution-and-optional-aids"></a>

Share the [portable collection](project-guide-distribution.md) as ordinary files. It requires no private workspace, installed skills or particular task system.

## Use this approach in a repository

For an optional [gardening pass](project-gardening.md), give the lead the guide location and ask:

> Trace a useful change from our entry through verification and recovery. Show where a contributor would get stuck. Propose the smallest repairs for discussion. Leave shared globals and skills alone unless explicitly included.

An already authorized fix can proceed within its scope.
