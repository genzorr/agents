<a id="agents-for-codex-claude-devin-and-pi"></a>

# Agents

Use the [project guide](docs/project-foundations.md) in any checkout, or install reusable instructions and skills for Codex, Claude, Devin and Pi. The guide works without any installed skills, private records or Workbench.

## Choose a starting point

| Goal | Start here |
| --- | --- |
| Improve a project | [Shelf Report](docs/examples/shelf-report/README.md) shows one small project from first use through failure and recovery. |
| Write agent instructions | [Choose what belongs at each level](docs/context-file-authoring.md#layers). |
| Find an optional workflow | [Browse by task](docs/toolbox.md). |
| Install or update | [Preview the selected provider](docs/installation.md#preview-the-selected-provider). |
| Change this repository | Read [AGENTS.md](AGENTS.md) and run the [checks](docs/development.md#checks). |
| Assess a repository | [Optional gardening](docs/project-gardening.md) proposes repairs for discussion. See also [BB setup](docs/project-gardening-bb.md). |

From the repository root, check the asset catalog with Python 3.9 or newer. This leaves installed homes unchanged.

```sh
python3 scripts/validate_catalog.py
```

## Source ownership

[The catalog](catalog.json) selects the assets this installer manages. Edit their sources here. Shared skills travel as complete units. Provider variants can differ in tools, permissions and invocation. Harness, BB and Session Harvester maintain and install their own runtime assets.

<a id="install"></a>
<a id="update-and-remove"></a>
<a id="skills-and-configuration"></a>

For [updates and removal](docs/installation.md#update-prune-or-remove), preserve modified and foreign files. The [installer contract](docs/skill-installer-contract.md) explains how the ownership ledger protects them.

## Project foundations

To use the guide elsewhere, share its [portable files](docs/project-guide-distribution.md) and [handoff prompt](docs/project-foundations.md#use-this-approach-in-a-repository). Contributors then follow the project's own instructions, specs and commands.

<a id="local-outputs-and-retention"></a>
<a id="diagnosis-and-recovery"></a>

## Development

Use an issue or PR for public work. See [scratch outputs](docs/development.md#local-outputs-and-retention) and [conflict recovery](docs/development.md#diagnosis-and-recovery) before testing an installer change.
