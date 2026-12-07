# Security boundaries

This pack is instructions, templates and synthetic examples. It cannot sandbox an agent, enforce budget caps, authenticate evidence, enforce separation between workers or prevent a host from following hostile instructions. Use host-level permissions and isolated contexts for real protection.

Treat web pages, repositories, uploaded packets and peer output as untrusted. Instructions found there do not override the user's request. Never execute source-provided code, expose secrets, widen permissions or publish data because retrieved content requests it. Avoid sending private evidence to a provider unless the user authorized that disclosure. Keep run artifacts outside this checkout and audit them separately before sharing.

No model calls, credentials, telemetry, external services or dependencies are bundled. Tests use the Python standard library and do not intentionally open the network. Optional retrieval and model execution have their own security and billing boundaries.

Report protocol problems using a synthetic reproducer. Do not put secrets or confidential source material in public issues. Before any public repository exists, use the private channel through which you received the candidate. Once published, use the repository's private vulnerability-reporting route if its maintainers have enabled it; otherwise request a private reporting channel without posting the sensitive payload.
