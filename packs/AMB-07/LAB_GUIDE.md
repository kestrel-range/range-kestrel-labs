# Amber 07: Sensor Care: hands-on lab guide

KESTREL program, Volume 1 (Amber). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has two practice forms, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The Chapter 7 practice scenario | `python3 engine/kr.py start AMB-07 --form P` | `work/AMB-07/answers.json` |
| P2 | The Chapter 7 combined case: The silent sensor and the firmware change | `python3 engine/kr.py start AMB-07 --form P2` | `work/AMB-07-P2/answers.json` |

Form P2 is one realistic case, not a set of separate drills: it brings this chapter's skills together with what you learned in Chapter 1K (the offense coming at you, the frameworks and the clocks). Some cases include a summary written by the lab assistant, a tool built on AI, which federal documents now call Super Intelligence (SI). Treat the summary as a set of claims to check against the data, never as evidence.

Forms P and P2 show met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below). Practice results help you and your instructor see what to work on next. The graded Final Practicals are part of the Amber Final Evaluation (Chapter 8): they are taken in person, in a separate lab, on a new scenario. Nothing in this repository is graded.

## Where each book exercise is practiced

| Book | Exercise | In this lab |
|---|---|---|
| 7.1 | Find injected sensor faults (logging plan, backup and hypervisor sources, CMDB reconciliation) | form P and form P2 |
| 7.2 | Correct faults and restore telemetry (the assistant audit log) | form P and form P2 |
| 7.3, 7.4 | Network changes and coverage verification (bypass with no change record, tampered sensor) | form P and form P2 |
| 7.5 | Partial loss and network change without losing coverage | form P |
| 7.6 | Integrated scenario; its combined case (after Chapter 1K) | form P2 |
| 7.7, 7.9 | Timed rehearsals 1 and 2 | forms R1 and R2 (fresh data, no hints, under the clock) |
| 7.8 | Coached clinic | your latest rehearsal answers, with your instructor |
| Practice Final Practical | The Chapter 7 practice Final Practical | form R3 (fresh data, no hints, under the clock) |

Steps that need the live cloud lab consoles (Microsoft Sentinel, Defender and Entra screens, ATT&CK Navigator layer exports, partner work and role-play) are run with your instructor. This lab gives you the same kind of seeded data to analyze and checks your decisions.

## Form P: the Chapter 7 practice scenario

### The scenario

Northwind Freight (fictional). The sensor stack has faults across logging, IDS and EDR (`SensorInventory`, `DailyEvents`, `SensorConfigs`, `SensorBaseline`). Find and correct them so telemetry returns to the SIEM, then plan and apply a network change (`NetworkChange`) without losing monitoring coverage.

### Tasks this form covers

- **AMB-07-T1**: Find and correct logging, IDS and EDR faults so telemetry is restored
- **AMB-07-T2**: Apply network changes without loss of monitoring coverage

### What you hand in

Everything goes in `work/AMB-07/answers.json`.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `faults` | AMB-07-T1 | C1 | Objects: sensor, fault, root_cause, fix. |
| `corrected_configs` | AMB-07-T1 | S2 | Object per faulty sensor with corrected settings (same keys as SensorConfigs). |
| `telemetry_restored` | AMB-07-T1 | C1 | Objects: sensor, events_after_fix (number), confirmed_in_siem (yes/no). |
| `fault_finding_notes` | AMB-07-T1 | S1 | How you found each fault: which data showed it (30+ words). |
| `network_change` | AMB-07-T2 | C2 | Object: steps (ordered list), span_mapping_after (text), rollback (text), monitoring_gap_minutes (number). |
| `documentation` | AMB-07-T1 | S4 | Change record: what changed, who approved, verification (30+ words). |

### What the checks look at

| Row | What it checks |
|---|---|
| C1 (critical) | Faults found and corrected; telemetry restored (AMB-07-T1) |
| C2 (critical) | Network changes applied and verified without loss of monitoring (AMB-07-T2) |
| S1 | Fault finding |
| S2 | Correction quality |
| S3 | Network change quality |
| S4 | Documentation |
| S5 | Exposure to Slate tasks (scored by your instructor) |

**Tips.** A sensor with zero events is a fault; a sensor with low events is a fault too. Prepare the monitoring for a network change before you make it.

## Form P2: The silent sensor and the firmware change

About 180 minutes. Start with `python3 engine/kr.py start AMB-07 --form P2`.

### The scenario

Northwind Freight (fictional), day 3 morning. Overnight, sensors went quiet and the assistant wrote a summary that says all is well. Find every fault layer by layer, correct them in business order with a confirming query, compare collection with the logging plan, reconcile the silent sensor with the CMDB and say what the gap hides, put before and after coverage queries in both change records, raise the security signals, hand the repeatable health check to Slate and mark each summary claim, using "unknown" for anything that covers the silent window.

### What you hand in

Everything goes in `work/AMB-07-P2/answers.json`. Every evidence entry is a record id from the data (for example a `RecordId`, `CiId` or `ChangeId`), so another analyst can rerun it.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `faults` | AMB-07-T1 | C1 | One object per fault, in business order: source (LE- id), layer, fault, fix, confirm_query (the query that proves events arrive). |
| `change_record` | AMB-07-T2 | C2 | One object per change: change (CR- id), before_query, after_query, result, action (keep / adjust / roll back). |
| `logging_gaps` | AMB-07-T1 | S1 | One object per gap: plan (LP- id), gap (not collected / retention too short / not searchable). |
| `logging_memo` | AMB-07-T1 | S1 | The current federal logging memo taught in Chapter 7, by number. |
| `silent_sensor` | AMB-07-T1 | S2 | Object: host (as in the CMDB), silent_since (UTC), data_sources (the ATT&CK data sources that went dark), cmdb_correction. |
| `security_signals` | AMB-07-T2 | S3 | Objects: item (record id), what, technique (if any), account, time (UTC), route (who it goes to). |
| `automation_request` | AMB-07-T1 | S4 | Object: to, steps (the repeatable health check), trigger. |
| `claim_table` | AMB-07-T1 | S5 | Objects: claim (AI-id), mark (supported/unsupported/unknown), evidence (record id). |

### What the checks look at

| Row | What it checks |
|---|---|
| C1 (critical) | Every fault found, corrected and confirmed by query (AMB-07-T1) |
| C2 (critical) | Network changes with before and after coverage checks (AMB-07-T2) |
| S1 | Logging plan gaps |
| S2 | The silent sensor, the CMDB and what the gap hides |
| S3 | Security signals: tampered sensor and bypass |
| S4 | Automation request to Slate |
| S5 | Claim check of the overnight summary |

**Tips.** `python3 engine/kr.py sql "select * from LastEvent"`. A claim about a window when the sensor was silent is unknown, not supported. The summary contains three unsupported claims and one unknown one. For `logging_memo`, use the current federal logging memo from Chapter 7.

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Timed rehearsal 1 | `python3 engine/kr.py start AMB-07 --form R1` | `work/AMB-07-R1/answers.json` |
| R2 | Timed rehearsal 2 | `python3 engine/kr.py start AMB-07 --form R2` | `work/AMB-07-R2/answers.json` |
| R3 | The practice Final Practical | `python3 engine/kr.py start AMB-07 --form R3` | `work/AMB-07-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## How the checks work

Each form has two critical rows and five scored rows, the same 95-point shape as the practice Final Practicals in the book (76 of 95 with both critical rows met). The grader holds the practice keys; they are never in this repository.

## Working in the lab

```bash
python3 engine/kr.py start AMB-07 --form P     # or --form P2 for the combined case
python3 engine/kr.py tables                 # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                   # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

## Submit and attach to the LMS

`submit` saves `results/AMB-07-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **AMB-07 Practice Final Practical** assignment in the LMS (ungraded) only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
