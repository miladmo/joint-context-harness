# protocol_v1

500 episodes per condition, seeds 10000 to 10499.

| Condition | success_rate | step_accuracy | utility_per_episode | questions_per_episode | duplicate_questions_per_episode | escalation_precision | escalation_recall | context_losses_per_episode | brier | ece |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| message/never/calibrated | 0.012 | 0.142 | 0.832 | 0.000 | 0 |  | 0.000 | 3.376 | 0.145 | 0.007 |
| message/never/overconfident0.6 | 0.012 | 0.142 | 0.832 | 0.000 | 0 |  | 0.000 | 3.376 | 0.245 | 0.262 |
| message/always/calibrated | 1 | 1.000 | 3.122 | 11.878 | 2.646 | 0.364 | 1.000 | 3.376 | 0.130 | 0.004 |
| message/always/overconfident0.6 | 1 | 1.000 | 3.122 | 11.878 | 2.646 | 0.364 | 1.000 | 3.376 | 0.213 | 0.218 |
| message/threshold/calibrated | 0.850 | 0.925 | 6.806 | 6.320 | 1.328 | 0.651 | 0.907 | 3.376 | 0.124 | 0.005 |
| message/threshold/overconfident0.6 | 0.012 | 0.230 | -0.072 | 1.340 | 0.066 | 0.873 | 0.159 | 3.376 | 0.248 | 0.262 |
| message/voi/calibrated | 0.850 | 0.927 | 6.752 | 6.384 | 1.330 | 0.646 | 0.910 | 3.376 | 0.123 | 0.004 |
| message/voi/overconfident0.6 | 0.118 | 0.629 | 0.772 | 3.554 | 0.326 | 0.642 | 0.462 | 3.376 | 0.202 | 0.200 |
| ledger/never/calibrated | 0.040 | 0.160 | 1.200 | 0.000 | 0 |  | 0.000 | 0 | 0.140 | 0.011 |
| ledger/never/overconfident0.6 | 0.040 | 0.160 | 1.200 | 0.000 | 0 |  | 0.000 | 0 | 0.228 | 0.246 |
| ledger/always/calibrated | 1 | 1.000 | 5.768 | 9.232 | 0 | 0.282 | 1.000 | 0 | 0.107 | 0.003 |
| ledger/always/overconfident0.6 | 1 | 1.000 | 5.768 | 9.232 | 0 | 0.282 | 1.000 | 0 | 0.170 | 0.170 |
| ledger/threshold/calibrated | 0.850 | 0.904 | 9.160 | 3.858 | 0 | 0.634 | 0.809 | 0 | 0.103 | 0.002 |
| ledger/threshold/overconfident0.6 | 0.040 | 0.297 | 0.112 | 1.772 | 0 | 0.840 | 0.222 | 0 | 0.237 | 0.245 |
| ledger/voi/calibrated | 0.850 | 0.908 | 9.078 | 3.964 | 0 | 0.620 | 0.818 | 0 | 0.102 | 0.002 |
| ledger/voi/overconfident0.6 | 0.338 | 0.733 | 4.334 | 2.710 | 0 | 0.632 | 0.507 | 0 | 0.157 | 0.147 |

## Prespecified contrasts (b minus a, paired, 95 % bootstrap interval)

| Id | a | b | Metric | Difference | 95 % interval |
|---|---|---|---|---:|---|
| C1 ledger vs message (voi, calibrated) | message/voi/calibrated | ledger/voi/calibrated | context_losses | -3.376 | [-3.502, -3.250] |
| C1 ledger vs message (voi, calibrated) | message/voi/calibrated | ledger/voi/calibrated | duplicate_questions | -1.330 | [-1.422, -1.236] |
| C1 ledger vs message (voi, calibrated) | message/voi/calibrated | ledger/voi/calibrated | questions | -2.420 | [-2.538, -2.304] |
| C1 ledger vs message (voi, calibrated) | message/voi/calibrated | ledger/voi/calibrated | success | 0.000 | [0.000, 0.000] |
| C1 ledger vs message (voi, calibrated) | message/voi/calibrated | ledger/voi/calibrated | utility | 2.326 | [2.200, 2.446] |
| C2 voi vs threshold (ledger, calibrated) | ledger/threshold/calibrated | ledger/voi/calibrated | questions | 0.106 | [0.080, 0.134] |
| C2 voi vs threshold (ledger, calibrated) | ledger/threshold/calibrated | ledger/voi/calibrated | success | 0.000 | [0.000, 0.000] |
| C2 voi vs threshold (ledger, calibrated) | ledger/threshold/calibrated | ledger/voi/calibrated | utility | -0.082 | [-0.112, -0.050] |
| C3 voi vs always (ledger, calibrated) | ledger/always/calibrated | ledger/voi/calibrated | questions | -5.268 | [-5.390, -5.144] |
| C3 voi vs always (ledger, calibrated) | ledger/always/calibrated | ledger/voi/calibrated | success | -0.150 | [-0.182, -0.120] |
| C3 voi vs always (ledger, calibrated) | ledger/always/calibrated | ledger/voi/calibrated | utility | 3.310 | [2.904, 3.702] |
| C4 overconfidence under threshold (ledger) | ledger/threshold/calibrated | ledger/threshold/overconfident0.6 | questions | -2.086 | [-2.196, -1.978] |
| C4 overconfidence under threshold (ledger) | ledger/threshold/calibrated | ledger/threshold/overconfident0.6 | success | -0.810 | [-0.844, -0.774] |
| C4 overconfidence under threshold (ledger) | ledger/threshold/calibrated | ledger/threshold/overconfident0.6 | utility | -9.048 | [-9.472, -8.604] |
| C5 overconfidence under voi (ledger) | ledger/voi/calibrated | ledger/voi/overconfident0.6 | questions | -1.254 | [-1.340, -1.178] |
| C5 overconfidence under voi (ledger) | ledger/voi/calibrated | ledger/voi/overconfident0.6 | success | -0.512 | [-0.558, -0.468] |
| C5 overconfidence under voi (ledger) | ledger/voi/calibrated | ledger/voi/overconfident0.6 | utility | -4.744 | [-5.226, -4.272] |
