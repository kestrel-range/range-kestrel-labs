# Slate 02: Incident Casework: hands-on lab guide

KESTREL program, Volume 2 (Slate). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one practice form, P, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The chapter practice scenario | `python3 engine/kr.py start SLT-02 --form P` | `work/SLT-02/answers.json` |

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below).

The graded Final Practicals are part of the Slate Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Northwind Freight (fictional). A multi-host intrusion has reached the dispatch scheduling server. Using the evidence (`Evidence`, `MemoryFindings`) and `HostInventory`, scope the affected hosts, apply containment that follows `ContainmentStandard`, document your forensic collection and build a timeline in which every entry cites evidence.

## 2. Primary training tasks this lab covers

- **SLT-02-T1**: Scope and contain an enterprise intrusion
- **SLT-02-T2**: Collect and analyze host and memory forensics

## 3. What you hand in

Everything goes in `work/SLT-02/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `affected_hosts` | SLT-02-T1 | C1 | Every host the adversary touched. |
| `containment` | SLT-02-T1 | C1 | Ordered objects: step, action, target, t, evidence_ref. Follow ContainmentStandard. |
| `scope_statement` | SLT-02-T1 | S1 | Scope: hosts, account, adversary address, time window (40+ words). |
| `forensic_collection` | SLT-02-T2 | S3 | Objects: host, artifact, method, collected_at, handler. |
| `memory_findings` | SLT-02-T2 | C2 | FindingIds that show adversary activity. |
| `timeline` | SLT-02-T2 | C2 | Chronological objects: t, event, evidence_id (an EvidenceId). |
| `containment_rationale` | SLT-02-T1 | S2 | Why you ordered the containment steps as you did (30+ words). |
| `timeline_ids` | SLT-02-T2 | C2 | Just the EvidenceIds from your timeline, in the order you listed them. |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Affected hosts identified; containment matches the scenario standard (SLT-02-T1) | Every affected host identified; containment plan matches the scenario standard and is applied. |
| C2 (critical) | Findings and timeline supported by preserved evidence (SLT-02-T2) | Findings and the timeline each cite preserved evidence that is still available in the case. |
| S1 | Scope quality | Scored by the grader checks |
| S2 | Containment decisions | Scored by the grader checks |
| S3 | Forensic collection | Scored by the grader checks |
| S4 | Timeline quality | Scored by the grader checks |
| S5 | Cumulative front-line quality | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **SLT-02-T1-P1** (180 min): Scope a multi-host intrusion from lab evidence
- **SLT-02-T1-P2** (180 min): Apply a containment plan that matches the scenario standard
- **SLT-02-T2-P1** (180 min): Collect host images and memory for in-scope hosts
- **SLT-02-T2-P2** (180 min): Produce a timeline supported by preserved evidence
- **SLT-02-P1** (180 min): Integrated scenario with front-line tasks (triage, exposure handling, infrastructure and sensor checks)
- **SLT-02-P2** (180 min): Rubric walk-through: score a sample SLT-02 work product
- **SLT-02-P3** (180 min): Timed rehearsal 1: Incident Casework
- **SLT-02-P4** (180 min): Coached clinic lab: fix your open defects
- **SLT-02-P5** (180 min): Timed rehearsal 2: Incident Casework

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Timed rehearsal 1 | `python3 engine/kr.py start SLT-02 --form R1` | `work/SLT-02-R1/answers.json` |
| R2 | Timed rehearsal 2 | `python3 engine/kr.py start SLT-02 --form R2` | `work/SLT-02-R2/answers.json` |
| R3 | The practice Final Practical | `python3 engine/kr.py start SLT-02 --form R3` | `work/SLT-02-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## 6. Working in the lab

```bash
python3 engine/kr.py start SLT-02 --form P   # set up data and an answers file (or --form R1, R2 or R3)
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** Every claim in the timeline must cite an EvidenceId; a story without evidence is a guess.

## 7. Submit and attach to the LMS

`submit` saves `results/SLT-02-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **SLT-02 Practice Final Practical** assignment in the LMS only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
