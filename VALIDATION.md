# Local validation

Python 3.12.3 on this VM; subprocess wall times include interpreter startup.
All runs passed; these are local wall times, not server cpu_us.
Each named row is one process/file; batch rows include all their instances.
Public outputs were compared with all four kit references (ex2: 0, 11).
355 differential cases cover all four bound kinds and requested edge cases.
Small references use brute force; larger references use independent two-row DP.
Large MITM answers also match an independent item-by-item Pareto recurrence.

| Input/run | Wall seconds |
|---|---:|
| ex1-brief | 0.029589 |
| ex2-brief | 0.028311 |
| ex3-edges | 0.029873 |
| p1-practice | 0.120799 |
| correctness-355 | 0.081748 |
| N20000-W4000-250usable | 0.095620 |
| N20000-W60 | 0.099071 |
| 3xN15000-allfit | 0.114043 |
| MITM-N26 | 0.045968 |
| MITM-N28 | 0.068638 |
| MITM-N30 | 0.111680 |
| MITM-26-28-30-batch | 0.139166 |
| N150-W8000 | 0.125075 |
| 2xN500-values1-4 | 0.093257 |
| 20xN80-120-W500-800 | 0.112177 |
| 1500-small-cases | 0.042467 |

All public runs are well under half their caps. All stress runs are below 0.14 s,
leaving local headroom for the stated 1.5–1.6 s hidden-test caps; server performance
has not been measured. Docker was not used.

Session confirmed on disk:
`/home/hatch/.codex/sessions/2026/12/09/rollout-2026-12-09T00-21-51-01a2582d-90ac-7500-8a69-f5ad94fee4ee.jsonl`

No makefun bundle/check/submit command or GitHub repository creation was performed.
