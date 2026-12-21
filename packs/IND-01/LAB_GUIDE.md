# Indigo 01: Foundations: hands-on lab guide

KESTREL program, Volume 3 (Indigo). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one practice form, P, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The chapter practice scenario | `python3 engine/kr.py start IND-01 --form P` | `work/IND-01/answers.json` |

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below).

The graded Final Practicals are part of the Indigo Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Northwind Freight (fictional) is under active intrusion on five fronts (`Incidents`). You lead a role-played team: front-line (triage, sensors, exposure) and incident responders (incident response, cloud). Capacity is in `TeamCapacity`.

Decide the order by business impact, task each incident to the right team, check the work products that come back (`WorkProducts`, `WorkProductDetail`), keep the common operating picture current and deliver a five-minute brief to leadership.

## 2. Primary training tasks this lab covers

- **IND-01-T1**: Profile and fit review
- **IND-01-T2**: Threat-informed analysis and the leadership brief
- **IND-01-T3**: Direct front-line and incident responders tasks

## 3. What you hand in

Everything goes in `work/IND-01/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `priority_order` | IND-01-T3 | S1 | Incident IDs, highest priority first (business impact decides). |
| `tasking_log` | IND-01-T3 | C2 | Objects: incident, team (Front-line triage / Front-line sensor care / Front-line exposure handling / Incident Responders incident response / Incident Responders cloud response), priority (1 = first), t (minute), instruction. |
| `work_product_defects` | IND-01-T3 | S3 | Work product IDs you checked and found defective. |
| `cop` | IND-01-T3 | S4 | Common operating picture: object with t and summary strings. |
| `brief` | IND-01-T2 | C1 | Five-minute leadership brief, 90 to 260 words, bottom line first. |
| `threat_context` | IND-01-T2 | C1 | ATT&CK technique IDs behind the top two incidents. |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Leadership brief meets the IND-01-T2 standard | Brief delivered within the time limit; states operational risk, priorities, and decisions required; every claim consistent with the readiness data. |
| C2 (critical) | Front-line and incident responders tasks directed to standard (IND-01-T3) | All scenario tasks assigned, prioritized by business impact, and each work product checked and meeting its rubric standard. |
| S1 | Prioritization rationale | Scored by the grader checks |
| S2 | Tasking clarity | Scored by the grader checks |
| S3 | Verification of work products | Scored by the grader checks |
| S4 | Common operating picture | Scored by the grader checks |
| S5 | Front-line and incident responders task quality (cumulative) | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **IND-01-T3-P1** (120 min): Cloud lab orientation and SOC toolset walkthrough
- **IND-01-T2-P1** (150 min): Readiness brief practice: business scenario with readiness data
- **IND-01-T3-P2** (240 min): Mixed scenario: direct front-line and incident responders tasks

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Rehearsal 1 | `python3 engine/kr.py start IND-01 --form R1` | `work/IND-01-R1/answers.json` |
| R2 | Rehearsal 2 | `python3 engine/kr.py start IND-01 --form R2` | `work/IND-01-R2/answers.json` |
| R3 | Practice Final Practical | `python3 engine/kr.py start IND-01 --form R3` | `work/IND-01-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## 6. Working in the lab

```bash
python3 engine/kr.py start IND-01 --form P   # set up data and an answers file (or --form R1, R2 or R3)
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** Impact decides the order, not noise. Read every work product detail; a clean-looking product can still be wrong, and a flagged one that is fine costs you points.

## 7. Submit and attach to the LMS

`submit` saves `results/IND-01-<form>_score_report.md` and `.json`. Download both and upload them to the **IND-01 Practice Final Practical** assignment in the LMS if your instructor asks for it. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
