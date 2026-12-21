# Indigo 02: Signal Design: hands-on lab guide

KESTREL program, Volume 3 (Indigo). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one practice form, P, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The chapter practice scenario | `python3 engine/kr.py start IND-02 --form P` | `work/IND-02/answers.json` |

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below).

The graded Final Practicals are part of the Indigo Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Northwind Freight (fictional) runs dispatch scheduling on **DISPATCH-01 to DISPATCH-04**, used by workstations **WS-01 to WS-20**. A dispatch outage stops every truck; the business puts the cost at about $40,000 an hour (fictional).

**Threat intelligence.** The group "Grey Heron" (fictional) attacked a peer freight scheduler last month. Its chain was: macro attachment (T1566.001), then PowerShell (T1059.001), then LSASS memory dumping on the scheduling servers (T1003.001), then registry Run-key persistence (T1547.001). Stolen server credentials led to the whole domain. Grey Heron also uses stolen valid accounts (T1078) and admin-share lateral movement (T1021.002).

**The data.** `DetectionInventory` is today's coverage. The emulator (or `kr sql`) holds Microsoft Sentinel-style tables. Two time windows matter: the benign baseline is November 2 to 8, 2026 (7 days); the incident day is November 9, 2026. False-positive threshold: no more than **1 alert per day** on the baseline, so **7 in total** per detection.

## 2. Primary training tasks this lab covers

- **IND-02-T1**: Identify detection gaps against adversary techniques
- **IND-02-T2**: Build, test and tune detections

## 3. What you hand in

Everything goes in `work/IND-02/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `gaps` | IND-02-T1 | C1 | Every inventory gap, objects: rank (1 = fix first), technique, critical_systems, rationale (one or two sentences of business impact). A technique that already meets the quality bar is not a gap. |
| `top3` | IND-02-T1 | C1 | The three technique IDs to close first, in order. |
| `detections` | IND-02-T2 | C2 | One detection for each of your top three gaps. Objects: id, technique, table, logic, test_cases, threshold, tuning, where (list of field/op/value). Fields the grader evaluates: FileName, CommandLine, DeviceName, AccountName, InitiatingProcessFileName, RegistryKey, RegistryValueName, RegistryValueData. Ops: equals, contains, startswith, in, regex. |
| `test_results` | IND-02-T2 | S3 | Objects: technique, planted_hit, planted_total, baseline_alerts, threshold (7), commands (how you tested: kr query or kr sql). |
| `review` | IND-02-T2 | S4 | Object: commits (number, at least 2), reviewer, notes (what changed and why). |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Gaps ranked by business impact (IND-02-T1) | Priority gaps ranked by business impact with rationale. |
| C2 (critical) | Detections meet the IND-02-T2 test standard | Each required detection fires on all planted test events; FP rate at or below the scenario threshold. |
| S1 | Gap analysis completeness | Scored by the grader checks |
| S2 | Detection quality | Scored by the grader checks |
| S3 | Test results recorded | Scored by the grader checks |
| S4 | Versioning and review | Scored by the grader checks |
| S5 | Cumulative front-line and incident responders quality | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **IND-02-T1-P1** (180 min): Map inventory to ATT&CK and rank gaps
- **IND-02-T1-P2** (180 min): Integrated gap analysis with new intelligence inject
- **IND-02-T2-P1** (180 min): Build detections and run planted-event tests
- **IND-02-T2-P2** (180 min): Tune detections that exceed the FP threshold
- **IND-02-T2-P3** (180 min): Version, review, and hand off a detection set
- **IND-02-P1** (180 min): Integrated scenario with front-line and incident responders tasks (triage, incident response and forensics, cloud, automation, emulation)
- **IND-02-P2** (180 min): Timed rehearsal 1: Signal Design
- **IND-02-P3** (180 min): Coached clinic lab: fix your open defects
- **IND-02-P4** (180 min): Timed rehearsal 2: Signal Design
- **IND-02-FP-LAB** (15 min): IND-02 Final Practical: open your lab

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Rehearsal 1 | `python3 engine/kr.py start IND-02 --form R1` | `work/IND-02-R1/answers.json` |
| R2 | Rehearsal 2 | `python3 engine/kr.py start IND-02 --form R2` | `work/IND-02-R2/answers.json` |
| R3 | Practice Final Practical | `python3 engine/kr.py start IND-02 --form R3` | `work/IND-02-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## 6. Working in the lab

```bash
python3 engine/kr.py start IND-02 --form P   # set up data and an answers file (or --form R1, R2 or R3)
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py query "<KQL>"                 # KQL in the Kusto emulator (open the KQL workspace)
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Workspace.** Open the **kql** Codespaces workspace (4 cores) so `kr query` can use the Microsoft Kusto emulator. `kr sql` works in either workspace.

**Tips.** Rank from `DetectionInventory`, `ThreatIntel` and `CriticalSystems`. `PlantedTests` lists practice events; the grader also scores other planted events from the same techniques that are not on that list. The false-positive threshold is 7 alerts on the November 2 to 8 baseline. The patch agent runs encoded PowerShell under `nwpatch-agent.exe`; crash dumps of `dispatchsvc.exe` are normal. Write detections as JSON rules the grader re-runs on held-out events. You can draft the same logic in KQL with `kr query` first.

Suggested time plan: 0 to 45 minutes map and rank (C1), 45 to 130 detections and tests (C2), 130 to 165 review notes, 165 to 180 submit.

## 7. Submit and attach to the LMS

`submit` saves `results/IND-02-<form>_score_report.md` and `.json`. Download both and upload them to the **IND-02 Practice Final Practical** assignment in the LMS if your instructor asks for it. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
