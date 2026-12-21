# Indigo 07: Model Studio: hands-on lab guide

KESTREL program, Volume 3 (Indigo). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one practice form, P, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The chapter practice scenario | `python3 engine/kr.py start IND-07 --form P` | `work/IND-07/answers.json` |

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below).

The graded Final Practicals are part of the Indigo Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Northwind Freight (fictional). Analysts review too many sign-ins. `Train` has labeled history (Compromised = 1 or 0). `Test` has the same features but no labels; the labels are held by the grader. The current rule (`BaselineRule`) flags 5 or more failed logins. Build a model (scikit-learn is installed, or write your own rule scoring), submit predictions for every `Test` event, report your validation F1 honestly, and write an assessment of where it can and cannot be used.

## 2. Primary training tasks this lab covers

- **IND-07-T1**: Build and evaluate a model for a security use case
- **IND-07-T2**: Assess AI outputs and limits for operational use

## 3. What you hand in

Everything goes in `work/IND-07/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `predictions` | IND-07-T1 | C1 | Object mapping every Test EventId to 1 (compromised) or 0. |
| `reported_f1` | IND-07-T1 | S2 | The F1 you computed for your predictions on a validation split you made from Train. |
| `problem_framing` | IND-07-T1 | S1 | Object: use_case, target, cost_of_miss, cost_of_false_alarm (sentences). |
| `model_card` | IND-07-T1 | S4 | Object: data_used, features, split_method, leakage_check, method (sentences). |
| `operational_use` | IND-07-T2 | C2 | Object: intended_use, limits, human_oversight, monitoring, failure_modes (sentences; at least 10 words each). |
| `leadership_summary` | IND-07-T2 | S3 | Plain-language summary for leadership: what it does, how well, what it cannot do, the decision needed (60+ words). |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Model outperforms the stated baseline on the held-out test set (IND-07-T1) | Model outperforms the baseline on the scenario metric; results documented. |
| C2 (critical) | Use, limits, and oversight documented (IND-07-T2) | Use, limits, and oversight documented for leadership. |
| S1 | Problem framing | Scored by the grader checks |
| S2 | Evaluation rigor | Scored by the grader checks |
| S3 | Operational-use assessment | Scored by the grader checks |
| S4 | Documentation | Scored by the grader checks |
| S5 | Cumulative quality | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **IND-07-T1-P1** (150 min): Train and evaluate against a baseline
- **IND-07-T2-P1** (150 min): Produce an operational-use assessment
- **IND-07-P1** (150 min): Integrated scenario with front-line and incident responders tasks (triage, incident response and forensics, cloud, automation, emulation)
- **IND-07-T1-P2** (150 min): Remove leakage, choose a threshold on validation data and analyze the errors
- **IND-07-T2-P2** (150 min): Assess six weeks of model outputs and write the oversight statement for leadership
- **IND-07-P2** (180 min): Rubric walk-through: score a sample IND-07 work product
- **IND-07-P3** (180 min): Timed rehearsal 1: Model Studio
- **IND-07-P4** (90 min): Coached clinic lab: fix your open defects
- **IND-07-P5** (180 min): Timed rehearsal 2: Model Studio

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Rehearsal 1 | `python3 engine/kr.py start IND-07 --form R1` | `work/IND-07-R1/answers.json` |
| R2 | Rehearsal 2 | `python3 engine/kr.py start IND-07 --form R2` | `work/IND-07-R2/answers.json` |
| R3 | Practice Final Practical | `python3 engine/kr.py start IND-07 --form R3` | `work/IND-07-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## 6. Working in the lab

```bash
python3 engine/kr.py start IND-07 --form P   # set up data and an answers file (or --form R1, R2 or R3)
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** Positives are rare, so accuracy is useless: use precision, recall and F1. Tune on a validation split from Train only. Test labels are never in this repository.

## 7. Submit and attach to the LMS

`submit` saves `results/IND-07-<form>_score_report.md` and `.json`. Download both and upload them to the **IND-07 Practice Final Practical** assignment in the LMS if your instructor asks for it. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
