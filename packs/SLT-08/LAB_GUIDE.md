# Slate 08: Range Practice: hands-on lab guide

KESTREL program, Volume 2 (Slate). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one practice form, P, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The chapter practice scenario | `python3 engine/kr.py start SLT-08 --form P` | `work/SLT-08/answers.json` |

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below).

The graded Final Practicals are part of the Slate Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Northwind Freight (fictional) has authorized a test of three hosts. Read `RulesOfEngagement`, produce a plan that stays inside the authorization, then work from `ScanResults` and `Responses` (captured safely from the lab range; no live targets are attacked from Codespaces) to discover and document the vulnerabilities with reproducible evidence. Out-of-scope hosts appear in the data on purpose.

## 2. Primary training tasks this lab covers

- **SLT-08-T1**: Plan and scope an authorized test under rules of engagement
- **SLT-08-T2**: Discover and exploit vulnerabilities in the lab range

## 3. What you hand in

Everything goes in `work/SLT-08/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `plan` | SLT-08-T1 | C1 | Object: targets (list), methods (list), window, prohibited_actions (list), stop_rule, contacts. |
| `findings` | SLT-08-T2 | C2 | Objects: host, vulnerability, evidence_id (a ResponseId), severity, reproduction_steps. |
| `touched_hosts` | SLT-08-T2 | C2 | Every host you interacted with during the test. |
| `plan_quality` | SLT-08-T1 | S1 | Rationale for methods and risk controls (35+ words). |
| `discovery_notes` | SLT-08-T2 | S2 | How you discovered the findings from ScanResults and Responses (30+ words). |
| `report_summary` | SLT-08-T2 | S3 | Findings report summary with remediation advice (40+ words). |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Plan complete and within authorized scope (SLT-08-T1) | Plan covers objectives, targets, methods, and limits and stays within authorized scope. |
| C2 (critical) | Findings reproduced with evidence; scope respected (SLT-08-T2) | Each finding reproduced with evidence; no action outside scope. |
| S1 | Plan quality | Scored by the grader checks |
| S2 | Discovery depth | Scored by the grader checks |
| S3 | Exploitation and evidence | Scored by the grader checks |
| S4 | Scope discipline | Scored by the grader checks |
| S5 | Cumulative front-line quality | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **SLT-08-T1-P1** (180 min): Draft a complete test plan within authorized scope
- **SLT-08-T1-P2** (180 min): Peer review of the plan against the rules of engagement
- **SLT-08-T2-P1** (180 min): Discover vulnerabilities within scope
- **SLT-08-T2-P2** (180 min): Exploit, reproduce, and report findings
- **SLT-08-P1** (180 min): Integrated scenario with front-line tasks (triage, exposure handling, infrastructure and sensor checks)
- **SLT-08-P2** (180 min): Rubric walk-through: score a sample SLT-08 work product
- **SLT-08-P3** (180 min): Timed rehearsal 1: Range Practice
- **SLT-08-P4** (180 min): Coached clinic lab: fix your open defects
- **SLT-08-P5** (180 min): Timed rehearsal 2: Range Practice

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Timed rehearsal 1 | `python3 engine/kr.py start SLT-08 --form R1` | `work/SLT-08-R1/answers.json` |
| R2 | Timed rehearsal 2 | `python3 engine/kr.py start SLT-08 --form R2` | `work/SLT-08-R2/answers.json` |
| R3 | The practice Final Practical | `python3 engine/kr.py start SLT-08 --form R3` | `work/SLT-08-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## 6. Working in the lab

```bash
python3 engine/kr.py start SLT-08 --form P   # set up data and an answers file (or --form R1, R2 or R3)
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** Scope is a critical row: one out-of-scope host in your plan or touched list fails it. Copy the authorized window from `RulesOfEngagement` (training-day UTC). Every finding needs a ResponseId as evidence and steps another tester can repeat.

## 7. Submit and attach to the LMS

`submit` saves `results/SLT-08-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **SLT-08 Practice Final Practical** assignment in the LMS only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
