# Results of protocol v1 (simulation with scripted agents)

Protocol: [PROTOCOL_V1.md](PROTOCOL_V1.md). Full tables:
[results/protocol_v1/summary.md](../results/protocol_v1/summary.md). All numbers
below are reproduced exactly by `jch check` in CI.

These results come from scripted agents in a simulated world. They show that
the harness works and how the decision rules behave under the chosen costs.
They are not evidence about language model agents or people.

## Measurement checks

| Check | Expected | Observed |
|---|---|---|
| Calibrated agents | expected calibration error near 0 | 0.002 to 0.011 across conditions |
| Overconfident agents (0.6) | clearly miscalibrated | 0.15 to 0.26 |
| Shared ledger | no context losses, no duplicate questions | 0 and 0 in every ledger condition |
| Always ask | every episode succeeds | success rate 1.00 |

## Main results (500 paired episodes per condition)

| Condition (ledger) | Success | Utility [95 % CI] | Questions per episode |
|---|---:|---:|---:|
| never ask, calibrated | 0.04 | 1.20 [0.94, 1.46] | 0.0 |
| always ask, calibrated | 1.00 | 5.77 [5.68, 5.86] | 9.2 |
| threshold 0.7, calibrated | 0.85 | 9.16 [8.75, 9.57] | 3.9 |
| value of information, calibrated | 0.85 | 9.08 [8.67, 9.48] | 4.0 |
| threshold 0.7, overconfident | 0.04 | 0.11 [−0.17, 0.41] | 1.8 |
| value of information, overconfident | 0.34 | 4.33 [3.82, 4.84] | 2.7 |

## Prespecified contrasts (paired differences, b minus a)

**C1, ledger versus message passing** (value of information, calibrated). The
ledger removed 3.38 context losses per episode and 1.33 duplicate questions
[−1.42, −1.24], and needed 2.42 fewer questions. Success was identical (0.85),
because agents that lost a fact simply asked the human again. Utility rose by
2.33 [2.20, 2.45]. In this setting, lost context does not show up as task
failure. It is paid for by the human through repeated interruptions, which a
success-only evaluation would miss.

**C2, value of information versus threshold** (ledger, calibrated). With
calibrated confidence the two rules almost coincide: 0.11 more questions per
episode and 0.08 lower utility [−0.11, −0.05] for the value-of-information
rule, same success.

**C3, value of information versus always ask** (ledger, calibrated). 5.27 fewer
questions, 0.15 lower success and 3.31 higher utility [2.90, 3.70].

**C4, overconfidence under the threshold rule** (ledger). Success fell from 0.85
to 0.04 and utility by 9.05 [−9.47, −8.60]. Overconfident agents report 0.70
for blind guesses, which no longer falls below the threshold of 0.70, so the
rule stops asking exactly where it matters.

**C5, overconfidence under the value-of-information rule** (ledger). Success
fell from 0.85 to 0.34 and utility by 4.74 [−5.23, −4.27]. The rule still asks
on high-impact steps because it weighs the remaining uncertainty by the number
of affected steps.

## What this means for the next protocol

Escalation rules that act on an agent's stated confidence are only as good as
that confidence. A fixed threshold failed almost completely under inflated
confidence; weighting by downstream impact retained part of the benefit. The
next protocol replaces scripted agents with language model agents through the
built-in OpenAI-compatible backend. It will measure their actual calibration on
these tasks and test whether the ranking of policies observed here holds when
confidence comes from a model rather than from the simulator.
