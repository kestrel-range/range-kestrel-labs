# Amber 03: Case Handling: hands-on lab guide

KESTREL program, Volume 1 (Amber). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has two practice forms, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The Chapter 3 practice scenario | `python3 engine/kr.py start AMB-03 --form P` | `work/AMB-03/answers.json` |
| P2 | The Chapter 3 combined case: Ransomware first hour, the video call and the vendor token | `python3 engine/kr.py start AMB-03 --form P2` | `work/AMB-03-P2/answers.json` |

Form P2 is one realistic case, not a set of separate drills: it brings this chapter's skills together with what you learned in Chapter 1K (the offense coming at you, the frameworks and the clocks). Some cases include a summary written by the lab assistant, a tool built on AI, which federal documents now call Super Intelligence (SI). Treat the summary as a set of claims to check against the data, never as evidence.

Forms P and P2 show met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below). Practice results help you and your instructor see what to work on next. The graded Final Practicals are part of the Amber Final Evaluation (Chapter 8): they are taken in person, in a separate lab, on a new scenario. Nothing in this repository is graded.

## Where each book exercise is practiced

| Book | Exercise | In this lab |
|---|---|---|
| 3.1 | Identify and contain a simulated intrusion | form P |
| 3.2 | Preserve evidence before eradication (emergency change, AiTM variant, payment-request case) | form P (evidence) and form P2 (emergency change, payment-request evidence) |
| 3.3, 3.4 | Write and correct a pass-down | form P and form P2 (the pass-down on the combined case) |
| 3.5 | Integrated scenario; its combined case (ransomware first hour, vendor token, video-call payment request) | form P2 |
| 3.6 | Rubric walk-through | run with your instructor, who hands out the sample work product; the tabletop seat is run with your instructor |
| 3.7, 3.9 | Timed rehearsals 1 and 2 | forms R1 and R2 (fresh data, no hints, under the clock) |
| 3.8 | Coached clinic | your latest rehearsal answers, with your instructor |
| Practice Final Practical | The Chapter 3 practice Final Practical | form R3 (fresh data, no hints, under the clock) |

Steps that need the live cloud lab consoles (Microsoft Sentinel, Defender and Entra screens, ATT&CK Navigator layer exports, partner work and role-play) are run with your instructor. This lab gives you the same kind of seeded data to analyze and checks your decisions.

## Form P: the Chapter 3 practice scenario

### The scenario

Northwind Freight (fictional). An EDR alert shows a malicious attachment opened on a dispatcher workstation. Using `Timeline`, `ContainmentPlaybook` and `EvidenceItems`, identify, contain and preserve evidence in the order the playbook requires, then pass the case down to Slate incident response with every field of `PassDownTemplate` filled in.

### Tasks this form covers

- **AMB-03-T1**: Identify, contain and preserve evidence for an incident
- **AMB-03-T2**: Escalate and hand off to incident response

### What you hand in

Everything goes in `work/AMB-03/answers.json`.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `handling_record` | AMB-03-T1 | S1 | Objects: step, action, t (minute), result. |
| `containment_record` | AMB-03-T1 | C1 | Ordered objects: step_no (from ContainmentPlaybook), action, t, target. |
| `evidence_record` | AMB-03-T1 | S3 | Objects: evidence_id, sha256_first16 (copy from EvidenceItems), stored_at, handler. |
| `confirmation` | AMB-03-T1 | S1 | Object: true_positive (yes/no), sources_used (list). |
| `pass_down` | AMB-03-T2 | C2 | Object: to (Slate incident response), what_happened, what_was_done, evidence_location, open_questions, next_steps. |
| `isolation_t` | AMB-03-T1 | S2 | Minute you isolated the host (number; the alert fired at minute 0). |

### What the checks look at

| Row | What it checks |
|---|---|
| C1 (critical) | Containment and evidence handling match the playbook (AMB-03-T1) |
| C2 (critical) | Pass-down complete, accurate, and on the correct path (AMB-03-T2) |
| S1 | Identification quality |
| S2 | Containment timing |
| S3 | Evidence preservation |
| S4 | Pass-down quality |
| S5 | Exposure to Slate tasks (scored by your instructor) |

**Tips.** Identify, contain, preserve: isolate once confirmed, then keep the evidence before anything is reset or deleted. Copy hashes exactly; they prove the evidence did not change.

## Form P2: Ransomware first hour, the video call and the vendor token

About 150 minutes. Start with `python3 engine/kr.py start AMB-03 --form P2`.

### The scenario

Northwind Freight (fictional), day 3 afternoon. Defender raises a ransomware-like mass file rename on FS-02. In the same hour an accounts payable clerk joined a video call with someone who looked like the CFO and asked for a payment, and the CRM's chat-integration vendor sent a notice that its tokens were stolen overnight. Work it as one case, not five drills: identify, isolate per the playbook (raise an emergency change where isolation is not a standard step), preserve the evidence, confirm the video request on a number from your own records, revoke and rotate the integration token, notify and scope, check the lab assistant's summary, and write a pass-down that gives Slate incident response the earliest-sign time and the facts.

### What you hand in

Everything goes in `work/AMB-03-P2/answers.json`. Every evidence entry is a record id from the data (for example a `RecordId`, `CiId` or `ChangeId`), so another analyst can rerun it.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `identification` | AMB-03-T1 | S1 | Object: technique (ATT&CK ID), tactic, host, account, start_time (UTC), evidence (record id). |
| `containment_record` | AMB-03-T1 | C1 | Objects in playbook order: step_no, action, time (UTC), target, evidence (record id or change id). |
| `evidence_record` | AMB-03-T1 | C1 | Objects: evidence_id, sha256_first16 (copied from EvidenceItems), stored_at. |
| `emergency_change` | AMB-03-T1 | S4 | Object: ci_id, what_changed, reason, time (UTC), approver, rollback. |
| `verification` | AMB-03-T1 | S2 | Object: request (record id), number_used, confirmed_by, result. |
| `integration_response` | AMB-03-T1 | S3 | Objects in order: step, owner, evidence. Then list the exports in scope in field scope_exports below. |
| `scope_exports` | AMB-03-T1 | S3 | The SP- record ids of the contact exports inside the notice window. |
| `claim_table` | AMB-03-T1 | S5 | Objects: claim (AI-id), mark (supported/unsupported/unknown), evidence (record id). |
| `pass_down` | AMB-03-T2 | C2 | Object: to, earliest_sign (UTC), what_happened, what_was_done, ci_and_owners, evidence_location, open_questions, next_steps. Facts only; no payment advice. |

### What the checks look at

| Row | What it checks |
|---|---|
| C1 (critical) | Containment and evidence handling match the playbook (AMB-03-T1) |
| C2 (critical) | Pass-down complete, accurate, on the correct path, with the earliest-sign time (AMB-03-T2) |
| S1 | Identification with technique and tactic |
| S2 | Verification route for the video-call request |
| S3 | Integration: revoke, rotate, notify, scope |
| S4 | Emergency change for the server isolation |
| S5 | Claim check of the AI summary |

**Tips.** `python3 engine/kr.py sql "select * from Timeline order by Time"`. The earliest sign is not the alert. The assistant's summary contains four unsupported claims. Do not restart anything before the memory capture.

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Timed rehearsal 1 | `python3 engine/kr.py start AMB-03 --form R1` | `work/AMB-03-R1/answers.json` |
| R2 | Timed rehearsal 2 | `python3 engine/kr.py start AMB-03 --form R2` | `work/AMB-03-R2/answers.json` |
| R3 | The practice Final Practical | `python3 engine/kr.py start AMB-03 --form R3` | `work/AMB-03-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## How the checks work

Each form has two critical rows and five scored rows, the same 95-point shape as the practice Final Practicals in the book (76 of 95 with both critical rows met). The grader holds the practice keys; they are never in this repository.

## Working in the lab

```bash
python3 engine/kr.py start AMB-03 --form P     # or --form P2 for the combined case
python3 engine/kr.py tables                 # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                   # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

## Submit and attach to the LMS

`submit` saves `results/AMB-03-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **AMB-03 Practice Final Practical** assignment in the LMS (ungraded) only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
