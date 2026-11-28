# Protocol v1: simulation study with scripted agents

Configuration: [`experiments/protocol_v1.toml`](../experiments/protocol_v1.toml).
Results: [`results/protocol_v1`](../results/protocol_v1).

## Status of this protocol

This document was written after one development run of exactly this
configuration, which served to check that the code runs end to end. It is
therefore **not a blind prespecification**. The configuration was not changed
after that run, and the results committed here are identical to it. Protocols
with language model agents will be written before any run.

## Purpose

v1 verifies the harness and the logic of its decision rules. With scripted
agents, outcomes follow from the simulation's rules, so v1 is not evidence
about how real agents or people behave. It answers three narrower questions:

1. Does the harness measure what it should? Calibrated scripted agents must
   show near-zero calibration error, a shared ledger must remove context losses
   and duplicate questions, and an always-ask policy must always succeed.
2. What do the escalation rules cost and gain under the chosen costs?
3. How sensitive is each rule to overconfident agents? This is the link to
   language model agents, whose stated confidence is often poorly calibrated.

## Design

* 500 episodes per condition (seeds 10000 to 10499). All conditions run on the
  same seeds, scenarios, guesses and handoff losses, so comparisons are paired.
* World: 8 base facts per scenario; 30 % tacit (only the human knows them); the
  others are documented, with 40 % old documents. Old documents are stale with
  probability 0.5, recent ones with 0.05. Five steps per scenario, each needing
  two or three base facts plus an earlier step's output.
* Grid: context (lossy message passing with keep probability 0.7, or a shared
  ledger) × escalation policy (never, always, threshold at 0.7, value of
  information) × agent calibration (calibrated, overconfidence 0.6). 16
  conditions.
* Costs: interruption 1, reward 10 for a fully correct episode and 1 per
  correct step. The value-of-information rule uses an error cost of 3 per
  affected step (step reward plus the success reward spread over five steps).

## Metrics

Success rate, step accuracy, utility (rewards minus interruption costs),
questions per episode, duplicate questions (asking again for a fact the human
already answered), escalation precision (share of questions about beliefs that
were wrong) and recall (share of wrong beliefs that were asked about), context
losses (a needed fact was known somewhere in the system but not visible to the
acting agent), Brier score and expected calibration error.

Uncertainty: 95 % percentile bootstrap intervals (2,000 resamples) over
episodes, paired for contrasts.

## Prespecified contrasts

| Id | Comparison | Metrics |
|---|---|---|
| C1 | Ledger versus message passing, value of information, calibrated | context losses, duplicate questions, questions, success, utility |
| C2 | Value of information versus threshold, ledger, calibrated | questions, success, utility |
| C3 | Value of information versus always ask, ledger, calibrated | questions, success, utility |
| C4 | Overconfidence under the threshold rule, ledger | questions, success, utility |
| C5 | Overconfidence under the value-of-information rule, ledger | questions, success, utility |

## Reproducibility

`jch check experiments/protocol_v1.toml results/protocol_v1` reruns the
experiment and fails unless the stored summary is reproduced exactly. CI runs
this check on Python 3.11, 3.12 and 3.13.
