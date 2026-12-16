# Indigo 00: Start: hands-on lab guide

KESTREL program, Volume 3 (Indigo). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice** (form P): every check shows met or not met and a hint. Start it with `python3 engine/kr.py start IND-00 --form P`.

The graded Final Practicals are part of the Indigo Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Indigo 00: Start has no hands-on lab; the practical alternative is a short **orientation drill** that proves your lab workspace works and warms you up for the Indigo labs. Read the `ShiftHandover` table (a fictional shift handover), answer five questions and submit. Your Right Seat Profile and Work Style Profile are done in the LMS and reviewed in the orientation interview (evaluator-scored row).

## 2. Primary training tasks this lab covers

- **IND-00-T1**: Orientation and readiness
- **IND-00-T2**: Right Seat Profile: aptitude and role fit
- **IND-00-T3**: Work Style Profile

## 3. What you hand in

Everything goes in `work/IND-00/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `tool_check` | IND-00-T1 | C1 | Object: python_version, started_form (P or A), tables_loaded (number of tables kr tables showed). |
| `high_severity_count` | IND-00-T1 | C2 | How many items have Severity High. |
| `open_items` | IND-00-T1 | C2 | Item ids still open. |
| `top_category` | IND-00-T1 | S1 | The category with the most items. |
| `query_used` | IND-00-T1 | S2 | The kr sql command you used for the open items (paste it). |
| `placement_reflection` | IND-00-T2 | S3 | Two or three sentences: what you expect to find easy and hard in this track (25+ words). |
| `minutes_spent` | IND-00-T1 | S4 | Minutes spent (number). |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Lab workspace is working (the IND-00-T1 readiness check) | Workspace started, data loaded, answers file submitted. |
| C2 (critical) | Readiness answers are correct (IND-00-T1) | The data questions are answered correctly. |
| S1 | Reading the data | Scored by the grader checks |
| S2 | Using the tools | Scored by the grader checks |
| S3 | Reflection on fit | Scored by the grader checks |
| S4 | Time on task | Scored by the grader checks |
| S5 | Orientation interview (instructor observed) | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- This course has its practice built into the Final Practical form.

## 6. Working in the lab

```bash
python3 engine/kr.py start IND-00 --form P   # set up data and an answers file
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** This drill is a dress rehearsal for every later lab: start, look at the data, answer, check, submit.

## 7. Submit and attach to the LMS

`submit` saves `results/IND-00-<form>_score_report.md` and `.json`. Download both and upload them to the **IND-00 Practice Final Practical** assignment in the LMS if your instructor asks for it. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
