# Amber 02: Queue Review: hands-on lab guide

KESTREL program, Volume 1 (Amber). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has two practice forms, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The Chapter 2 practice scenario | `python3 engine/kr.py start AMB-02 --form P` | `work/AMB-02/answers.json` |
| P2 | The Chapter 2 combined case: The payment message and the mailbox takeover | `python3 engine/kr.py start AMB-02 --form P2` | `work/AMB-02-P2/answers.json` |

Form P2 is one realistic case, not a set of separate drills: it brings this chapter's skills together with what you learned in Chapter 1K (the offense coming at you, the frameworks and the clocks). Some cases include a summary written by the lab assistant, a tool built on AI, which federal documents now call Super Intelligence (SI). Treat the summary as a set of claims to check against the data, never as evidence.

Forms P and P2 show met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below). Practice results help you and your instructor see what to work on next. The graded Final Practicals are part of the Amber Final Evaluation (Chapter 8): they are taken in person, in a separate lab, on a new scenario. Nothing in this repository is graded.

## Where each book exercise is practiced

| Book | Exercise | In this lab |
|---|---|---|
| 2.1 | Triage a seeded queue with true and false positives | form P; the change-record, stale-record and canary-token steps are in form P2 |
| 2.2 | Retriage after an intelligence update, including the business-email-compromise chain | form P2 (`ThreatIntelInject` mid-shift update + `retriage` field, plus the BEC chain, forwarding rule and verification route) |
| 2.3, 2.4 | Timed triage brief, and the brief after an inject | form P (brief) and form P2 (brief on the combined case) |
| 2.5 | Integrated scenario; its combined case (after Chapter 1K) | form P (the queue) and form P2 (the combined case) |
| 2.6 | Rubric walk-through | run with your instructor, who hands out the sample work product |
| 2.7, 2.9 | Timed rehearsals 1 and 2 | forms R1 and R2 (fresh data, no hints, under the clock) |
| 2.8 | Coached clinic | your latest rehearsal answers, with your instructor |
| Practice Final Practical | The Chapter 2 practice Final Practical | form R3 (fresh data, no hints, under the clock) |

Steps that need the live cloud lab consoles (Microsoft Sentinel, Defender and Entra screens, ATT&CK Navigator layer exports, partner work and role-play) are run with your instructor. This lab gives you the same kind of seeded data to analyze and checks your decisions.

## Form P: the Chapter 2 practice scenario

### The scenario

Northwind Freight (fictional). A shift-length alert queue (`AlertQueue`, 30 alerts) holds true positives, false positives, and alerts that are inconclusive until more investigation is done. Supporting telemetry is in `AlertEvidence`, threat intelligence is in `ThreatIntel`, and asset importance is in `AssetCriticality`. Do not rely on IP address prefixes; evaluate the telemetry and intelligence together. Triage and enrich every alert, reconcile your queue statistics, then give leadership a short brief on business impact, scope and the action you recommend.

### Tasks this form covers

- **AMB-02-T1**: Separate true and false positives and document enrichment
- **AMB-02-T2**: Build and deliver a time-limited leadership brief from triage

### What you hand in

Everything goes in `work/AMB-02/answers.json`.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `triage` | AMB-02-T1 | C1 | One record per AlertQueue row: alert, verdict (`true_positive` / `false_positive` / `inconclusive`), actor, enrichment (text citing `AlertEvidence` and `ThreatIntel`), asset_criticality, priority. |
| `brief` | AMB-02-T2 | C2 | Leadership brief, 50 to 180 words: business impact, scope, recommended action. |
| `queue_stats` | AMB-02-T1 | S2 | Object: `reviewed`, `true_positives`, `false_positives`, `inconclusive`, `minutes_spent` (whole numbers 0 or more; verdicts must add up to `reviewed` and match `triage`). |
| `traceability` | AMB-02-T1 | S4 | Objects: alert, evidence (indicator or `AlertEvidence` row you used). |

### What the checks look at

| Row | What it checks |
|---|---|
| C1 (critical) | True positives, false positives, and inconclusive alerts separated; enrichment documented (AMB-02-T1) |
| C2 (critical) | Brief states business impact, scope, and recommended action within time (AMB-02-T2) |
| S1 | Enrichment quality |
| S2 | Queue throughput and reconciled statistics |
| S3 | Brief clarity |
| S4 | Traceability |
| S5 | Exposure to incident responder tasks (scored by your instructor) |

**Tips.** Join `AlertQueue` to `AlertEvidence` on `AlertId`, to `ThreatIntel` on `SourceIp = Indicator`, and to `AssetCriticality` on `Host`. Low-confidence scanner hits do not make a true positive when change records explain the activity; mark genuinely ambiguous alerts `inconclusive`. High-confidence matches on critical hosts lead the brief.

## Form P2: The payment message and the mailbox takeover

About 120 minutes. Start with `python3 engine/kr.py start AMB-02 --form P2`.

### The scenario

Northwind Freight (fictional), Day 3 morning shift. Thirteen alerts are in `AlertQueue`, and a mid-shift intelligence update (`ThreatIntelInject`, released Day 3, 09:30 UTC) arrives with new indicators for Exercise 2.2 retriage. One alert is a reported message asking accounts payable to change a supplier's bank details before the Day 5, 15:00 UTC payment run, and the same mailbox shows a risky sign-in and new mail forwarding from Day 2 evening. Triage and enrich every alert (asset criticality from the CMDB, user context, threat intelligence, related alerts), using the change log to close what is truly benign and rejecting any change record that does not match. When the mid-shift intelligence update arrives, search your closed alerts for the new indicators, reopen any alert the update changes, and record both calls, the ATT&CK technique ID, and your reason in `retriage`. Work the payment-message case end to end as one case: read the headers, purge the message, contain the mailbox in order, verify on a number from your own records, hold the payment, check the lab assistant's summary claim by claim, cite the CI, and write first-seen with the clock line. Then give the operations director a brief: 4 minutes, impact, scope and recommended action first.

### What you hand in

Everything goes in `work/AMB-02-P2/answers.json`. Every evidence entry is a record id from the data (for example a `RecordId`, `CiId`, `ChangeId` or `InjectId`), so another analyst can rerun it.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `triage` | AMB-02-T1 | C1 | One object per alert: alert (AL-id), verdict (true positive / false positive), criticality, user_context, intel (TI-id, INJ-id or "none"), related (AL-ids or "none"), change (a change id that covers it, or "none"), reason. |
| `retriage` | AMB-02-T1 | C1 | Exercise 2.2 retriage after `ThreatIntelInject`: objects with alert (AL-id), inject_id (INJ-id), technique (ATT&CK ID), initial_verdict, revised_verdict, reason. |
| `bec_case` | AMB-02-T1 | S1 | Object: lookalike_domain, auth_reading (what the Authentication-Results line does and does not prove), inbox_rule (MA-id), forwarding (MA-id), purge_from (the four message ids), verification_route (who and which number, from your own records), payment_action, escalation. |
| `containment_steps` | AMB-02-T1 | S2 | Objects in order for the compromised mailbox: step, evidence (record id). |
| `claim_table` | AMB-02-T1 | S3 | Objects: claim (AI-id), mark (supported/unsupported/unknown), evidence (record id). |
| `records` | AMB-02-T1 | S4 | Object: ci_id (the compromised mailbox CI), owner, cmdb_correction (the stale CI, what is wrong, who should fix it), rejected_change (the change id whose window does not match, and why). |
| `first_seen` | AMB-02-T1 | S5 | Object: time (UTC, earliest sign of the mailbox attack), clock_line. |
| `brief` | AMB-02-T2 | C2 | Object: impact, scope (CIs and owners), recommended_action (with a deadline), records (AL- or other ids behind each claim), minutes (your delivery time; the limit is 4). |

### What the checks look at

| Row | What it checks |
|---|---|
| C1 (critical) | True and false positives separated; four enrichment fields documented; mid-shift retriage recorded (AMB-02-T1) |
| C2 (critical) | Brief states impact, scope and recommended action within 4 minutes (AMB-02-T2) |
| S1 | The payment-message case: headers, purge, verification route, payment hold |
| S2 | Mailbox containment in order |
| S3 | Claim check of the AI summary |
| S4 | Configuration and change records |
| S5 | First-seen and the clock line |

**Tips.** `python3 engine/kr.py sql "select RecordId, Timestamp, RecipientEmailAddress, AuthenticationResults from MessageTrace where SenderFromDomain not like '%northwind%'" --full`. An SPF or DKIM pass on an unaligned relay is not "safe". Query `ThreatIntelInject` and join its `Indicator` against `AlertQueue.SourceIp` for Exercise 2.2 retriage. The assistant's summary contains three unsupported claims. A change only closes an alert when its window and its CI both match.

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Timed rehearsal 1 | `python3 engine/kr.py start AMB-02 --form R1` | `work/AMB-02-R1/answers.json` |
| R2 | Timed rehearsal 2 | `python3 engine/kr.py start AMB-02 --form R2` | `work/AMB-02-R2/answers.json` |
| R3 | The practice Final Practical | `python3 engine/kr.py start AMB-02 --form R3` | `work/AMB-02-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## How the checks work

Each form has two critical rows and five scored rows, the same 95-point shape as the practice Final Practicals in the book (76 of 95 with both critical rows met). The grader holds the practice keys; they are never in this repository.

## Working in the lab

```bash
python3 engine/kr.py start AMB-02 --form P     # or --form P2 for the combined case
python3 engine/kr.py tables                    # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py sql "select * from AlertEvidence where AlertId='ALR-01'" --full
python3 engine/kr.py query "<KQL>"             # KQL in the Kusto emulator (use the KQL workspace)
python3 engine/kr.py check                     # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

## Submit and attach to the LMS

`submit` saves `results/AMB-02-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **AMB-02 Practice Final Practical** assignment in the LMS (ungraded) only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
