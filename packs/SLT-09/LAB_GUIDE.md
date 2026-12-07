# Slate 09: Joint Exercise: hands-on lab guide

KESTREL program, Volume 2 (Slate). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one practice form, P, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The chapter practice scenario | `python3 engine/kr.py start SLT-09 --form P` | `work/SLT-09/answers.json` |

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below).

The graded Final Practicals are part of the Slate Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Northwind Freight (fictional). Emulate a named adversary from `AdversaryProfile` (all techniques are simulated on lab hosts, nothing is real), then run a purple-team exercise with the SOC: after each step, `SocTelemetry` shows whether the SOC detected it. Record the detection gaps and assign corrective actions with owners from `ActionOwners`.

## 2. Primary training tasks this lab covers

- **SLT-09-T1**: Emulate a named adversary from a threat profile mapped to ATT&CK
- **SLT-09-T2**: Run a purple-team exercise and assign corrective actions for detection gaps

## 3. What you hand in

Everything goes in `work/SLT-09/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `emulation_plan` | SLT-09-T1 | C1 | Ordered objects: step, technique, command_or_action, safety_control. |
| `execution_record` | SLT-09-T1 | S2 | Objects: step, technique, t, outcome (executed/blocked/skipped), artifact. |
| `navigator_layer` | SLT-09-T1 | S1 | Object: name, techniques (list of ATT&CK IDs executed). |
| `exercise_log` | SLT-09-T2 | S3 | Objects: t, role (red/blue/white), message. |
| `gaps` | SLT-09-T2 | C2 | Techniques that went undetected. |
| `corrective_actions` | SLT-09-T2 | C2 | Objects: gap (technique), action, owner (a team from ActionOwners), due (date). |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Techniques executed as planned and recorded (SLT-09-T1) | Each planned technique executed and recorded. |
| C2 (critical) | Detection gaps recorded and corrective actions assigned (SLT-09-T2) | Each detection gap recorded with a corrective action assigned to an owner. |
| S1 | Emulation fidelity | Scored by the grader checks |
| S2 | Execution record | Scored by the grader checks |
| S3 | Purple-team facilitation | Scored by the grader checks |
| S4 | Gap quality | Scored by the grader checks |
| S5 | Cumulative front-line quality | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **SLT-09-T1-P1** (135 min): Execute planned techniques from the adversary profile
- **SLT-09-T1-P2** (135 min): Produce the Navigator layer and artifact store
- **SLT-09-T2-P1** (135 min): Run the purple-team exercise with the SOC
- **SLT-09-T2-P2** (135 min): Record gaps and assign corrective actions
- **SLT-09-P1** (195 min): Integrated scenario with front-line tasks (triage, exposure handling, infrastructure and sensor checks)
- **SLT-09-P2** (135 min): Rubric walk-through: score a sample SLT-09 work product
- **SLT-09-P3** (180 min): Timed rehearsal 1: Joint Exercise
- **SLT-09-P4** (90 min): Coached clinic lab: fix your open defects
- **SLT-09-P5** (180 min): Timed rehearsal 2: Joint Exercise

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Timed rehearsal 1 | `python3 engine/kr.py start SLT-09 --form R1` | `work/SLT-09-R1/answers.json` |
| R2 | Timed rehearsal 2 | `python3 engine/kr.py start SLT-09 --form R2` | `work/SLT-09-R2/answers.json` |
| R3 | The practice Final Practical | `python3 engine/kr.py start SLT-09 --form R3` | `work/SLT-09-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## 6. Working in the lab

```bash
python3 engine/kr.py start SLT-09 --form P   # set up data and an answers file (or --form R1, R2 or R3)
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** A gap is a technique with no alert. Each gap needs an owner and a specific action with a date. Keep the exercise log honest: write what each role said, as it happened.

## 7. Submit and attach to the LMS

`submit` saves `results/SLT-09-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **SLT-09 Practice Final Practical** assignment in the LMS only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
