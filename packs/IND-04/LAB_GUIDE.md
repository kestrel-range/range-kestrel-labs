# Indigo 04: Hypothesis Studio: hands-on lab guide

KESTREL program, Volume 3 (Indigo). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one practice form, P, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The chapter practice scenario | `python3 engine/kr.py start IND-04 --form P` | `work/IND-04/answers.json` |

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below).

The graded Final Practicals are part of the Indigo Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Northwind Freight (fictional). A partner intelligence report (`IntelReports`) and an exposure review (`ExposureReports`) have landed. Form one testable hypothesis, hunt for it in `DeviceProcessEvents` and `SigninLogs` (a benign baseline Nov 2 to 8 and the incident day Nov 9, with planted activity), and document the hunt so a teammate can repeat it. Not every intelligence item is relevant.

## 2. Primary training tasks this lab covers

- **IND-04-T1**: Form hunt hypotheses from intelligence and exposure data
- **IND-04-T2**: Execute and document hunts

## 3. What you hand in

Everything goes in `work/IND-04/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `hypothesis` | IND-04-T1 | C1 | Object: statement, intel_ids (list), techniques (list of ATT&CK IDs), data_sources (list of tables), expected_evidence, disproof (what result would reject it). |
| `hunt_notebook` | IND-04-T2 | C2 | One object per query: step, table, query, rows_returned, conclusion. |
| `findings_ids` | IND-04-T2 | C2 | ReportIds of the events you judge malicious. |
| `false_positive_notes` | IND-04-T2 | S3 | Why lookalike activity (for example certutil used by IT) was ruled out. |
| `repeatable` | IND-04-T2 | S3 | Object: schedule, owner, logic (the query or rule to repeat the hunt), threshold. |
| `scope` | IND-04-T2 | S4 | Object: hosts (list), accounts (list), time_spent_minutes (number). |
| `findings_report` | IND-04-T2 | S2 | Short report: what you found, scope, confidence, recommended actions (60+ words). |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Hypothesis testable and tied to techniques (IND-04-T1) | Hypothesis is testable and names the adversary techniques it targets. |
| C2 (critical) | Planted activity found; hunt documented and repeatable (IND-04-T2) | Planted activity found; hunt steps documented so another analyst can repeat them. |
| S1 | Hypothesis quality | Scored by the grader checks |
| S2 | Hunt execution | Scored by the grader checks |
| S3 | Documentation | Scored by the grader checks |
| S4 | Scope and time | Scored by the grader checks |
| S5 | Cumulative quality | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **IND-04-T1-P1** (180 min): Form hypotheses from an intelligence and exposure package
- **IND-04-T2-P1** (180 min): Execute a hunt against planted activity
- **IND-04-T2-P2** (180 min): Repeatability drill: hand off a hunt notebook
- **IND-04-T1-P2** (180 min): Build a ranked hunt backlog from an intelligence and exposure package
- **IND-04-T2-P3** (180 min): Scope planted activity and hand over a repeatable notebook
- **IND-04-P1** (180 min): Integrated scenario with front-line and incident responders tasks (triage, incident response and forensics, cloud, automation, emulation)
- **IND-04-P2** (180 min): Timed rehearsal 1: Hypothesis Studio
- **IND-04-P3** (180 min): Coached clinic lab: fix your open defects
- **IND-04-P4** (180 min): Timed rehearsal 2: Hypothesis Studio

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Rehearsal 1 | `python3 engine/kr.py start IND-04 --form R1` | `work/IND-04-R1/answers.json` |
| R2 | Rehearsal 2 | `python3 engine/kr.py start IND-04 --form R2` | `work/IND-04-R2/answers.json` |
| R3 | Practice Final Practical | `python3 engine/kr.py start IND-04 --form R3` | `work/IND-04-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## 6. Working in the lab

```bash
python3 engine/kr.py start IND-04 --form P   # set up data and an answers file (or --form R1, R2 or R3)
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py query "<KQL>"                 # KQL in the Kusto emulator (open the KQL workspace)
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** A hypothesis is a claim you can lose. Write the disproof first. Certutil appears legitimately in the baseline; the difference is in the command line and where it goes.

## 7. Submit and attach to the LMS

`submit` saves `results/IND-04-<form>_score_report.md` and `.json`. Download both and upload them to the **IND-04 Practice Final Practical** assignment in the LMS if your instructor asks for it. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
