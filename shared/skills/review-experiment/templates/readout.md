# Experiment Readout

<!-- readout_template_version: 1 -->
<!-- protocol_readout_contract_version: 1 -->
<!-- Use at the project's retained scientific record location when it uses this portable format. If Harness owns the canonical Readout, use its writer. For a later one-way import/freeze, follow docs/experiment-protocol-readout-contract.md §4. Preserve the imported source as history and make corrections through the Harness writer. -->

- protocol: <!-- the frozen Protocol's `protocol` id, copied verbatim -->
- protocol_sha256: <!-- the frozen Protocol's `protocol_sha256`, copied verbatim, never re-derived -->
- status: <!-- active | retracted -->
- replaces: <!-- optional: id of the predecessor Readout this corrects. Successor-only — never set this on a predecessor. -->
- date: <!-- ISO 8601 -->
- source_artifact: <!-- Leave blank in this source file. On import, Harness records the supplied source path in the canonical Readout. -->
- source_sha256: <!-- Leave blank in this source file. On import, hash these unchanged bytes and supply the digest with the source path for the canonical Readout. -->

## runs

<!-- The closed run_set entries (or a subset of them) this Readout reviews. Every entry must
     already be a member of the reviewed Protocol's frozen `run_set` — never an appended or
     expanded set. Amending the run set requires a Protocol successor from design-experiment,
     never an edit here. -->

-

## execution

<!-- valid | invalid | partial. Did the run(s) execute as the Protocol specified? Independent
     of whether the scientific claim in `gates` held — a valid execution can still fail its
     gates, and an invalid execution cannot support any interpretation regardless of the numbers. -->

## observations

<!-- Measured facts against the Protocol's `metrics`, with artifact references (paths the
     Protocol's `commands` already produced). Report what was measured, not what it means. -->

## interpretation

<!-- The weakest non-vacuous conclusion supported by all relevant observations and counterevidence against the Protocol's `gates` and `baseline_ref`; do not choose it for the decision it might enable. -->

## scope_and_caveats

<!-- Limits of what this Readout's result generalizes to: supported versus incidental conditions, alternatives, explicit non-claims, sample size, environment, confounds, and anything a later reader must not over-extend. -->

## reuse_do_not_repeat

<!-- What future work should reuse from this run, and what it must not repeat (a known dead
     end, an invalid setup, a wasted variant). -->

## area_brief_disposition

<!-- no-change | update-area-brief | retract-area-brief. Use no-change when no Area Brief applies. Any actual change follows the owner's explicit update path. -->

## adoption_disposition

<!-- no-adoption | consider-adr | update-adr.
     - update-adr requires naming the `adr` id it updates (below).
     - no-adoption forbids naming an adr.
     - consider-adr may optionally name a candidate adr without committing to it.
     Actual adoption requires the project's decision owner (an ADR in Harness). -->

- adr: <!-- ADR id; required iff adoption_disposition is update-adr, forbidden iff no-adoption -->

<!--
Direct provenance, no duplication: the protocol/protocol_sha256 pair above is this Readout's
only link to the frozen Protocol document, and is also the provenance link to that Protocol's
own baseline_ref, commands, and artifacts fields — they live inside the one document that pair
identifies. Open the Protocol and its baseline-manifest directly rather than copying their
content here.
-->
