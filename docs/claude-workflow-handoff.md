# Hand a coordinated task to Claude Code

Use this route when the operator wants a Claude Code dynamic workflow and the work needs separate contexts for coverage, verification or independent alternatives. Keep a small task or a source bundle you can cover reliably in the current session. If the current host can coordinate the work and the operator has authorized delegation, its own orchestration may be sufficient.

When preparing the handoff from Codex or Pi, leave the work description and the copyable prompt for a Claude Code session. Use the existing durable task, or a `WORKFLOW.md` at a location the receiving session can read if the work needs a new reference. Record the requested result, exact input locations and revisions, what each lane may read or change, coverage and verification, and who receives the result. Preserve the owner's approval, privacy, compatibility and experiment boundaries. Name a supplied, verified workflow script if one should be reused.

For example, a three-repository source review might need a separate read-only pass for each owner and one synthesis. The task should name the three pinned checkouts, list the expected coverage and state whether the receiver can start those lanes. A missing checkout should remain a gap in the synthesis.

Copy this prompt into a Claude Code session with the relevant checkout and authorization.

```text
Read <task or WORKFLOW.md path> in the selected checkout first. Use its sources,
revisions, permissions, and acceptance conditions. Reuse <verified workflow name
or path> if the task names one. Otherwise use /prepare-dynamic-workflow and
the native Workflow tool if this work warrants separate contexts and delegation
is authorized. Keep the assigned scope read-only unless the task authorizes
changes. Return one result with per-source coverage, evidence, missing inputs,
and the next owner. If the Workflow tool is unavailable, report that limit and
continue any direct work covered by the assignment.
```

Preparation and delivery authority stay with the current assignment. The receiving Claude Code session owns actual execution and uses its native tool description for the script and runtime contract.
