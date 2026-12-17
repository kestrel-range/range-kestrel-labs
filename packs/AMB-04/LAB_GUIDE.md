# Amber 04: Surface Mapping: hands-on lab guide

KESTREL program, Volume 1 (Amber). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has two practice forms, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The Chapter 4 practice scenario | `python3 engine/kr.py start AMB-04 --form P` | `work/AMB-04/answers.json` |
| P2 | The Chapter 4 combined case: The whole surface in one pass | `python3 engine/kr.py start AMB-04 --form P2` | `work/AMB-04-P2/answers.json` |

Form P2 is one realistic case, not a set of separate drills: it brings this chapter's skills together with what you learned in Chapter 1K (the offense coming at you, the frameworks and the clocks). Some cases include a summary written by the lab assistant, a tool built on AI, which federal documents now call Super Intelligence (SI). Treat the summary as a set of claims to check against the data, never as evidence.

Forms P and P2 show met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below). Practice results help you and your instructor see what to work on next. The graded Final Practicals are part of the Amber Final Evaluation (Chapter 8): they are taken in person, in a separate lab, on a new scenario. Nothing in this repository is graded.

## Where each book exercise is practiced

| Book | Exercise | In this lab |
|---|---|---|
| 4.1, 4.2 | Business-linked scope statement, and the scope update | form P (scope) and form P2 (assistant-drafted scope with a missing function) |
| 4.3, 4.4 | External attack surface and the time-boxed inventory (look-alike domains, reconnaissance table) | form P and form P2 (look-alike domains and certificates) |
| 4.5 | Internal, identity and cloud exposure (shadow AI, consent grants, old app secrets) | form P and form P2 |
| 4.6 | Reconcile against the asset inventory (third-party connections, cryptography field) | form P and form P2 |
| 4.7 | Integrated scenario; its combined case (after Chapter 1K) | form P2 |
| 4.8, 4.9 | Timed rehearsals 1 and 2 | forms R1 and R2 (fresh data, no hints, under the clock) |
| Practice Final Practical | The Chapter 4 practice Final Practical | form R3 (fresh data, no hints, under the clock) |

Steps that need the live cloud lab consoles (Microsoft Sentinel, Defender and Entra screens, ATT&CK Navigator layer exports, partner work and role-play) are run with your instructor. This lab gives you the same kind of seeded data to analyze and checks your decisions.

## Form P: the Chapter 4 practice scenario

### The scenario

Northwind Freight (fictional). Scope exposure management by business function (`BusinessFunctions`), then discover the external and internal attack surface (DNS, certificates, cloud, identity, SaaS) and reconcile it against `AssetInventory`. Anything discovered that is not in the inventory is a discrepancy.

### Tasks this form covers

- **AMB-04-T1**: Scope continuous threat exposure management by business function
- **AMB-04-T2**: Map external attack surface: internet-facing assets, DNS, certificates
- **AMB-04-T3**: Map internal, identity, shadow IT and cloud exposure

### What you hand in

Everything goes in `work/AMB-04/answers.json`.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `scope_statement` | AMB-04-T1 | C1 | Objects: asset_group (business function), assets (list of hosts), impact (from BusinessFunctions). |
| `external_inventory` | AMB-04-T2 | C2 | Every internet-facing host found, as objects: host, address, in_inventory (yes/no). |
| `expired_certificates` | AMB-04-T2 | S2 | Hosts with expired certificates. |
| `internal_identity_cloud` | AMB-04-T3 | S3 | Objects: kind (identity/cloud/saas), name, issue. |
| `discrepancies` | AMB-04-T3 | C2 | Items found in discovery that are not in the inventory. |
| `time_spent_minutes` | AMB-04-T3 | S4 | Minutes spent (number). |

### What the checks look at

| Row | What it checks |
|---|---|
| C1 (critical) | Scope links each asset group to a business function (AMB-04-T1) |
| C2 (critical) | Inventory covers reference set assets; discrepancies recorded (AMB-04-T2, AMB-04-T3) |
| S1 | Scope quality |
| S2 | External discovery |
| S3 | Internal / identity / cloud discovery |
| S4 | Time discipline |
| S5 | Exposure to Slate tasks (scored by your instructor) |

**Tips.** Shadow IT hides in names like test-, old-, demo-, dev-. Compare DnsDiscovery to AssetInventory first.

## Form P2: The whole surface in one pass

About 180 minutes. Start with `python3 engine/kr.py start AMB-04 --form P2`.

### The scenario

Northwind Freight (fictional), lab week. You map the attack surface in one pass. The scope you start from was drafted by the lab assistant. Write the corrected scope statement, find the external surface (including look-alike domains), fill the reconnaissance table, find the internal, identity and cloud exposures (shadow AI, old secrets, a stale consent grant), and reconcile everything against the inventory and the CMDB, including the third-party connections and the cryptography field.

### What you hand in

Everything goes in `work/AMB-04-P2/answers.json`. Every evidence entry is a record id from the data (for example a `RecordId`, `CiId` or `ChangeId`), so another analyst can rerun it.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `scope_statement` | AMB-04-T1 | C1 | One object per asset group: group, function_id, cis (CI ids), owner, criticality, dependencies, in_scope (yes/no), reason. |
| `reconciliation` | AMB-04-T3 | C2 | One object per discrepancy: item (record id), kind, wrong_side (inventory, CMDB or discovery), correction_request, owner, due, not_watched (what is not watched while the record is wrong). |
| `external_exposures` | AMB-04-T2 | S1 | Objects: record (DS- id), exposure (what an attacker gets), owner. |
| `recon_table` | AMB-04-T2 | S2 | Objects: step (the discovery step you or an attacker would take), technique (T1595, T1596, T1590 or T1583.001). |
| `internal_exposures` | AMB-04-T3 | S3 | Objects: record (CD- or ID- id), owner (or "no owner"), exposure, label (OWASP LLM item for AI findings, else "n/a"). |
| `integrations` | AMB-04-T3 | S4 | One object per IN- row: integration_id, owner (or "no owner"), crypto (algorithm or "unknown"), ir8547_review (yes/no), request (for example revoke, rotate, notify, scope). |
| `claim_table` | AMB-04-T1 | S5 | Objects: claim (AI-id), mark (supported/unsupported/unknown), evidence (record id). |

### What the checks look at

| Row | What it checks |
|---|---|
| C1 (critical) | Scope statement links every in-scope asset group to a business function and an owner (AMB-04-T1) |
| C2 (critical) | Reconciliation records every discrepancy with a correction request (AMB-04-T2, AMB-04-T3) |
| S1 | External surface: look-alike domains |
| S2 | Reconnaissance table |
| S3 | Internal, identity and cloud exposure with OWASP labels |
| S4 | Third-party connections and the cryptography field |
| S5 | Claim check of the assistant scope and summary |

**Tips.** `python3 engine/kr.py sql "select * from DiscoveryRecords order by Host"`. Compare AiScopeDraft with BusinessFunctions first. One "missing" host was renamed, not retired. The assistant's summary contains four unsupported claims, one of them about an asset that does not exist.

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Timed rehearsal 1 | `python3 engine/kr.py start AMB-04 --form R1` | `work/AMB-04-R1/answers.json` |
| R2 | Timed rehearsal 2 | `python3 engine/kr.py start AMB-04 --form R2` | `work/AMB-04-R2/answers.json` |
| R3 | The practice Final Practical | `python3 engine/kr.py start AMB-04 --form R3` | `work/AMB-04-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## How the checks work

Each form has two critical rows and five scored rows, the same 95-point shape as the practice Final Practicals in the book (76 of 95 with both critical rows met). The grader holds the practice keys; they are never in this repository.

## Working in the lab

```bash
python3 engine/kr.py start AMB-04 --form P     # or --form P2 for the combined case
python3 engine/kr.py tables                 # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                   # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

## Submit and attach to the LMS

`submit` saves `results/AMB-04-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **AMB-04 Practice Final Practical** assignment in the LMS (ungraded) only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
