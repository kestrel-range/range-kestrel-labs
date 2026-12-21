# Indigo 06: Data Pipelines: hands-on lab guide

KESTREL program, Volume 3 (Indigo). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one practice form, P, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The chapter practice scenario | `python3 engine/kr.py start IND-06 --form P` | `work/IND-06/answers.json` |

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below).

The graded Final Practicals are part of the Indigo Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Northwind Freight (fictional) firewalls write two different log formats into one raw feed (`RawFirewall`): pipe-delimited with a local timestamp, and semicolon key-value with a different timestamp and lower-case actions. The feed also has exact duplicates, blank lines and malformed rows. Build a small pipeline (any language; Python is installed) that ingests, normalizes and validates it, then answer the SOC question about remote desktop denials.

## 2. Primary training tasks this lab covers

- **IND-06-T1**: Build data pipelines for security telemetry
- **IND-06-T2**: Analyze security data and report findings

## 3. What you hand in

Everything goes in `work/IND-06/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `normalized_rows` | IND-06-T1 | C1 | Your pipeline output: every valid, de-duplicated event as [timestamp ISO-8601 Z, src, dst, dst_port, ALLOW|DENY]. |
| `validation` | IND-06-T1 | S2 | Object: rows_in, rows_out, duplicates_removed, rejected (counts from your pipeline). |
| `pipeline_design` | IND-06-T1 | S1 | Object: stages (list), idempotent (yes/no), failure_handling (text). |
| `top_rdp_deny_sources` | IND-06-T2 | C2 | The three source IPs with most DENY events to port 3389, most first. |
| `deny_percent` | IND-06-T2 | C2 | Percent of normalized events that are DENY, one decimal. |
| `method` | IND-06-T2 | S3 | How you got the answers: steps, filters, handling of duplicates (30+ words). |
| `findings_report` | IND-06-T2 | S4 | Findings for the SOC: what the data says, limits, next step (60+ words). |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Data ingested, normalized, and validated (IND-06-T1) | Pipeline ingests, normalizes, and validates the required data. |
| C2 (critical) | Analysis answers the stated question with data-supported findings (IND-06-T2) | Analysis answers the stated question; findings supported by the data. |
| S1 | Pipeline design | Scored by the grader checks |
| S2 | Validation rigor | Scored by the grader checks |
| S3 | Analytic method | Scored by the grader checks |
| S4 | Findings quality | Scored by the grader checks |
| S5 | Cumulative quality | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **IND-06-T1-P1** (180 min): Build and validate a telemetry pipeline
- **IND-06-T2-P1** (180 min): Answer a stated analytic question from prepared data
- **IND-06-T2-P2** (180 min): Pipeline-plus-analysis integrated practice
- **IND-06-T1-P2** (180 min): Fix a pipeline losing late events, duplicating retries and failing on schema drift
- **IND-06-T2-P3** (180 min): Answer a leadership question with baselines, a confounder check and supported findings
- **IND-06-P1** (180 min): Integrated scenario with front-line and incident responders tasks (triage, incident response and forensics, cloud, automation, emulation)
- **IND-06-P2** (180 min): Timed rehearsal 1: Data Pipelines
- **IND-06-P3** (180 min): Coached clinic lab: fix your open defects
- **IND-06-P4** (180 min): Timed rehearsal 2: Data Pipelines

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Rehearsal 1 | `python3 engine/kr.py start IND-06 --form R1` | `work/IND-06-R1/answers.json` |
| R2 | Rehearsal 2 | `python3 engine/kr.py start IND-06 --form R2` | `work/IND-06-R2/answers.json` |
| R3 | Practice Final Practical | `python3 engine/kr.py start IND-06 --form R3` | `work/IND-06-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## 6. Working in the lab

```bash
python3 engine/kr.py start IND-06 --form P   # set up data and an answers file (or --form R1, R2 or R3)
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** Write the parser first and count what you reject. A pipeline you cannot rerun is a script, not a pipeline. Output rows in the exact column order shown in the field help.

## 7. Submit and attach to the LMS

`submit` saves `results/IND-06-<form>_score_report.md` and `.json`. Download both and upload them to the **IND-06 Practice Final Practical** assignment in the LMS if your instructor asks for it. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
