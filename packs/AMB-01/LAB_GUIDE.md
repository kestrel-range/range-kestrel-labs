# Amber 01: Foundations: hands-on lab guide

KESTREL program, Volume 1 (Amber). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has two practice forms, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The Chapter 1 practice scenario | `python3 engine/kr.py start AMB-01 --form P` | `work/AMB-01/answers.json` |
| P2 | The Chapter 1 combined case: An identity compromise, end to end | `python3 engine/kr.py start AMB-01 --form P2` | `work/AMB-01-P2/answers.json` |

Form P2 is one realistic case, not a set of separate drills: it brings this chapter's skills together with what you learned in Chapter 1K (the offense coming at you, the frameworks and the clocks). Some cases include a summary written by the lab assistant, a tool built on AI, which federal documents now call Super Intelligence (SI). Treat the summary as a set of claims to check against the data, never as evidence.

Forms P and P2 show met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below). Practice results help you and your instructor see what to work on next. The graded Final Practicals are part of the Amber Final Evaluation (Chapter 8): they are taken in person, in a separate lab, on a new scenario. Nothing in this repository is graded.

## Where each book exercise is practiced

Chapter 1 uses three places to work. Each exercise below names the one it needs.

- **Codespaces practice lab (this repository).** Seeded data and the `kr` tool. You can use it on your own at any time.
- **Instructor-led cloud lab.** The Harbourview lab tenant consoles (Microsoft Sentinel, Defender XDR, Entra, ticketing, ATT&CK Navigator). Your instructor opens and runs these sessions; the access checklist in the book (Exercise 1.1) and in KESTREL 00 is done before the first one.
- **Paper.** The worked examples and printed inputs in the book, for any step that needs neither lab.

| Book exercise | Where | Data you use | On your own, without the cloud lab |
|---|---|---|---|
| 1.1 Cloud lab orientation and SIEM event retrieval | Instructor-led cloud lab (access checklist, Sentinel, saved queries, Navigator layer) | The OPS-SRV-02 sample case in the cloud lab | Form P: `SigninLogs` for the field queries and the last-event habit; the empty-search reasons use the book's worked example |
| 1.2 Case documentation in the operational replica | Instructor-led cloud lab | Five events in the cloud lab queue | Form P: write full case records for any five `EventQueue` rows; run the pick-up test yourself after a break (book, section 1.2) |
| 1.3 Simulated alert queue: categorize, set severity and escalate | Codespaces practice lab, form P | `EventQueue`, `Categories`, `SeverityAndTimelines`, `HandoffCriteria` | All of it |
| 1.4 Alert queue practice with reporting timelines | Codespaces practice lab, form P | The same tables; record `t_notified` for each event | All of it; the lure pair and the messaging-app lure are run in the cloud lab |
| 1.5 Timed case documentation | Codespaces practice lab, form R1 (fresh data, no hints, 90 minutes) | Form R1 tables | All of it |
| 1.6 Timed mixed alert set with hand-offs | Codespaces practice lab, form R2 (fresh data, no hints, 120 minutes) | Form R2 tables; its combined case is form P2 | All of it |
| 1.7 An identity compromise, end to end (Parts A and B) | Codespaces practice lab, form P2 | `SigninExport`, `AuditExport`, `ConsentExport`, `MessageTrace`, `CmdbExtract`, `ChangeLog`, `AiSummary`, `TenantSettings`, `PrivilegedRoles` | All of it |
| Practice Final Practical | Codespaces practice lab, form R3 (fresh data, no hints, 150 minutes) | Form R3 tables | All of it |

Steps that need the live consoles (Sentinel, Defender and Entra screens, Navigator layer exports, partner work and role-play) are run with your instructor. If you have no cloud lab, use the "on your own" column and tell your instructor or advisor which steps you could not run.

## Form P: the Chapter 1 practice scenario

### The scenario

Northwind Freight (fictional). A mixed set of 15 events arrives over 150 minutes (`EventQueue`). Each event gives you its source, the asset, the account and what the tool saw. No event comes with a category: you set it from the evidence, using the names in `Categories`. Set a severity from the evidence and the lab's escalation policy (`SeverityAndTimelines`), notify on the path it names inside its deadline, find the two events that meet `HandoffCriteria` and hand them to Slate, and use sign-in data (`SigninLogs`) to answer the evidence questions.

**The lab's escalation policy.** `SeverityAndTimelines` is this lab's own escalation policy for Northwind Freight, and it is fictional. It sets the deadline by severity: High 15 minutes, Medium 60 minutes, Low 240 minutes. The matrix in Chapter 1 is a teaching example that sets deadlines by category. Every organization writes its own matrix, so always use the one for the environment you are working in: this table in this lab, your SOC's matrix on the job.

### Tasks this form covers

- **AMB-01-T1**: Complete Work Style Profile and Right Seat review
- **AMB-01-T2**: Retrieve events with SIEM queries and explain the logging pipeline
- **AMB-01-T3**: Apply categories, severities, escalation paths and reporting timelines
- **AMB-01-T4**: Identify when and how to hand off to Slate

### What you hand in

Everything goes in `work/AMB-01/answers.json`.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `triage_records` | AMB-01-T3 | C1 | One record per EventQueue row: event, category (a Categories name, from the evidence), severity (High/Medium/Low, from the evidence and SeverityAndTimelines), escalation (path), t_notified (minute), summary. |
| `handoffs` | AMB-01-T4 | C2 | Objects: event, to (Slate), reason (a HandoffCriteria), t. |
| `query_answers` | AMB-01-T2 | S1 | Object: failed_signins_for_indy_b (number), attacker_ip, success_after_failures (yes/no). |
| `queue_order` | AMB-01-T3 | S3 | Every EventId, in the order you worked them. |
| `handoff_notes` | AMB-01-T4 | S5 | Hand-off note for Slate: what you know, what you did, what you need (40+ words). |

### What the checks look at

| Row | What it checks |
|---|---|
| C1 (critical) | Cases documented; category, severity, and escalation path correct (AMB-01-T2, AMB-01-T3) |
| C2 (critical) | Slate hand-offs identified and made correctly (AMB-01-T4) |
| S1 | Query quality |
| S2 | Case clarity |
| S3 | Queue management |
| S4 | Reporting timelines |
| S5 | Hand-off quality (exposure to Slate tasks) |

**Tips.** In KQL: `SigninLogs | where ResultType == 50126 | summarize count() by UserPrincipalName, IPAddress`. Handing off an event that does not meet the criteria is wrong too.

## Form P2: An identity compromise, end to end

About 60 minutes. Start with `python3 engine/kr.py start AMB-01 --form P2`.

### The scenario

Northwind Freight (fictional). On day 3 the user `noel.c@northwind.example` reports a message that asked them to re-verify their mailbox. Minutes later the identity platform flags a risky sign-in on the same account. You have the seeded Entra sign-in, audit and consent exports for the account, the message trace, a CMDB extract, the change log, the lab assistant's summary of the case (`AiSummary`) and, for Part B, the exported tenant settings. Find what the stolen sign-in left behind, contain it in the right order, and write it up as one case: the claim check, the configuration item and change check, first-seen and the clock line, the ATT&CK techniques, and the three-row baseline table.

### What you hand in

Everything goes in `work/AMB-01-P2/answers.json`. Every evidence entry is a record id from the data (for example a `RecordId`, `CiId` or `ChangeId`), so another analyst can rerun it.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `signin_review` | AMB-01-T2 | C1 | Objects: record (SI-id), is_user (yes/no), reason (location, device, browser, time). Cover every sign-in on day 3 from 08:45 and the day-2 travel sign-in. |
| `persistence` | AMB-01-T2 | C1 | Object: mfa_method_record (AU-id), device_name, device_record (AU-id), consent_app, consent_permission, consent_record (CN-id). |
| `containment_steps` | AMB-01-T3 | C2 | Objects in the order you would do them: step, time (UTC), evidence (the record id behind it). |
| `claim_table` | AMB-01-T3 | S1 | Objects: claim (AI-id), mark (supported/unsupported/unknown), evidence (a record id from the data). |
| `ci_change` | AMB-01-T3 | S2 | Object: ci_id, owner, criticality, change_check (a change id, or "no matching change"). |
| `case_record` | AMB-01-T3 | S3 | The ten required fields: event_source, time, affected_asset, user, category, severity, escalation_path, evidence_references, actions_taken, status. |
| `first_seen` | AMB-01-T3 | S3 | Object: time (UTC) = first-seen: the earliest record of this attack in any log you were given, the lure in the message trace included; not the first risky sign-in, the alert or the report; clock_line. |
| `attack_map` | AMB-01-T2 | S4 | Objects: finding, technique (ATT&CK ID) for the sign-in, the new method, the new device and the consent. |
| `baseline` | AMB-01-T3 | S5 | Part B. Objects: item, status (met / not met), evidence (record id) for the three baseline items. |

### What the checks look at

| Row | What it checks |
|---|---|
| C1 (critical) | Risky sign-ins, new method, new device and consent identified (AMB-01-T2) |
| C2 (critical) | Containment in the right order, each step with its time and evidence (AMB-01-T3) |
| S1 | Claim check of the AI summary |
| S2 | Service chain: configuration item and change check |
| S3 | Case record, first-seen and the clock line |
| S4 | ATT&CK mapping |
| S5 | Baseline comparison (Part B) |

**First-seen in this case.** First-seen is the earliest record of this attack in any log you were given. Here that includes the message trace: if the lure that started the attack arrived before the first risky sign-in, the lure's time is first-seen. It is not the time the alert fired, the time the user reported the message, or the first risky sign-in. Write it in UTC, to the second, with the record id behind it. If a later record shows an earlier sign of the attack, correct first-seen and say which measured times change with it (time to detect and dwell time are counted from first-seen; time to contain is not).

**Tips.** `python3 engine/kr.py sql "select RecordId, createdDateTime, location_countryOrRegion, deviceDetail_isManaged, mfaDetail_authMethod from SigninExport where createdDateTime >= '2026-11-18'"`. The assistant's summary contains three unsupported claims; each one is contradicted by a single record in the data. A password reset is the last containment step, not the first.

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Timed rehearsal 1 | `python3 engine/kr.py start AMB-01 --form R1` | `work/AMB-01-R1/answers.json` |
| R2 | Timed rehearsal 2 | `python3 engine/kr.py start AMB-01 --form R2` | `work/AMB-01-R2/answers.json` |
| R3 | The practice Final Practical | `python3 engine/kr.py start AMB-01 --form R3` | `work/AMB-01-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## How the checks work

Each form has two critical rows and five scored rows, the same 95-point shape as the practice Final Practicals in the book. The cut score is 76 of 95 with both critical rows met. Scored rows move in steps of 3, so in practice that means at least 27 of the 45 row points (77 of 95). The grader holds the practice keys; they are never in this repository.

## Working in the lab

```bash
python3 engine/kr.py start AMB-01 --form P     # or --form P2 for the combined case
python3 engine/kr.py tables                 # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py query "<KQL>"          # KQL in the Kusto emulator (use the KQL workspace)
python3 engine/kr.py check                   # preflight: every field, nested ones too; exits 1 until all are filled in
python3 engine/kr.py submit --learner <LMS username>
```

## Submit and attach to the LMS

`submit` saves `results/AMB-01-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **AMB-01 Practice Final Practical** assignment in the LMS (ungraded) only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
