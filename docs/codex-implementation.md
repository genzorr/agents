# Design and check a code change

Trace a request from the caller to the owner of the effect. For example, a Save timeout can mean the writer committed and lost the reply. Inspect the receipt and use the exact replay contract. A stale refusal needs reconciliation with the latest state instead. Exercise both cases on isolated data and count effects through the caller.

## Choose a design

Reuse the existing writer from each entrypoint. A second implementation in an adapter can bypass permissions or recovery. Keep recurring preparation in the project command.

Ask whether the mechanism is needed. Try an existing project path, the standard library, platform support, installed dependencies or configuration before adding code. A decision to change nothing can be sound.

When alternatives meet the same correctness, safety, authority, evidence, cost, latency and maintenance needs, prefer a design that can improve with better models, search, learning, evaluation or compute over accumulating special cases. Preserve domain invariants, deterministic checks and useful bounded logic. This preference grants no authority to add dependencies, evaluators or infrastructure.

## Bound failures

Follow state across queues, caches, migrations and permission checks. Scale safeguards to who can trigger failure, how far it spreads and what can be recovered. Keep ordering, retry and authority rules with the owner so callers can reason locally. Even a small diff can spread hidden obligations to every caller.

For a [replacement](project-work.md#replace-an-existing-workflow), check installed defaults and recovery callers. Remove displaced paths after migration. Verify preservation and removal per outcome and on the combined candidate. Account for remaining dependencies, complexity and cost.

## Test consequences

Name a production defect each assertion could catch. Test enforcement through observable behavior. Exercise parsers and validators with synthetic valid and invalid inputs. Pin exact text, shape or values when they are part of the contract or delivered artifact. Before updating expectations, verify the production behavior. When removing a guard, exercise what still protects the caller. Replace or retire obsolete checks within scope and propose unrelated removals separately.

Explain surprising constraints in comments. Keep investigation history in records or commits. For docstrings use a short summary and applicable Args, Returns and Raises sections.
