# Indigo 05: Trace Analysis: hands-on lab guide

KESTREL program, Volume 3 (Indigo). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one practice form, P, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The chapter practice scenario | `python3 engine/kr.py start IND-05 --form P` | `work/IND-05/answers.json` |

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below).

The graded Final Practicals are part of the Indigo Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Northwind Freight (fictional). Flow records (`NetFlow`), DNS (`DnsEvents`), registry (`DeviceRegistryEvents`) and logons (`DeviceLogonEvents`) hold a quiet baseline (Nov 2 to 8) and an incident day (Nov 9) with adversary activity. Find and scope the malicious communication, identify persistence and lateral movement on endpoints, tie the two together and write detections or hunt leads.

## 2. Primary training tasks this lab covers

- **IND-05-T1**: Analyze network traffic for adversary activity
- **IND-05-T2**: Analyze endpoint telemetry for persistence and lateral movement

## 3. What you hand in

Everything goes in `work/IND-05/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `malicious_ips` | IND-05-T1 | C1 | Destination IPs of the malicious communication. |
| `beacon_hosts` | IND-05-T1 | C1 | Hosts that talk to it. |
| `beacon_interval_seconds` | IND-05-T1 | C1 | Typical seconds between connections (number). |
| `dns_findings` | IND-05-T1 | S1 | Object: domain, host, technique (ATT&CK ID) for the DNS abuse. |
| `persistence` | IND-05-T2 | C2 | Objects: host, technique (ATT&CK ID), artifact. |
| `lateral_movement` | IND-05-T2 | C2 | Objects: source, destination, technique (ATT&CK ID), account. |
| `correlation` | IND-05-T2 | S3 | Objects: host, network_evidence, endpoint_evidence, conclusion; tie network and endpoint data together. |
| `leads` | IND-05-T2 | S4 | Detections or hunt leads: objects technique, table, logic, expected_false_positives. |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Malicious communications identified and scoped (IND-05-T1) | Malicious communications identified and scoped. |
| C2 (critical) | Endpoint techniques identified; detections or hunt leads produced (IND-05-T2) | Persistence/lateral-movement techniques identified; at least one detection or hunt lead produced. |
| S1 | Network analysis depth | Scored by the grader checks |
| S2 | Endpoint analysis depth | Scored by the grader checks |
| S3 | Cross-source correlation | Scored by the grader checks |
| S4 | Detection / hunt lead quality | Scored by the grader checks |
| S5 | Cumulative quality | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **IND-05-T1-P1** (150 min): Identify and scope malicious communications
- **IND-05-T2-P1** (150 min): Identify persistence and lateral movement in EDR telemetry
- **IND-05-T2-P2** (150 min): Correlate network and endpoint findings into one narrative
- **IND-05-T1-P2** (150 min): Find and scope a DNS tunnel and a beacon in flow and DNS data
- **IND-05-T2-P3** (150 min): Identify persistence and lateral movement in EDR telemetry and write the detections
- **IND-05-P1** (180 min): Integrated scenario with front-line and incident responders tasks (triage, incident response and forensics, cloud, automation, emulation)
- **IND-05-P2** (180 min): Timed rehearsal 1: Trace Analysis
- **IND-05-P3** (90 min): Coached clinic lab: fix your open defects
- **IND-05-P4** (180 min): Timed rehearsal 2: Trace Analysis

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Rehearsal 1 | `python3 engine/kr.py start IND-05 --form R1` | `work/IND-05-R1/answers.json` |
| R2 | Rehearsal 2 | `python3 engine/kr.py start IND-05 --form R2` | `work/IND-05-R2/answers.json` |
| R3 | Practice Final Practical | `python3 engine/kr.py start IND-05 --form R3` | `work/IND-05-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## 6. Working in the lab

```bash
python3 engine/kr.py start IND-05 --form P   # set up data and an answers file (or --form R1, R2 or R3)
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py query "<KQL>"                 # KQL in the Kusto emulator (open the KQL workspace)
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** Beacons are regular: group by source and destination and look at the gap between connections. Do not stop at network data; an endpoint artifact on the same host makes the conclusion.

## 7. Submit and attach to the LMS

`submit` saves `results/IND-05-<form>_score_report.md` and `.json`. Download both and upload them to the **IND-05 Practice Final Practical** assignment in the LMS if your instructor asks for it. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
