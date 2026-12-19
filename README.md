# joint-context-harness

[![Tests](https://github.com/miladmo/joint-context-harness/actions/workflows/ci.yml/badge.svg)](https://github.com/miladmo/joint-context-harness/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.11 to 3.13](https://img.shields.io/badge/python-3.11%20to%203.13-blue.svg)](pyproject.toml)

An evaluation harness for multi-agent systems that work with a human in the
loop. It asks two questions that task success alone cannot answer:

1. **Context:** when work passes between agents, how much of what the system
   already knew gets lost, and who pays for it?
2. **Escalation:** when should an agent interrupt the human, and how robust is
   that decision when the agent's confidence is wrong?

Much of the knowledge an enterprise process depends on is not written down, or
is written down but outdated. The harness simulates exactly this: scenarios
contain documented facts, stale documents and tacit facts that only a human
knows. A team of agents (planner, researcher, executor, reviewer) works through
dependent steps, shares context through a ledger or through lossy handoff
messages, and decides with an escalation policy whether to ask the human.

## What it measures

Success and step accuracy; utility, which prices every interruption; questions
per episode and **duplicate questions** (asking the human again for something
the system already knew); **escalation precision and recall** (did the agent
ask when it would have been wrong?); **context losses** at handoffs; and
**calibration** of agent confidence (Brier score, expected calibration error).
All conditions run on identical seeds, and contrasts are paired with bootstrap
intervals.

## Status

Version 0.1. Protocol v1 is a simulation study with transparent scripted agents
([protocol](docs/PROTOCOL_V1.md), [results](docs/RESULTS_V1.md)). Language model
agents are supported through any OpenAI-compatible endpoint
([design](docs/DESIGN.md)); a protocol with them is the next step.

## Headline results of protocol v1

Scripted agents, 500 paired episodes per condition, shared ledger unless noted:

| Finding | Number |
|---|---|
| A shared ledger versus lossy handoffs leaves success unchanged (0.85) but saves the human repeated questions | −1.33 duplicate questions per episode [−1.42, −1.24] |
| A confidence threshold collapses when agents are overconfident | success 0.85 → 0.04 |
| Weighting uncertainty by downstream impact degrades more gracefully | success 0.85 → 0.34 |

With scripted agents these outcomes follow from the simulation's rules; they
verify the harness and illustrate the decision logic, not the behaviour of
real agents. See the [results](docs/RESULTS_V1.md) for all contrasts.

## Quickstart

```bash
git clone https://github.com/miladmo/joint-context-harness.git
cd joint-context-harness
python -m pip install -e .
jch demo                                                    # one scenario, six conditions
jch run experiments/protocol_v1.toml --out results/mine     # about 20 seconds
jch check experiments/protocol_v1.toml results/protocol_v1  # reproduce stored results
python -m unittest discover -s tests
```

The commands are identical in PowerShell. No dependencies beyond the Python
standard library.

## Inspect agent decisions

Run a paired, dependency-free demonstration of context loss and human escalation:

```bash
jch trace --seed 7 --policy voi
jch trace --seed 7 --policy voi --format json > trace.json
```

[Example trace: employee onboarding](docs/TRACE_DEMO.md). For this one synthetic
scenario, both context mechanisms succeed; lossy messages require nine human
questions (three repeated), while the ledger requires five (none repeated).
This is an illustrative scripted example, not a real-model result or a new
statistical estimate.

The trace exposes belief provenance, confidence, handoff drops, the cost
comparison and whether the agent uses its belief or asks the human. JSON
traces also include synthetic correctness annotations for evaluation only.
See [design notes](docs/DESIGN.md#decision-traces).

## LLM integration smoke test

Exercise the real HTTP adapter against a local deterministic mock — no API key,
network egress or paid calls:

```bash
python examples/mock_llm_demo.py
```

The mock uses the chat-completions wire format and synthetic token counts.
A successful episode demonstrates connectivity and integration, **not** real
model quality. For an actual model endpoint, use the bounded CLI described in
[LLM integration](docs/LLM_INTEGRATION.md). Request attempts, provider-reported
token usage and failures are surfaced separately from task quality.

## Background

The escalation rule `voi` asks when the expected cost of acting on a wrong value
exceeds the cost of interrupting, a myopic value-of-information criterion in
the tradition of mixed-initiative interaction (Horvitz, 1999). The shared
ledger is a minimal form of common ground between agents and the human (Clark &
Brennan, 1991). Calibration is assessed with the Brier score (Brier, 1950) and
the expected calibration error (Guo et al., 2017).

## References

Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. *Monthly Weather Review, 78*(1), 1–3. https://doi.org/10.1175/1520-0493(1950)078<0001:VOFEIT>2.0.CO;2

Clark, H. H., & Brennan, S. E. (1991). Grounding in communication. In L. B. Resnick, J. M. Levine, & S. D. Teasley (Eds.), *Perspectives on socially shared cognition* (pp. 127–149). American Psychological Association. https://doi.org/10.1037/10096-006

Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017). On calibration of modern neural networks. In *Proceedings of the 34th International Conference on Machine Learning* (PMLR 70, pp. 1321–1330). https://proceedings.mlr.press/v70/guo17a.html

Horvitz, E. (1999). Principles of mixed-initiative user interfaces. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems* (pp. 159–166). ACM. https://doi.org/10.1145/302979.303030

## How to cite

See [CITATION.cff](CITATION.cff) or use "Cite this repository" on GitHub.

## Status and contact

Developed by Milad Morad. Questions and suggestions are welcome as
[GitHub issues](https://github.com/miladmo/joint-context-harness/issues).

## License

[MIT](LICENSE).
