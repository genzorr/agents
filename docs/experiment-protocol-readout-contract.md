# Portable Protocol/Readout Contract

Contract version: **1** (`protocol_readout_contract_version: 1`)

A durable, repo-neutral contract for the portable experimental artifacts
`repos/agents` ships (Protocol, traveling Readout, baseline manifest,
experiment ledger) and how they hand off into a Harness-tracked project. It
defines the shared shape and authority split; it does not implement
`design-experiment`/`review-experiment` or the Harness Runs controller.
T-7 through T-10 (this repo, slice S-3) and Harness T-126 through T-130
(slice S-33) build against this contract instead of inventing per-repo
templates or a second scientific authority.

This contract follows the accepted product decision `20260720-readout-area-brief-rd-prd`: the durable chain is `Protocol → execution/artifacts → Readout → Area Brief impact decision → optional ADR`, and it is not renegotiated here. The original handoff is historical provenance, not an installed read dependency; implementation provenance remains in the task and slice references below.

<a id="1-ownership-agents-versus-harness"></a>

## 1. Choose the scientific record owner

- **Agents** owns the portable format, templates and skills. They work without a task tool.
- **The project** names the owner and retained location for its Protocol, baseline manifest, ledger, Readout and corrections. In a Workbench-only project, keep those artifacts at the project's designated source or evidence location. If the project has no established Readout format, use the fields in §3 or the [optional Readout template](https://github.com/genzorr/agents/blob/main/shared/skills/review-experiment/templates/readout.md), also shipped with Review Experiment. Preserve the issued Readout and link a material correction to its predecessor.
- **Task tracking** can reference the scientific records. For example, append a Workbench task result with the outcome, basis, limits and links to the Protocol and Readout at their actual owner. Point readers to a later correction from the existing task or scientific index, preserving the original result. Workbench supplies the task and result operations. The project still owns scientific review and adoption.
- **Harness**, when selected as the scientific record owner, supplies the canonical Readout and Area Brief schemas, storage, retrieval and optional Runs review adapter. Changing task trackers leaves existing Harness-owned scientific records at their selected owner until a deliberate migration.

## 2. Frozen Protocol identity

- A Protocol is created once by `design-experiment` and then frozen: its
  `protocol` (stable identifier) and `protocol_sha256` (content hash of the
  frozen fields) never change after freezing.
- `protocol_sha256` covers the question, baseline reference, units, metrics,
  gates, commands, artifacts, abort conditions, deviation policy, and mode
  (`exploratory` | `confirmatory` | `regression`).
- A frozen Protocol has **exactly one identity**. Any content change requires
  a new `protocol`; there is no in-place mutation of a frozen Protocol.
- A **coherent series** is the closed, Protocol-declared run set. Give each planned execution a stable reference before freeze, such as `baseline-1` or `candidate-1`. Record what actually ran against those references in the ledger. A reference can identify an execution without a Harness Run or a dedicated run directory. The finite list freezes with the Protocol. Adding a run requires a successor Protocol.

### Compute the Protocol digest

Use the chosen values in this exact order. The canonical JSON has UTF-8 text and no extra whitespace. Compute the digest before filling the template and recompute it when reviewing a result.

```
python3 - <<'PY'
import hashlib, json

fields = {
    "mode": "<mode>",
    "question": "<question>",
    "baseline_ref": "<baseline_ref>",
    "units": ["<unit>", "..."],
    "metrics": ["<metric>", "..."],
    "gates": ["<gate>", "..."],
    "commands": ["<command>", "..."],
    "artifacts": ["<artifact>", "..."],
    "abort_conditions": ["<condition>", "..."],
    "deviation_policy": "<deviation_policy>",
}
canonical = json.dumps(fields, ensure_ascii=False, separators=(",", ":"))
print(hashlib.sha256(canonical.encode("utf-8")).hexdigest())
PY
```

The digest excludes `protocol`, `run_set`, and `created_at`. The closed list and creation time still belong to the frozen Protocol. When reviewing a series, check the exact run list as well as the digest.

## 3. Flat portable fields

Both the Protocol and the traveling Readout are **flat** artifacts: field
values are scalars, strings, or flat lists — no nested graphs, no
cross-artifact object references beyond the identity/hash pairs below. This
keeps them installable, diffable, and readable without a schema-aware tool.

Protocol (frozen): `protocol`, `protocol_sha256`, `mode`, `question`,
`baseline_ref`, `units`, `metrics`, `gates`, `commands`, `artifacts`,
`abort_conditions`, `deviation_policy`, `run_set` (closed list), `created_at`.

Portable Readout (also the traveling form for possible Harness import): `protocol`,
`protocol_sha256`, `runs` (the declared executions reviewed), `execution`, `observations`,
`interpretation`, `scope_and_caveats`, `reuse_do_not_repeat`,
`area_brief_disposition` (`no-change` | `update-area-brief` |
`retract-area-brief`), `adoption_disposition` (`no-adoption` |
`consider-adr` | `update-adr`), `adr`, `source_artifact`, `source_sha256`,
`status`, `replaces` (optional predecessor id), and `date`. These names map
directly to the canonical Harness Readout fields; no second field vocabulary
is invented for the traveling form.

`update-adr` requires `adr` to identify the existing decision it would update. `consider-adr` may name an `adr` and `no-adoption` leaves it blank.

Verify run membership separately from the digest. A Readout covering only part of the declared set reports its coverage and missing or invalid runs under the Protocol's deviation policy. A Harness Runs packet must use the complete set in declared order.

## 4. Direct write versus one-way import/freeze

This section and §§5–7 describe the Harness adapter. For other projects, use the retained Readout route in §1.

- **When Harness owns the Readout**, `review-experiment` writes or validates the
  canonical project Readout **directly** at Harness's deterministic path.
  There is no intermediate traveling file to import in this path.
- **If an external traveling Readout artifact is used** (e.g. authored
  outside a Harness-tracked checkout), its only permitted transition into
  Harness is a **one-way validated import/freeze**:
  1. Verify the Readout against the frozen Protocol identity, its declared runs and the Readout schema. Compute the digest of the unchanged external source bytes.
  2. Pass the external path and digest as paired `source_artifact`/`source_sha256` for the canonical Harness Readout. The external source does not carry its own digest.
  3. After successful import, keep the external source read-only as historical evidence.
- After import, the canonical Readout is the only mutable scientific record.
  The frozen external source is never re-imported, and Harness never
  maintains two independently-editable Readouts for the same Protocol
  identity.

### Use the canonical Harness writer

Use the owning checkout's supported Harness command when it is available and the write is authorized. If Harness owns the Readout and the command or authority is missing, report what is needed for the canonical write. Working notes remain provisional.

Verify the frozen Protocol's digest and covered runs before calling the writer. For a traveling import, verify the external bytes and supply the paired path and digest. The standalone writer processes supplied values and checks them against existing Readouts. The Runs controller separately checks its packet against the frozen Protocol.

The first standalone canonical write for a Protocol ID fixes its Readout's run membership, including when it covers a subset. A later write or replacement for that ID must use the same membership. If pending executions may change the intended coverage, keep the partial review provisional until the coverage is settled.

- First Readout for this Protocol identity: `harness add-readout <area> <title> --date <date> --protocol <protocol> --protocol-sha256 <protocol_sha256> --run <run> [--run <run> ...] --execution <execution> --area-brief-disposition <area_brief_disposition> --adoption-disposition <adoption_disposition> [--adr <adr>] [--source-artifact <path> --source-sha256 <hash>] --observations <file-or-> --interpretation <file-or-> --scope-and-caveats <file-or-> --reuse <file-or->`. `harness` itself resolves zero/one/multiple current leaves and exact-repeat no-op/mismatch rejection — do not reimplement that logic here, and do not hand-edit a Harness Readout file directly.
- Material correction to an existing canonical Readout: `harness replace-readout <old_readout_id> <title> --date <date> --protocol <protocol> --protocol-sha256 <protocol_sha256> --run <run> [...] --execution <execution> --area-brief-disposition <area_brief_disposition> --adoption-disposition <adoption_disposition> [--adr <adr>] --observations ... --interpretation ... --scope-and-caveats ... --reuse ...`. This is a successor, never a re-import — never pass `--source-artifact`/`--source-sha256` here even if the predecessor had them.
- Retracting a canonical Readout (visible, not deleted): `harness retract-readout <readout_id> --date <date> --reason <reason>`.
- `area` (the Harness Evidence-area slug) and `title` are Harness-write-time arguments, not portable Readout fields — use the area identified by the project or ask the responsible person which existing Area Brief it belongs to rather than inventing a new area.
- Harness's canonical Readout also carries one free-text `--disposition` slot (a rationale for the two disposition enums) beyond this contract's field list. When writing directly into Harness, obtain that rationale from the decision owner and pass it via `--disposition`; this is a known Harness-side field the portable contract does not yet name — flag it, do not silently invent a matching portable field.
- Use the id and path returned by Harness (`Created/Reused readout` and `Path`) as the canonical reference. Report those returned values verbatim; do not derive or substitute a title-based path.
- When reviewing a Harness Runs experiment packet, use that packet's `readout_date` for `--date` and its complete `runs` list for the repeated `--run` arguments. Normalize Harness's returned `Path` to the repository-relative form if it prints an absolute path, then require the returned id/path to exactly match the packet's `readout_destination`; stop on a mismatch rather than merely reporting it. Standalone non-Runs review continues to use its own supplied date/runs and has no packet destination to compare.

## 5. Deterministic current-leaf resolution

Given a Protocol identity (`protocol` + `protocol_sha256`) and its closed
run set, resolving "the current Readout" must be deterministic:

- **Zero current leaves** — no canonical Readout exists yet for this
  Protocol identity: direct-write or import/freeze proceeds to create the
  first one.
- **One current leaf** — exactly one canonical Readout with no successor exists. An exact repeat reuses it. A material correction uses the successor command (§7).
- **Multiple current leaves** — more than one Readout claims to be the
  current (un-superseded) node for the same Protocol identity: this is a
  contract violation, not an ambiguity to silently resolve. The operation
  fails and requires explicit disambiguation (a missing `replaces` link,
  or two independent corrections, must be fixed before continuing).

## 6. Exact-repeat no-op

If `review-experiment` (direct-write or import) is invoked again with the
same `protocol`/`protocol_sha256`, the same closed `runs`, and content
that hashes identically to the current leaf, the operation is a **no-op**:
it resolves to the existing canonical Readout and creates no new version,
no successor, and no duplicate import record.

## 7. Mismatch rejection and corrections

- **Mismatch rejection**: stop if the digest differs from the frozen Protocol, a run is outside the frozen set, or the supplied runs differ from the intended coverage. For an import, stop if the external bytes differ from the supplied source digest. The Harness writer rejects an existing Protocol ID with a different digest or run membership and rejects mismatched reimports.
- **Corrections create a successor, never a re-import**: a material
  reinterpretation of a canonical Readout creates a new Readout with a
  `replaces` reference to the predecessor's id (a dated correction).
  Clerical/provenance-only edits may still happen in place with ordinary Git
  history. A correction never re-runs the import/freeze path — the frozen
  external source (if any) stays frozen; the successor is authored directly
  in Harness.
- **One-way successor-only replacement, immutable predecessor**: only the
  successor carries `replaces`, pointing to the predecessor; the predecessor
  never carries a back-reference. A predecessor can have at most one
  successor, and the link is never retargeted or reversed.
  The predecessor remains immutable and retrievable as history — it is
  superseded, never deleted or rewritten — which is what keeps current-leaf
  resolution in §5 deterministic.

## 8. What process success cannot do

Successfully running `design-experiment`, `review-experiment`, a Harness Run,
or the import/freeze transition is **process success only**. On its own it:

- cannot validate the scientific content of a Readout (execution succeeding
  is not the same claim as the interpretation being correct);
- cannot mutate the singleton Area Brief for an area — an Area Brief changes
  only through its own explicit update, driven by a Readout's
  `area_brief_disposition`, never as a side effect of process completion;
  and
- cannot authorize adoption or a default change. The project's decision owner does that through its existing decision process (an ADR in Harness).

## 9. Boundaries this contract preserves

- **`goal-prompt`** may carry a frozen Protocol's `protocol`/
  `protocol_sha256` and the routing/stop gates for a decision-bearing
  handoff. It restates identity and routing only — it never regenerates or
  duplicates the Protocol's scientific commitments (question, metrics,
  gates, etc.).
- **A disposable prototype** is feasibility-only. It never produces a confirmatory
  claim, never writes a Readout, and never touches Area Brief or adoption
  authority; escalation to real experiment work routes through
  `design-experiment`.
- **The experiment ledger** is execution/accounting state (what ran, when,
  against which Protocol) — it is never an Evidence ledger, a current-
  knowledge store, or a substitute for the Readout.
- **Legacy `E-*` Evidence lookup** remains historical/searchable only. This
  contract does not restore it to current authority, and nothing here
  triggers new Evidence promotion.
- **In Harness, ADR adoption/default authority** is exclusive: only an ADR record
  authorizes adoption or a default change; no other artifact in this
  contract (Protocol, Readout, ledger, task Outcome) may do so.

## 10. Field-ownership matrix

| Field / responsibility | Owner |
|---|---|
| Protocol identity, content, freeze | `design-experiment` (Agents) |
| Frozen Protocol reference + routing/stop gates in a handoff | `goal-prompt` (Agents), reference-only |
| Feasibility exploration, no scientific claim | Prepare Change where installed, or a directly authorized disposable probe |
| Execution/accounting of what ran | experiment ledger (Agents) |
| `packet_disposition`, `process_disposition`, immutable digests, Protocol/Readout references | Harness Run review |
| `execution`, `observations`, `interpretation`, `scope_and_caveats`, `reuse_do_not_repeat`, `area_brief_disposition`, `adoption_disposition` | Readout at the project's selected scientific owner |
| Current interpretation for an area | Project's maintained interpretation (Area Brief in Harness, updated only via a Readout's `area_brief_disposition`) |
| Historical-only lookup | legacy `E-*` Evidence (Harness) |
| Delivery/accounting link to the Readout | Existing task result or Harness task Outcome |
| Adoption / default decision | Project's existing decision owner and decision record (ADR in Harness) |

## References

- Product decision: `20260720-readout-area-brief-rd-prd`, reflected in this contract's durable chain and authority split.
- This repo: slice `S-3`, tasks `T-7`–`T-11`
- Harness: slice `S-33`, task `T-130` (contract-alignment counterpart to this document), and tasks `T-126`–`T-128`
