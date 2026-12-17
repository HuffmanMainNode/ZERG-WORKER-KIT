# Skill Design Rules

A worker skill MUST have one primary responsibility and bounded outputs. Skills SHOULD be composable and provider-neutral. Skills MUST identify forbidden actions and escalation conditions. A skill MUST NOT imply capabilities that its runtime does not expose.

The independent reviewer role should not modify the implementation under review. It evaluates the task contract, patch, tests, and evidence, and reports findings with exact references. Missing evidence produces NOT_ASSESSED, not approval.