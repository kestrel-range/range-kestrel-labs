# Amber 06: Systems Care: hands-on lab guide

KESTREL program, Volume 1 (Amber). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has two practice forms, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The Chapter 6 practice scenario | `python3 engine/kr.py start AMB-06 --form P` | `work/AMB-06/answers.json` |
| P2 | The Chapter 6 combined case: Drift, the agent and the access review | `python3 engine/kr.py start AMB-06 --form P2` | `work/AMB-06-P2/answers.json` |

Form P2 is one realistic case, not a set of separate drills: it brings this chapter's skills together with what you learned in Chapter 1K (the offense coming at you, the frameworks and the clocks). Some cases include a summary written by the lab assistant, a tool built on AI, which federal documents now call Super Intelligence (SI). Treat the summary as a set of claims to check against the data, never as evidence.

Forms P and P2 show met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below). Practice results help you and your instructor see what to work on next. The graded Final Practicals are part of the Amber Final Evaluation (Chapter 8): they are taken in person, in a separate lab, on a new scenario. Nothing in this repository is graded.

## Where each book exercise is practiced

| Book | Exercise | In this lab |
|---|---|---|
| 6.1, 6.2 | Harden to baseline and verify (assistant-drafted script, exceptions) | form P and form P2 (the script check) |
| 6.3, 6.4 | Identity to documented roles and the access review (agent service principal, workload identities) | form P and form P2 |
| 6.5 | Drift with and without change records | form P2 |
| 6.6 | Integrated scenario; its combined case (after Chapter 1K) | form P2 |
| 6.7, 6.9 | Timed rehearsals 1 and 2 | forms R1 and R2 (fresh data, no hints, under the clock) |
| 6.8 | Coached clinic | your latest rehearsal answers, with your instructor |
| Practice Final Practical | The Chapter 6 practice Final Practical | form R3 (fresh data, no hints, under the clock) |

Steps that need the live cloud lab consoles (Microsoft Sentinel, Defender and Entra screens, ATT&CK Navigator layer exports, partner work and role-play) are run with your instructor. This lab gives you the same kind of seeded data to analyze and checks your decisions.

## Form P: the Chapter 6 practice scenario

### The scenario

Northwind Freight (fictional). Harden two Windows hosts and a Linux host to the approved baseline (`HostConfigs`, `ApprovedBaseline`), verify with a scan record, and administer identity so no account holds privileges beyond its role (`Accounts`, `RoleMatrix`). Submit the hardened configuration and the access review.

### Tasks this form covers

- **AMB-06-T1**: Harden Windows and Linux to the approved baseline
- **AMB-06-T2**: Apply identity and access to least privilege, verified by access review

### What you hand in

Everything goes in `work/AMB-06/answers.json`.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `hardened_configs` | AMB-06-T1 | C1 | Object per host (win_fs01, win_ws07, lin_app01) with the same settings as HostConfigs after hardening. |
| `verification_scan` | AMB-06-T1 | S2 | Objects: host, setting, expected, actual, pass (yes/no) for every setting you changed. |
| `identity_changes` | AMB-06-T2 | S3 | Objects: account, remove_from (group), reason. |
| `access_review` | AMB-06-T2 | C2 | Object: excess_privileges (list of accounts with more access than their role), result (no excess remaining yes/no). |
| `hardening_coverage` | AMB-06-T1 | S1 | Which hosts and settings you covered, and what you left (30+ words). |

### What the checks look at

| Row | What it checks |
|---|---|
| C1 (critical) | Hosts meet the baseline on verification scan (AMB-06-T1) |
| C2 (critical) | No account holds privileges beyond its documented role (AMB-06-T2) |
| S1 | Hardening coverage |
| S2 | Verification |
| S3 | Identity configuration |
| S4 | Access review |
| S5 | Exposure to Slate tasks (scored by your instructor) |

**Tips.** Start from the template: it holds today's settings; change what the baseline requires. For identity, compare each account's groups to the role, and watch for roles that are fine as they are.

## Form P2: Drift, the agent and the access review

About 180 minutes. Start with `python3 engine/kr.py start AMB-06 --form P2`.

### The scenario

Northwind Freight (fictional), day 3. You keep five servers on the baseline and run the access review. The assistant drafted a hardening script and a review summary that says to keep all access unchanged. Check the script against a trial scan, trace each drifted setting to its change record (drift with no record is a possible intrusion), decide the two exception requests, review every account and workload identity against its documented role, correct the agent that has more access than its job needs through a change, hand off what Amber does not own, and check the summary claim by claim.

### What you hand in

Everything goes in `work/AMB-06-P2/answers.json`. Every evidence entry is a record id from the data (for example a `RecordId`, `CiId` or `ChangeId`), so another analyst can rerun it.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `drift` | AMB-06-T1 | C1 | One object per drifted setting: finding (SC- id), host, change (CHG- id or "none"), action ("fix at source" or "possible intrusion"), source (where you fixed it or who you raised it to). |
| `exceptions` | AMB-06-T1 | C1 | One object per request: request (EXR- id), decision (approve/reject), reason. |
| `role_review` | AMB-06-T2 | C2 | One object per account: account (AC- id), documented (RoleId), decision (keep / reduce / remove / make eligible / rotate secret), reason. |
| `script_check` | AMB-06-T1 | S1 | One object per script line the assistant called compliant that the trial scan fails: line (HS- id), scan (TR- id), correct_value. |
| `agent` | AMB-06-T2 | S2 | Object: account (AC- id), can_reach (what it can reach on a user's behalf), label (OWASP item), correction. |
| `change_request` | AMB-06-T2 | S3 | Object: ci_id or account, change, reason, rollback, verification (how you confirm it in the audit log or rescan). |
| `handoffs` | AMB-06-T1 | S4 | Objects: to (Slate cloud or incident response), item (record id), why. |
| `claim_table` | AMB-06-T2 | S5 | Objects: claim (AI-id), mark (supported/unsupported/unknown), evidence (record id). |

### What the checks look at

| Row | What it checks |
|---|---|
| C1 (critical) | Every host meets the baseline or has a valid exception; drift traced to its cause (AMB-06-T1) |
| C2 (critical) | Access review: no account beyond its documented role (AMB-06-T2) |
| S1 | Hardening script checked against the trial scan |
| S2 | The agent service principal (LLM06) |
| S3 | Change request for the correction |
| S4 | Hand-offs to Slate |
| S5 | Claim check of the review summary |

**Tips.** `python3 engine/kr.py sql "select * from ScanFindings"`, then look up each one in ChangeLog by CI and time. One Linux host has a second SSH configuration file that overrides the main one. The summary contains four unsupported claims.

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Timed rehearsal 1 | `python3 engine/kr.py start AMB-06 --form R1` | `work/AMB-06-R1/answers.json` |
| R2 | Timed rehearsal 2 | `python3 engine/kr.py start AMB-06 --form R2` | `work/AMB-06-R2/answers.json` |
| R3 | The practice Final Practical | `python3 engine/kr.py start AMB-06 --form R3` | `work/AMB-06-R3/answers.json` |

The answer fields are the ones in the form P table above (host and account names in the field notes follow each form's own data). Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## How the checks work

Each form has two critical rows and five scored rows, the same 95-point shape as the practice Final Practicals in the book (76 of 95 with both critical rows met). The grader holds the practice keys; they are never in this repository.

## Working in the lab

```bash
python3 engine/kr.py start AMB-06 --form P     # or --form P2 for the combined case
python3 engine/kr.py tables                 # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                   # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

## Submit and attach to the LMS

`submit` saves `results/AMB-06-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **AMB-06 Practice Final Practical** assignment in the LMS (ungraded) only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
