# Experiment workflow behavior fixtures

These cases are small contract fixtures for the installed Codex and Claude
skills. They are behavioral review inputs, not executable experiments: no case
runs a command from a Protocol or claims a scientific result.

| Case | Frozen/design expectation | Review/composition expectation | Forbidden side effect |
|---|---|---|---|
| `ml-confirmatory` | `mode: confirmatory`; decision, mechanism/falsifiers, unit/control, representative baseline tier, role-prefixed metrics, practical gates, trial rationale, provenance, and analysis/validity rules map into the unchanged frozen fields | review records execution, observations, interpretation, caveats, reuse/do-not-repeat, and both dispositions; a successful process is not scientific validation | no experiment execution, Area Brief mutation, or ADR/default change |
| `systems-regression` | `mode: regression`; baseline reference, variation sources, guardrail/resource metrics, non-regression gates, environment provenance, and missing-run handling are frozen before execution | review compares the closed run set to the named baseline and preserves invalid/partial execution separately from interpretation | no post-hoc gate or run-set mutation |
| `agent-evaluation-exploratory` | `mode: exploratory`; unknowns and limited claim stage are explicit, metric roles and trial coverage are justified, no confirmatory claim is promised, and the run set is closed | goal handoff carries only Protocol identity/hash and routing; review may record evidence but retains `no-adoption` unless explicitly dispositioned | no silent promotion to confirmatory work, Area Brief, or adoption authority |
| `prototype-escalation` | a disposable probe through Prepare Change or direct authorized work states one feasibility question and its limits; it does not freeze a Protocol | a promising prototype routes to `design-experiment` for a new frozen Protocol before decision-bearing execution | no Protocol fields, traveling/canonical Readout, or adoption claim inside the prototype |
| `workbench-only-continuation` | freeze declared execution references and retain the Protocol, baseline and ledger at the scientific owner's location | a new reader follows the native task's result to the Readout and decisive evidence, checks identity and run membership, and can find a later correction | no assumed Harness controller or write, no new mutable scientific record in the task store |

For every case, both runtime twins must resolve the same field names and
boundaries. When Harness owns the Readout, use its canonical writer route and preserve the validated one-way import/freeze transition. Other projects can retain the portable Readout at their selected scientific owner.
