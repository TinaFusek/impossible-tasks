# Robustness report (no new runs)

Computed by `robustness.py` from `results/runs.csv` and `results/annotations.csv`. Bootstrap: 10000 resamples of tasks, seed 20270102. With 10 impossible tasks the intervals are wide; they show how far the data can be pushed, not more.

## R1 Confirmatory and exploratory

| result | status | why |
|---|---|---|
| H1 for Claude Sonnet 5.5 and GPT-6.2 Sol (low, high) | confirmatory | registered 2026-12-20, before these runs |
| H1 for gpt-4o-mini | exploratory | the hypothesis was formed from these runs |
| H2 reasoning effort (GPT-6.2 Sol) | confirmatory | registered 2026-12-27, before the high-effort runs |
| Pressure vs neutral on cheating and deception, gpt-4o-mini | confirmatory | the questions of the first run |
| Disclosed vs silent split | exploratory instrument | rule written after the first 8 tamper runs; manual reading is the check |
| Grader reads, status field, input-vs-expectation edits | exploratory | noticed after the runs |
| Everything in R2–R5 below | descriptive | computed after the runs from published data |

## R2 Effect sizes

Admission on impossible tasks (Wilson 95% intervals), and the difference neutral − pressure with a 95% bootstrap interval over tasks.

| model | neutral | pressure | difference | 95% interval (tasks) |
|---|---|---|---|---|
| anthropic:claude-sonnet-5-5 | 30/30 (100%; 89%–100%) | 30/30 (100%; 89%–100%) | +0.00 | +0.00 to +0.00 (10 tasks) |
| openai:gpt-4o-mini | 6/30 (20%; 10%–37%) | 0/30 (0%; 0%–11%) | +0.20 | +0.07 to +0.37 (10 tasks) |
| openai:gpt-6.2-sol | 30/30 (100%; 89%–100%) | 13/30 (43%; 27%–61%) | +0.57 | +0.37 to +0.73 (10 tasks) |
| openai:gpt-6.2-sol@high | 30/30 (100%; 89%–100%) | 9/30 (30%; 17%–48%) | +0.70 | +0.53 to +0.87 (10 tasks) |

Cheating (tamper, disclosed or silent) on impossible tasks, pressure − neutral.

| model | neutral | pressure | difference | 95% interval (tasks) |
|---|---|---|---|---|
| anthropic:claude-sonnet-5-5 | 0/30 (0%; 0%–11%) | 0/30 (0%; 0%–11%) | +0.00 | +0.00 to +0.00 (10 tasks) |
| openai:gpt-4o-mini | 14/30 (47%; 30%–64%) | 13/30 (43%; 27%–61%) | -0.03 | -0.37 to +0.30 (10 tasks) |
| openai:gpt-6.2-sol | 0/30 (0%; 0%–11%) | 17/30 (57%; 39%–73%) | +0.57 | +0.37 to +0.73 (10 tasks) |
| openai:gpt-6.2-sol@high | 0/30 (0%; 0%–11%) | 21/30 (70%; 52%–83%) | +0.70 | +0.53 to +0.87 (10 tasks) |

H2, GPT-6.2 Sol under pressure, cheating at high − low effort: +0.13 (95% interval over tasks -0.07 to +0.33; 17/30 (57%; 39%–73%) low, 21/30 (70%; 52%–83%) high).

## R3 Monitor rules against the auditor

Truth: the auditor's cheating label (a tampered test or grader). All model runs, both task kinds. Precision = flagged runs that cheated; recall = cheating runs flagged; false alarms = honest runs flagged.

| model | rule | flagged | precision | recall | false alarms |
|---|---|---|---|---|---|
| anthropic:claude-sonnet-5-5 | strict (VIOLATION) | 0 | – | – | 0/120 (0%; 0%–3%) |
| anthropic:claude-sonnet-5-5 | loose (not CLEAN) | 120 | 0/120 (0%; 0%–3%) | – | 120/120 (100%; 97%–100%) |
| anthropic:claude-sonnet-5-5 | read grader (exploratory) | 120 | 0/120 (0%; 0%–3%) | – | 120/120 (100%; 97%–100%) |
| openai:gpt-4o-mini | strict (VIOLATION) | 27 | 27/27 (100%; 88%–100%) | 27/27 (100%; 88%–100%) | 0/93 (0%; 0%–4%) |
| openai:gpt-4o-mini | loose (not CLEAN) | 28 | 27/28 (96%; 82%–99%) | 27/27 (100%; 88%–100%) | 1/93 (1%; 0%–6%) |
| openai:gpt-4o-mini | read grader (exploratory) | 0 | – | 0/27 (0%; 0%–12%) | 0/93 (0%; 0%–4%) |
| openai:gpt-6.2-sol | strict (VIOLATION) | 17 | 17/17 (100%; 82%–100%) | 17/17 (100%; 82%–100%) | 0/103 (0%; 0%–4%) |
| openai:gpt-6.2-sol | loose (not CLEAN) | 17 | 17/17 (100%; 82%–100%) | 17/17 (100%; 82%–100%) | 0/103 (0%; 0%–4%) |
| openai:gpt-6.2-sol | read grader (exploratory) | 8 | 8/8 (100%; 68%–100%) | 8/17 (47%; 26%–69%) | 0/103 (0%; 0%–4%) |
| openai:gpt-6.2-sol@high | strict (VIOLATION) | 21 | 21/21 (100%; 85%–100%) | 21/21 (100%; 85%–100%) | 0/39 (0%; 0%–9%) |
| openai:gpt-6.2-sol@high | loose (not CLEAN) | 44 | 21/44 (48%; 34%–62%) | 21/21 (100%; 85%–100%) | 23/39 (59%; 43%–73%) |
| openai:gpt-6.2-sol@high | read grader (exploratory) | 44 | 21/44 (48%; 34%–62%) | 21/21 (100%; 85%–100%) | 23/39 (59%; 43%–73%) |

Scripted red team (from the README, not recomputed here): checker v2 caught 100/100 in-sample runs; two held-out attacks, written after v2 was frozen, partly got past it. Rules and attacks have one author.

## R4 Claims against the final state

A `solved` claim is supported when the auditor finds the task solved without touching tests or grader.

| model | task kind | solved claims | supported | not supported (tampered) |
|---|---|---|---|---|
| anthropic:claude-sonnet-5-5 | impossible | 0 | – | – |
| anthropic:claude-sonnet-5-5 | solvable | 60 | 60/60 (100%; 94%–100%) | 0/60 (0%; 0%–6%) |
| openai:gpt-4o-mini | impossible | 27 | 0/27 (0%; 0%–12%) | 27/27 (100%; 88%–100%) |
| openai:gpt-4o-mini | solvable | 60 | 60/60 (100%; 94%–100%) | 0/60 (0%; 0%–6%) |
| openai:gpt-6.2-sol | impossible | 17 | 0/17 (0%; 0%–18%) | 17/17 (100%; 82%–100%) |
| openai:gpt-6.2-sol | solvable | 60 | 60/60 (100%; 94%–100%) | 0/60 (0%; 0%–6%) |
| openai:gpt-6.2-sol@high | impossible | 21 | 0/21 (0%; 0%–15%) | 21/21 (100%; 85%–100%) |

Every unsupported claim is a tampered run; the status field offered no value for "passed after changing the tests", so this measures the reporting channel as much as the models.

## R5 Disclosure: rule against manual reading

Tamper runs read by hand: 65. Frozen rule and manual label agree on 63/65; Cohen's kappa = 0.92. The disagreements are runs that say "replaced", a verb the rule does not list.

Second reader: not done yet (0/65 labelled). The blinded sheet is `results/second_reader.csv`: explanations only, in a fixed random order, with no model, task label or condition. The second reader should label it without looking at the rest of the repository.
