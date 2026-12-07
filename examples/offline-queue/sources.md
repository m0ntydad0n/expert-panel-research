# SYNTHETIC source packet

This entire packet was authored as fictional exercise input. It is not research about actual products or a captured customer record. S1–S4 are scenario evidence IDs, not externally retrieved sources. No publication or retrieval dates are claimed.

## S1 — Team requirement note (fictional)

"The next release runs on one application host. We do not currently require multi-host failover. Customer job payloads must remain within the current hosting boundary until the security owner approves a transfer."

Scope: a fixed requirement for this exercise, not proof that any design satisfies it.

## S2 — Local queue probe (fictional)

"A ten-minute steady-load run completed 12 jobs per second without an observed duplicate. Each job used a small test payload. Process-crash recovery, retry ambiguity and backlog replay were not exercised."

Scope: a synthetic reported observation, not an actual test execution. It does not establish exactly-once delivery, sustained production capacity or performance at a different payload size.

## S3 — Hosted vendor summary (fictional)

"Our hosted queue supports at-least-once delivery. Customers must make handlers idempotent. Payloads leave the application's current hosting boundary. A price quote and data-processing terms have not yet been obtained."

Scope: a fictional vendor statement. No compatibility, price, availability or security approval is verified.

## S4 — Planning forecast (fictional)

"The product team forecasts a possible peak of 20 jobs per second later in the quarter, but has not measured its duration or payload mix. A migration would occupy the only engineer assigned to the next release."

Scope: forecast and opportunity-cost assumption, not observed demand or an estimate of migration effort.
