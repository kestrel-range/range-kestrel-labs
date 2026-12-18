# Indigo 08: Leadership Record: hands-on lab guide

KESTREL program, Volume 3 (Indigo). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one practice form, P, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The chapter practice scenario | `python3 engine/kr.py start IND-08 --form P` | `work/IND-08/answers.json` |

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below).

The graded Final Practicals are part of the Indigo Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Indigo practical alternative. IND-08 is a leadership record, not a lab: the practical is a portfolio of six entries (one per leadership task) backed by an evidence list, plus a development plan. The grader checks completeness and evidence accuracy; an evaluator reviews the quality of each entry (rows marked evaluator) with the scoring form.

## 2. Primary training tasks this lab covers

- **LDR-1**: Advise leaders on risk
- **LDR-2**: Direct and prioritize work by business impact
- **LDR-3**: Manage escalation and the shared operating picture
- **LDR-4**: Protect evidence
- **LDR-5**: Develop people
- **LDR-6**: Keep reporting and qualification records

## 3. What you hand in

Everything goes in `work/IND-08/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `entries` | LDR-1 | C1 | Six objects, one per LDR task: task, situation, action, outcome, evidence_id. |
| `evidence_register` | LDR-4 | C2 | Objects: record_id, sha256_first16, date (copy from EvidenceList). |
| `development_plan` | LDR-5 | S4 | Object: person_role, strength, gap, action, review_date. |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Every leadership record entry is complete and evidenced (LDR-1 to LDR-6) | Six entries, each with situation, action, outcome and evidence. |
| C2 (critical) | Evidence handling and reporting records are accurate (LDR-4, LDR-6) | Hashes and dates match the evidence list. |
| S1 | Risk advice quality (LDR-1) | Scored by the grader checks |
| S2 | Prioritization by business impact (LDR-2) | Scored by the grader checks |
| S3 | Escalation and operating picture (LDR-3) | Scored by the grader checks |
| S4 | Development of people (LDR-5) | Scored by the grader checks |
| S5 | Evaluator review of the record (evaluator observed) | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- This course has its practice built into the Final Practical form.

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Rehearsal 1 | `python3 engine/kr.py start IND-08 --form R1` | `work/IND-08-R1/answers.json` |
| R2 | Rehearsal 2 | `python3 engine/kr.py start IND-08 --form R2` | `work/IND-08-R2/answers.json` |
| R3 | Practice Final Practical | `python3 engine/kr.py start IND-08 --form R3` | `work/IND-08-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## 6. Working in the lab

```bash
python3 engine/kr.py start IND-08 --form P   # set up data and an answers file (or --form R1, R2 or R3)
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** Use fictional or lab situations only. Every entry cites a RecordId from EvidenceList; copy hashes and dates exactly.

## 7. Submit and attach to the LMS

`submit` saves `results/IND-08-<form>_score_report.md` and `.json`. Download both and upload them to the **IND-08 Practice Final Practical** assignment in the LMS if your instructor asks for it. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
