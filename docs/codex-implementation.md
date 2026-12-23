# Design and check a code change

For example, when adding a retry button, trace a timed-out request through the existing writer. If the writer refused a stale update, refresh and reconcile the change. If it committed before the reply was lost, recover the original receipt or use its exact replay contract. Never turn uncertainty into a new write. Verify both paths against isolated data, including the number of effects visible to the caller.

Before adding new code, dependencies, helpers, CLIs, abstractions, or skills, walk the reuse-before-build ladder: skip if unnecessary; reuse an existing repo pattern/tool; use the standard library; use native platform or framework capability; use an existing dependency; prefer a config, flag, or rule change; only then add minimal new code.

When adding a product or operational entrypoint, first find and reuse the existing path for its durable behavior; do not implement a parallel copy in the nearest adapter.

After walking that ladder, when candidate designs otherwise satisfy correctness, safety, authority, proportional-proof, cost, latency, and maintainability constraints, prefer mechanisms whose quality can improve through stronger models, search, learning, evaluation, or compute over accumulating task-specific heuristics. This tie-break does not override domain invariants, deterministic checks, or bounded task-specific logic, and does not license a new evaluator, judge, corpus, runner, dependency, or abstraction.

Trace shared state, retries, queues, caches, migrations and permissions through failure and recovery. For cross-component changes local component correctness is not sufficient. Keep repeated preparation in the owning project command. Optimize for local reasoning and bounded failure. Before adding or changing a mechanism, identify the hidden state, ordering, authority, and failure knowledge future callers would need, plus the credible blast radius. Localize repeated knowledge behind an existing or minimal interface, and apply safeguards in proportion to externally controlled input, irreversibility, and spread. Keep contained local changes simple. After a substantial change, remove unnecessary layers within scope; do not shift hidden rules into every caller or polish an unrelated area. A justified no-change conclusion is valid; there is no reduction quota.

A small diff is not automatically surgical. Reject a change that spreads hidden operational knowledge across callers or enlarges the failure surface without a task-related reason and proportionate safeguards.

For a substantial replacement, check the agreed requirements and plan before relying on the old design. Trace every caller to its owner, including installed defaults and recovery. Remove displaced paths after the last consumer moves. Account for retained dependencies, added cost and complexity. Verify preservation and removal per outcome and on the final combined candidate using the [replacement guide](project-work.md#replace-an-existing-workflow).

Separate requirements from the design used to meet them. Test consequences, not decisions. Each assertion needs a production defect it would catch and an observable behavior it protects. Do not pin changeable values or implementation details unless they are the artifact or contract under test. Use synthetic valid and invalid inputs for parsers and validators; enforce safety and compatibility in production and test that enforcement through observable behavior. After a legitimate change, inspect production enforcement before updating an expectation. When removing a guard, test what the remaining production code still guarantees. Reframe or delete an in-scope test with no protected consequence; propose removal of unrelated tests instead of silently deleting them.

Comments earn their place by explaining why, not what. Delete anything that restates the code, narrates how the change came about, or records investigation history — that belongs in the commit message or project tracking, not the source.

Use a one-line summary plus Args/Returns/Raises in docstrings. Design rationale, alternatives considered, and measurement history do not belong in a docstring.
