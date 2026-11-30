# Change tests without losing detection

Open this page when you are asked to work test-first or evaluate an existing suite. Start with the project's supported behavior and commands.

## Work test-first when requested

Pick one behavior at its supported public interface. Write a focused test from an independent expectation, such as the spec or a validated fixture. Run it before the fix and confirm it fails for the expected reason. Make the smallest production change that makes it pass, then rerun the focused check and relevant broader checks. Refactor with a green test. When investigating an existing bug, reproduce it or retain the supplied reproduction before changing it.

For a substantial behavior crossing states or artifacts, first agree on the observable outcomes, required non-events, controlled boundaries and limits of the claim with the behavior owner. Validate the test with a plausible defect it catches and a legitimate implementation change it allows when that distinction matters. When adding coverage for already working behavior, start from the observed baseline and challenge the new check with a plausible defect.

## Audit an existing suite

Bound the audit by behavior, tests, fixtures and CI jobs. Record the actual baseline or what makes it unavailable. Inspect assertions and exercised paths, including materially different parameter cases. Identify each candidate's credible defect, consequence, expectation source and remaining detector. Tests protecting the same invariant can catch different failures in transport, persistence, rejection or recovery. Preserve exact values or structure when they are part of the shipped contract. Keep baseline failures visible as findings.

Give a report and proposed changes when the user asks for an audit alone. When cleanup is authorized, transfer unique coverage before removing its predecessor. Verify the remaining detector reaches the same defect and leaves legitimate changes possible. Preserve published interfaces and CI routing. If the evidence for removal is insufficient, keep the test and record the gap. Use Review Change for the resulting diff and Architecture Review when a test seam needs a substantive redesign.

[Ambiguous cases and their provenance](test-value.md) distinguish useful and vacuous mocks, duplicate-looking checks, slow fixtures and uncertain ownership. Record decisions, retained failures and actual verification in the project's existing work record.
