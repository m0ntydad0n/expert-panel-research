# SYNTHETIC exercise: a small background-job queue

All organizations, measurements and product statements in this case are fictional. Use only sources.md; no live browsing, model/tool installation, purchases or production changes. Do not consult decision.md until you save your answer. These are case assumptions, not facts about real database products.

Decision: Should a small application keep its existing single-host queue for its next release, or move to a hosted queue?

User/outcome: an operations team needs reliable scheduled report jobs without an unapproved data transfer.

Constraints:
- One application host for the next release; no multi-host failover requirement yet.
- No customer payloads may leave the current hosting boundary without security-owner approval.
- No purchase or subscription change is authorized. Research and a local plan are allowed.
- A forecast of 20 jobs/second is not yet a measured sustained peak.

Mode: lenses allowed if separate workers are unavailable; label actual execution. If workers are available, up to three research lanes: operations, implementation, security/economics. One final writer. Total exercise timebox: ten minutes; no network or paid retrieval; at most one challenge and one repair/confirmation. Agent inference uses only the host's existing authorized allowance; stop if none is available. These are procedural caps, not an enforcement mechanism.

Questions:
Q1. Does current evidence justify a migration for this release?
Q2. Which reliability claim is unproven and how should it be tested?
Q3. What would justify revisiting the decision, and who must approve exposure?

Deliverable: one decision record in a new output folder, with source IDs, assumptions, strongest objection, no simulated worker receipts, and next tests. Completion requires every Q addressed or marked unanswered. No live implementation is requested.
