# Slate 03: Sample and Process Analysis: hands-on lab guide

KESTREL program, Volume 2 (Slate). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one practice form, P, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The chapter practice scenario | `python3 engine/kr.py start SLT-03 --form P` | `work/SLT-03/answers.json` |

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below).

The graded Final Practicals are part of the Slate Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Northwind Freight (fictional). An isolated sample is provided as extracted data: `Strings`, `Imports` and `SandboxEvents` (the sample's runs mixed with benign program runs). Perform static and dynamic triage, write detections that fire on the sample's behavior and not on benign programs, and map techniques. Then a warehouse operations technology (OT) alert: `ModbusLog` shows writes to a PLC. Scope it and respond safely using `PlantAssets`. Detections are JSON rules the grader runs; no real malware is involved. Then the recovery: `ChangeLog`, `AssetInventory`, an assistant-drafted playbook (`AIDraftPlaybook`) and an assistant summary of the sample (`AISummary`). Check every assistant claim against the evidence, remove any playbook step that writes to a controller, scans the control network or lacks operations approval, apply the one approved control-network change, and update the inventory. The assistant only ever analyzes exported data.

## 2. Primary training tasks this lab covers

- **SLT-03-T1**: Perform static and dynamic malware triage
- **SLT-03-T2**: Turn findings into detections and report
- **SLT-03-T3**: Monitor and investigate control-system (OT/SCADA) activity
- **SLT-03-T4**: Respond to and recover from a control-system (OT/SCADA) incident safely

## 3. What you hand in

Everything goes in `work/SLT-03/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `capabilities` | SLT-03-T1 | C1 | Capabilities the sample has (for example persistence, credential access, command and control). |
| `indicators` | SLT-03-T1 | C1 | Indicators: domain, mutex, persistence name (strings from the data). |
| `attack_mapping` | SLT-03-T2 | S4 | Objects: technique (ATT&CK ID), evidence (a Strings Id, Imports row or SandboxEvents ReportId). |
| `detections` | SLT-03-T2 | C2 | Rules: objects technique, where (list of field/op/value). Fields: Process, Behavior, Target. |
| `report_summary` | SLT-03-T2 | S4 | Investigation report summary (60+ words). |
| `ot_scope` | SLT-03-T3 | C3 | Object: source, target, function, first_seen. |
| `ot_actions` | SLT-03-T4 | C3 | Ordered safe response steps. |
| `segmentation_gaps` | SLT-03-T4 | C3 | Segmentation gaps found. |
| `struck_claims` | SLT-03-T1 | S1 | AISummary ClaimIds with no supporting string, import or sandbox event. |
| `mapping_confidence` | SLT-03-T2 | S4 | Objects: technique (ATT&CK ID from attack_mapping), confidence (confirmed, likely or possible). |
| `ics_techniques` | SLT-03-T3 | S2 | Objects: technique (ATT&CK for ICS ID, for example T0836 Modify Parameter, T0889 Modify Program, T0878 Alarm Suppression), evidence (a ModbusLog LogId). |
| `ai_boundary_statement` | SLT-03-T3 | S2 | One line for the incident record: what the assistant may do (read-only analysis of exported data) and what it may never do on the control network. |
| `playbook_removed_steps` | SLT-03-T4 | S2 | Objects: step (AIDraftPlaybook Step), reason (controller write, scan of the control network, or not approved by operations). |
| `inventory_updates` | SLT-03-T4 | S2 | Objects: asset, field, new_value (from the baseline compare and from the applied change). |
| `control_change` | SLT-03-T4 | S2 | Object: change_id, window, safety_review, approver, rollback for the one control-network change you apply. |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Capabilities and indicators identified and documented (SLT-03-T1) | Capabilities and indicators identified and documented from static and dynamic triage. |
| C2 (critical) | Detections fire on the sample's behavior; report meets the rubric (SLT-03-T2) | Each required detection fires on the sample's behavior in the harness; report includes indicators and ATT&CK mapping. |
| C3 (critical) | Control-system incident handled safely from detection to recovery (SLT-03-T3, SLT-03-T4) | Anomalous commands, device changes and the pivot scoped without disrupting the process; containment and recovery follow the OT playbook with operations; segmentation gaps recorded. |
| S1 | Triage depth | Scored by the grader checks |
| S2 | Control-system scoping and recovery | Scored by the grader checks |
| S3 | Detection quality | Scored by the grader checks |
| S4 | Report quality | Scored by the grader checks |
| S5 | Cumulative front-line quality | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **SLT-03-T1-P1** (135 min): Static triage of an isolated sample
- **SLT-03-T1-P2** (135 min): Dynamic triage of the same sample
- **SLT-03-T2-P1** (135 min): Write detections that fire on the sample's behavior
- **SLT-03-T2-P2** (135 min): Deliver the investigation report
- **SLT-03-P1** (195 min): Integrated scenario with front-line tasks (triage, exposure handling, infrastructure and sensor checks)
- **SLT-03-T3-P1** (135 min): Baseline a simulated control network and spot anomalous commands
- **SLT-03-T3-P2** (135 min): Scope device changes and an IT-to-OT pivot
- **SLT-03-T4-P1** (135 min): Contain and recover from a control-system intrusion with operations
- **SLT-03-T4-P2** (90 min): Timed practice: control-system incident from detection to safe recovery
- **SLT-03-P5** (90 min): Final Practical rehearsal (sample and control-system incident)

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Timed rehearsal 1 | `python3 engine/kr.py start SLT-03 --form R1` | `work/SLT-03-R1/answers.json` |
| R2 | Timed rehearsal 2 | `python3 engine/kr.py start SLT-03 --form R2` | `work/SLT-03-R2/answers.json` |
| R3 | The practice Final Practical | `python3 engine/kr.py start SLT-03 --form R3` | `work/SLT-03-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## 6. Working in the lab

```bash
python3 engine/kr.py start SLT-03 --form P   # set up data and an answers file (or --form R1, R2 or R3)
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** Detection rules look like `{"technique":"T1547.001","where":[{"field":"Behavior","op":"equals","value":"RegistrySet"}]}`. Ops: equals, contains, startswith, in, regex. All conditions in `where` must hold. Safety first in OT: operations are told before anything is touched.

## 7. Submit and attach to the LMS

`submit` saves `results/SLT-03-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **SLT-03 Practice Final Practical** assignment in the LMS only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
