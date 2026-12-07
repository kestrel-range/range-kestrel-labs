# Slate 07: Playbook Studio: hands-on lab guide

KESTREL program, Volume 2 (Slate). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one practice form, P, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The chapter practice scenario | `python3 engine/kr.py start SLT-07 --form P` | `work/SLT-07/answers.json` |

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below).

The graded Final Practicals are part of the Slate Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Northwind Freight (fictional). Treat detections as code. `ScenarioEvents` holds a day of process events with three planted behaviors (encoded PowerShell, shadow-copy deletion, a Domain Admins change) and a benign patch agent that looks similar. Write rules as JSON that the grader runs on held-out copies of those events, keep them in a versioned repo with tests and review, and build and test response playbooks for each incident type in `IncidentTypes` following `PlaybookStandard`.

## 2. Primary training tasks this lab covers

- **SLT-07-T1**: Write and version detection content as code that passes tests and fires on the scenario data
- **SLT-07-T2**: Build and test response playbooks for each simulated incident type

## 3. What you hand in

Everything goes in `work/SLT-07/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `detections` | SLT-07-T1 | C1 | Rules as code: objects id, technique (ATT&CK ID), description, version, where (list of field/op/value). Fields: FileName, CommandLine, Host, Account. |
| `repo` | SLT-07-T1 | S1 | Object: commits (number), has_tests (yes/no), review (name of reviewer). |
| `coverage` | SLT-07-T1 | S2 | Techniques your rules cover (ATT&CK IDs). |
| `playbooks` | SLT-07-T2 | C2 | Objects: incident_type, steps (ordered list of strings). |
| `playbook_tests` | SLT-07-T2 | S4 | Objects: incident_type, steps_results (list of ok/failed), passed (yes/no). |
| `playbook_notes` | SLT-07-T2 | S3 | Why steps are ordered as they are; approval conditions (40+ words). |
| `playbook_flat` | SLT-07-T2 | C2 | Same steps as `playbooks`, one object per step: incident_type, text. |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Detections pass tests and fire on the scenario data (SLT-07-T1) | Detections pass the repository tests and fire on the scenario data. |
| C2 (critical) | Playbooks execute correctly for each incident type (SLT-07-T2) | Each playbook executes correctly for its incident type. |
| S1 | Detection-as-code quality | Scored by the grader checks |
| S2 | Detection coverage | Scored by the grader checks |
| S3 | Playbook correctness | Scored by the grader checks |
| S4 | Playbook coverage | Scored by the grader checks |
| S5 | Cumulative front-line quality | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **SLT-07-T1-P1** (135 min): Write versioned detections with tests
- **SLT-07-T1-P2** (135 min): Confirm detections fire on scenario data
- **SLT-07-T2-P1** (135 min): Build playbooks for the required incident types
- **SLT-07-T2-P2** (135 min): Test each playbook against its incident type
- **SLT-07-P1** (195 min): Integrated scenario with front-line tasks (triage, exposure handling, infrastructure and sensor checks)
- **SLT-07-P2** (135 min): Rubric walk-through: score a sample SLT-07 work product
- **SLT-07-P3** (180 min): Timed rehearsal 1: Playbook Studio
- **SLT-07-P4** (90 min): Coached clinic lab: fix your open defects
- **SLT-07-P5** (180 min): Timed rehearsal 2: Playbook Studio

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Timed rehearsal 1 | `python3 engine/kr.py start SLT-07 --form R1` | `work/SLT-07-R1/answers.json` |
| R2 | Timed rehearsal 2 | `python3 engine/kr.py start SLT-07 --form R2` | `work/SLT-07-R2/answers.json` |
| R3 | The practice Final Practical | `python3 engine/kr.py start SLT-07 --form R3` | `work/SLT-07-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## 6. Working in the lab

```bash
python3 engine/kr.py start SLT-07 --form P   # set up data and an answers file (or --form R1, R2 or R3)
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** Rules look like `{"technique":"T1490","where":[{"field":"CommandLine","op":"regex","value":"delete shadows"}]}`. Ops: equals, contains, startswith, in, regex. Keep a git history of your rules in your workspace and count your commits.

## 7. Submit and attach to the LMS

`submit` saves `results/SLT-07-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **SLT-07 Practice Final Practical** assignment in the LMS only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
