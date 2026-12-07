# Expert Panel Research

A reusable research and planning protocol for AI agents: investigate separately, challenge what matters, and make one evidence-backed recommendation without hiding disagreement.

This is a **skill and template pack**, not an agent runtime. It launches no models, enforces no sandbox or spend cap, and grants no execution permission. You bring an agent and an authorized research tool, or use a supplied evidence packet offline. Its effectiveness compared with a strong single researcher is not yet established.

## Use it with your AI agent

Download or copy this folder, then tell your agent:

> Read `skills/expert-panel-research/SKILL.md` and its templates. Run an expert panel on my question and return a decision record. Choose the lightest useful mode. Tell me which workers and tools you actually have; do not simulate independent review. Use only the evidence and budget I authorize. Do not install, purchase, publish or change live systems.

For a no-network walkthrough, add:

> For a blind walkthrough, have the host supply only the skill/templates, `examples/offline-queue/brief.md` and `examples/offline-queue/sources.md` to a fresh context without checkout access. Withhold the example decision until I save my own. If that isolation is unavailable, disclose that this is an honor-system exercise, not a blind trial. This is synthetic exercise data. If separate workers are unavailable, disclose that and use single-model lenses only if allowed by the brief. Save the decision record in a new output folder outside this checkout.

No package installation or API key is required to read the pack. Running an agent may use your provider quota or incur charges under your own setup. Agents with a skill directory can copy the entire `skills/expert-panel-research/` folder into a supported, user-chosen location after authorization; do not overwrite an existing skill. Manual reading is the portable interface. No universal installer or agent compatibility matrix is claimed.

Start with the [agent guide](docs/agent-guide.md), [method](skills/expert-panel-research/SKILL.md), or [synthetic worked example](examples/offline-queue/decision.md).

## Three modes

- **Lenses:** one model, several risk-focused perspectives. Not independent review.
- **Research panel:** two or three separately scoped research workers, then one synthesis owner. Separate collection is not necessarily separate complete plans.
- **Counterplan:** save initial positions before exposing competing proposals, then use bounded challenge for a consequential disputed decision.

Different model families still share training and biases. Procedural separation is not an enforced security boundary. When a required mode is unavailable, stop and report the limitation rather than quietly downgrading.

## What ships

- A question-led protocol, reusable presets and three working templates.
- An optional [Research Gateway integration](skills/expert-panel-research/references/research-gateway.md); the core method has no Gateway dependency.
- A fully fictional offline case, with source passages and an illustrative decision.
- [Adversarial scenarios](tests/adversarial-scenarios.md) for testing agent adherence and an [evaluation plan](skills/expert-panel-research/references/evaluation.md) for measuring whether the panel helps.
- Stdlib distribution checks. From the repository root, using Python 3.9 or newer:

```sh
python3 -m unittest discover -s tests -v
```

These tests check packaging, links and example structure. They do not run a panel, validate factual support, certify agent safety or demonstrate better reasoning. CI configuration is not a claim that hosted CI has run.

## Why these choices

The method draws on STORM's question-driven investigation, LLM Council's independent first passes, BMAD's reusable perspectives and IDEA's structured judgment sequence. It does not copy their runtimes or promise their results. Read [provenance and evidence limits](NOTICE.md).

## Status and license

Version 0.1.0 release candidate. MIT: see [LICENSE](LICENSE). No release is implied by this checkout. See [release gates](docs/releasing.md), [security boundaries](SECURITY.md), and [contributing](CONTRIBUTING.md).
