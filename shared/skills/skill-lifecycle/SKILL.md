---
name: skill-lifecycle
description: "Audit repo-managed skills and instruction assets for overlap, staleness, portability, or bloat and propose lifecycle decisions. Use when the user requests a lifecycle assessment of named skills or a toolbox inventory. Proposal-only: it never edits, merges, deprecates, or removes an asset."
---

# Skill Lifecycle

Use this method for a requested lifecycle audit. For a specific instruction correction without a lifecycle decision, inspect its actual reader and owning mechanism through the project's ordinary authoring route. It produces evidence-backed proposals; it never mutates assets, creates tasks, installs skills, or treats a worker's audit as an implementation verdict.

1. Identify the repository that physically owns each asset before assessing it. Apply the generic policy and audit method in `docs/skill-lifecycle-policy.md`; open `docs/skill-authoring-principles.md` when judging authoring shape or composition roles. When a finding turns finite observations into reusable behavior, also open `docs/claim-discipline.md` and keep the proposed scope bounded by tested conditions, alternatives, counterevidence, and explicit non-claims. Done when every finding has the correct ownership and authority.
2. For Harness-owned `harness-*` assets, treat the Harness lifecycle policy as the project-specific overlay. Do not extend that overlay to generic assets or move physical ownership across repositories.
3. When intake includes a session-harvester context-maintenance candidate, use the policy's version-bound evidence route before assessing it. Treat the candidate as evidence, not a verdict; recheck physical ownership, declared-content coverage, and the current digest through the session-harvester-owned materializer. Record `insufficient_evidence` and do not authorize an asset change when required recheck inputs are unavailable or the digest changed.
4. Compare responsibilities by description and body, collect cited signals, and choose exactly one lifecycle category per finding. Default thin evidence to `keep + watch`; do not promote one-provider, one-project, or one-implementation evidence into a provider-independent, global, or family-wide rule; require operator approval for merge, deprecate, or remove proposals.
5. Return the proposal format from `docs/skill-lifecycle-policy.md`. Done when each proposed change names its evidence, bounded action, content owner where relevant, and any required approval.

Do not add telemetry, daemons, schedulers, MCP/UI systems, or Harness CLI/core changes through this audit. Installation verification belongs to the accepted implementation and uses scratch homes only.
