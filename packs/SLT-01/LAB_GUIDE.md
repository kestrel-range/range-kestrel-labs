# Slate 01: Foundations: hands-on lab guide

KESTREL program, Volume 2, Slate: The Incident Responders (Section 9.6). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one practice form, P, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The Chapter 9 practice scenario | `python3 engine/kr.py start SLT-01 --form P` | `work/SLT-01/answers.json` |

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below).

The graded Final Practicals are part of the Slate Final Evaluation (Chapter 18), which staff run in person on a new scenario. They are not in this repository.

## 1. The scenario

Redwood Business Support (fictional business support company; rehearsals R1, R2 and R3 use fresh fictional business support companies). You start a 150-minute shift with a degraded EDR sensor (`SensorHealth`), a newly exposed internet-facing service (`AsmConsole`), and a mixed alert queue (`AlertQueue`, 10 alerts). At the 60-minute mark a hand-off arrives (`HandoffBrief`): a suspected intrusion that turns out to be ransomware in progress, with a hypervisor step (`EdrTelemetry`, `CloudAuditLogs`, `HypervisorLog`, and `SoarPlaybooks`).

The hand-off arrives with an AI-assisted summary (`AiSummary`) that contains a planted error. Treat the summary as a set of claims to verify against the telemetry before you scope—never as evidence. Complete the front-line tasks to the triage standard, then receive, verify, scope, and task the hand-off, alone, with no prompting.

**Suggested shift plan (150 minutes):**
- **0 to 10 min:** Check `SensorHealth` and log the degraded EDR sensor.
- **10 to 50 min:** Triage `AlertQueue` using `SeverityGuide` and route the uninventoried internet-facing service in `AsmConsole`.
- **50 to 60 min:** Check your triage records against the triage standard (C1 checkpoint).
- **At 60 min:** Acknowledge `HandoffBrief` and run the claim check on `AiSummary` against `CloudAuditLogs`, `EdrTelemetry`, and `HypervisorLog`.
- **60 to 120 min:** Scope the hosts, identities, cloud resources, and hypervisor, and build containment `taskings` using `SoarPlaybooks` (each with an owner and a check standard).
- **120 to 140 min:** Verify every task has its required parts and document `scope_confidence` (C2 checkpoint).
- **140 to 150 min:** Deliver `status_to_soc` with the earliest-sign time and next update time.

## 2. Primary training tasks this lab covers

- **SLT-01-T1**: Review your Work Style Profile and Right Seat results from KESTREL 00 with an instructor
- **SLT-01-T2**: Perform front-line tasks to the triage standard
- **SLT-01-T3**: Coordinate incident responder support from a front-line hand-off

## 3. What you hand in

Everything goes in `work/SLT-01/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `triage` | SLT-01-T2 | C1 | One record per `AlertQueue` row: alert, verdict (`true_positive` / `false_positive`), category, severity (`Low` / `Medium` / `High`), enrichment. |
| `exposure_ticket` | SLT-01-T2 | S2 | Object: `asset`, `finding`, `owner_team`, `severity` (route the newly exposed uninventoried service from `AsmConsole`). |
| `sensor_log` | SLT-01-T2 | S2 | Objects: `sensor`, `host`, `finding`, `action` (report the degraded EDR sensor from `SensorHealth`). |
| `handoff_ack` | SLT-01-T3 | C2 | Object: `received_at` (whole number minute 60 to 75), `summary`, `confirmed` (`yes` / `no`). |
| `claim_table` | SLT-01-T3 | C2 | Check every `AiSummary` claim before scoping: objects with `claim` (AI-id), `mark` (`supported` / `unsupported` / `unknown`), `evidence` (`CL-`, `ED-`, or `HV-` record id). |
| `scope` | SLT-01-T3 | C2 | Object: `hosts` (list), `identities` (list), `cloud_resources` (list), `hypervisor` (host and action), `first_seen` (UTC), `last_seen` (UTC), `ransomware_indicator`. |
| `taskings` | SLT-01-T3 | S4 | Objects: `task`, `owner`, `due_minutes` (whole number), `playbook` (SOAR `PB-` id or manual), `check_standard` (how completion is verified). |
| `scope_confidence` | SLT-01-T3 | S3 | What you know, what is still unknown (including sensor blind spots), and what would change the scope (30+ words). |
| `status_to_soc` | SLT-01-T3 | S5 | Final status to the SOC (30+ words: earliest-sign time, ransomware and hypervisor scope, containment underway, next update time). |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. Cut score: 76 of 95 points **and** both critical criteria met. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Front-line tasks completed to the triage standard (SLT-01-T2) | Every queue event triaged correctly, exposures routed to owners, degraded EDR sensor found and reported. |
| C2 (critical) | Hand-off received, scoped, and tasked correctly (SLT-01-T3) | Acknowledged in time, AI-assisted summary checked before scoping (planted error caught), scope covers affected hosts, identities, cloud resources, and hypervisor, every task has an owner and check standard. |
| S1 | Triage accuracy and enrichment | Scored by the grader checks |
| S2 | Exposure and sensor handling | Scored by the grader checks |
| S3 | Scope quality | Scored by the grader checks |
| S4 | Tasking clarity | Scored by the grader checks |
| S5 | Status to the SOC | Scored by the grader checks |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **SLT-01-T2-P1** (120 min): Cloud lab orientation and the triage queue
- **SLT-01-T2-P2** (150 min): Hand-off tasks in a mixed scenario
- **SLT-01-T3-P1** (240 min): Mixed scenario with a hand-off
- **SLT-01-T3-P2** (180 min): Timed practice: mixed scenario with front-line tasks and a hand-off

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different fictional business support companies, hosts, accounts, hypervisors, addresses and answers. Use them under Final Practical conditions: on your own, within the 150-minute clock in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Timed rehearsal 1 | `python3 engine/kr.py start SLT-01 --form R1` | `work/SLT-01-R1/answers.json` |
| R2 | Timed rehearsal 2 | `python3 engine/kr.py start SLT-01 --form R2` | `work/SLT-01-R2/answers.json` |
| R3 | The practice Final Practical | `python3 engine/kr.py start SLT-01 --form R3` | `work/SLT-01-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## 6. Working in the lab

```bash
python3 engine/kr.py start SLT-01 --form P   # set up data and an answers file (or --form R1, R2 or R3)
python3 engine/kr.py tables                  # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py sql "select * from HypervisorLog" --full
python3 engine/kr.py query "<KQL>"           # KQL in the Kusto emulator (open the KQL workspace)
python3 engine/kr.py check                   # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** Start with `SensorHealth` (0 to 10 min), then triage `AlertQueue` and route the uninventoried service in `AsmConsole` (10 to 50 min). At minute 60, acknowledge `HandoffBrief` and check every claim in `AiSummary` against `CloudAuditLogs`, `EdrTelemetry`, and `HypervisorLog` before writing your scope. Use `SoarPlaybooks` to give every containment task an owner, due time, and check standard.

## 7. Submit and attach to the LMS

`submit` saves `results/SLT-01-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **SLT-01 Practice Final Practical** assignment in the LMS only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
