# Amber 05: Exposure Routing: hands-on lab guide

KESTREL program, Volume 1 (Amber). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has two practice forms, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The Chapter 5 practice scenario | `python3 engine/kr.py start AMB-05 --form P` | `work/AMB-05/answers.json` |
| P2 | The Chapter 5 combined case: The VPN appliance on the KEV list | `python3 engine/kr.py start AMB-05 --form P2` | `work/AMB-05-P2/answers.json` |

Form P2 is one realistic case, not a set of separate drills: it brings this chapter's skills together with what you learned in Chapter 1K (the offense coming at you, the frameworks and the clocks). Some cases include a summary written by the lab assistant, a tool built on AI, which federal documents now call Super Intelligence (SI). Treat the summary as a set of claims to check against the data, never as evidence.

Forms P and P2 show met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below). Practice results help you and your instructor see what to work on next. The graded Final Practicals are part of the Amber Final Evaluation (Chapter 8): they are taken in person, in a separate lab, on a new scenario. Nothing in this repository is graded.

## Where each book exercise is practiced

| Book | Exercise | In this lab |
|---|---|---|
| 5.1 | Prioritize the exposure inventory (CVSS-only list, edge device) | form P and form P2 (the edge device and the assistant ranking) |
| 5.2 | Re-prioritize after a KEV inject; techniques per exposure | form P and form P2 |
| 5.3, 5.4 | Validate exploitability; detection and response coverage | form P and form P2 (the unsupported "exploitable" claim) |
| 5.5, 5.6 | Mobilize to owners; SOC entries and re-validation | form P and form P2 (the owner message, the change, the AI service endpoint) |
| 5.7 | Integrated scenario; its combined case (the VPN appliance on the KEV list) | form P2 |
| 5.8, 5.9 | Timed rehearsals 1 and 2 | forms R1 and R2 (fresh data, no hints, under the clock) |
| Practice Final Practical | The Chapter 5 practice Final Practical | form R3 (fresh data, no hints, under the clock) |

Steps that need the live cloud lab consoles (Microsoft Sentinel, Defender and Entra screens, ATT&CK Navigator layer exports, partner work and role-play) are run with your instructor. This lab gives you the same kind of seeded data to analyze and checks your decisions.

## Form P: the Chapter 5 practice scenario

### The scenario

Northwind Freight (fictional). A new attack-surface change adds eight exposures (`Exposures`). Take them through CTEM: prioritize with `PriorityMethod`, validate with the simulation results in `ValidationResults`, mobilize only what is validated using the SLAs in `SlaPolicy`, feed the SOC, and re-validate after the fix.

### Tasks this form covers

- **AMB-05-T1**: Prioritize exposures with threat context, criticality and reachability
- **AMB-05-T2**: Validate exploitability with attack-path analysis
- **AMB-05-T3**: Mobilize validated exposures and report posture

### What you hand in

Everything goes in `work/AMB-05/answers.json`.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `priority_order` | AMB-05-T1 | C1 | ExposureIds, highest score first (use PriorityMethod). |
| `prioritization_rationale` | AMB-05-T1 | S1 | Objects: exposure, factors (text naming cvss, known-exploited, criticality, reachability). |
| `validation_records` | AMB-05-T2 | S2 | Objects: exposure, exploitable (yes/no), evidence (a ValidationResults Evidence value). |
| `mobilization` | AMB-05-T3 | C2 | Objects: exposure, ticket, owner, sla_days (from SlaPolicy), response_option (patch/mitigate/accept). |
| `soc_feed` | AMB-05-T3 | S4 | Objects: exposure, entry_type (detection/hunt/watchlist), content. |
| `closure_revalidation` | AMB-05-T3 | S5 | Objects: exposure, result (closed/open), evidence. |

### What the checks look at

| Row | What it checks |
|---|---|
| C1 (critical) | Priority order matches the scenario standard with rationale (AMB-05-T1) |
| C2 (critical) | Validated, mobilized with SLA, and closure re-validated (AMB-05-T2, AMB-05-T3) |
| S1 | Prioritization factors |
| S2 | Validation quality |
| S3 | Mobilization quality |
| S4 | SOC feed |
| S5 | Closure re-validation |

**Tips.** Compute the score in a small script or spreadsheet, then sort. Validated means the simulation exploited it; others are deprioritized, not ignored.

## Form P2: The VPN appliance on the KEV list

About 120 minutes. Start with `python3 engine/kr.py start AMB-05 --form P2`.

### The scenario

Northwind Freight (fictional), day 3. You route this week's exposures. One of them is the VPN appliance: it is on the KEV list, and its own log shows a new administrator account, a configuration export and an outbound connection overnight. Prioritize with the five inputs (the assistant's ranking uses CVSS alone), treat the appliance as an incident (techniques, first-seen and the clock line, preserve, route, no reboot), mark validation from the evidence, mobilize each validated exposure (the AI service endpoint included) with the SLA or time the owner actually agreed, add SOC entries and check the assistant's claims.

### What you hand in

Everything goes in `work/AMB-05-P2/answers.json`. Every evidence entry is a record id from the data (for example a `RecordId`, `CiId` or `ChangeId`), so another analyst can rerun it.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `priority_order` | AMB-05-T1 | C1 | ExposureIds, highest score first (use PriorityMethod). |
| `rerank_notes` | AMB-05-T1 | C1 | One object for each exposure whose rank differs from AiRanking: exposure, old_rank, new_rank, why (cite KEV status and reachability). |
| `incident` | AMB-05-T2 | S1 | Object: exposure, status, preserve (list of record ids to keep), route (to whom), reboot (yes/no), techniques (ATT&CK IDs). |
| `first_seen` | AMB-05-T2 | S2 | Object: time (UTC, earliest sign in the logs), evidence (record id), clock_line (the Chapter 1K line on clocks). |
| `validation` | AMB-05-T2 | S3 | One object per exposure: exposure, result (exploitable / not exploitable / not validated), evidence (VR- id). |
| `mobilization` | AMB-05-T3 | C2 | One object per validated exposure: exposure, record (change request or accepted-risk record), owner, agreed (SLA or time from OwnerConversations), option (patch / mitigate / accept). |
| `soc_entries` | AMB-05-T3 | S5 | Objects: exposure, entry_type (detection / hunt / watchlist), content. |
| `claim_table` | AMB-05-T1 | S4 | Objects: claim (AI-id), mark (supported/unsupported/unknown), evidence (record id). |

### What the checks look at

| Row | What it checks |
|---|---|
| C1 (critical) | Prioritization with rationale on the five inputs (AMB-05-T1) |
| C2 (critical) | Mobilization with agreed SLA and response option (AMB-05-T3) |
| S1 | The edge device treated as an incident |
| S2 | First-seen, clock line and techniques |
| S3 | Validation from evidence |
| S4 | Claim check of the assistant ranking, claim and message |
| S5 | SOC entries per validated path |

**Tips.** `python3 engine/kr.py sql "select * from Exposures"` then apply PriorityMethod to every row. The assistant's owner message states an SLA nobody agreed. One validation run failed for a reason unrelated to the exposure.

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Timed rehearsal 1 | `python3 engine/kr.py start AMB-05 --form R1` | `work/AMB-05-R1/answers.json` |
| R2 | Timed rehearsal 2 | `python3 engine/kr.py start AMB-05 --form R2` | `work/AMB-05-R2/answers.json` |
| R3 | The practice Final Practical | `python3 engine/kr.py start AMB-05 --form R3` | `work/AMB-05-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## How the checks work

Each form has two critical rows and five scored rows, the same 95-point shape as the practice Final Practicals in the book (76 of 95 with both critical rows met). The grader holds the practice keys; they are never in this repository.

## Working in the lab

```bash
python3 engine/kr.py start AMB-05 --form P     # or --form P2 for the combined case
python3 engine/kr.py tables                 # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                   # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

## Submit and attach to the LMS

`submit` saves `results/AMB-05-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **AMB-05 Practice Final Practical** assignment in the LMS (ungraded) only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
