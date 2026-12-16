# Indigo 01: Foundations: hands-on lab guide

KESTREL program, Volume 3 (Indigo). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice** (form P): every check shows met or not met and a hint. Start it with `python3 engine/kr.py start IND-01 --form P`.

The graded Final Practicals are part of the Indigo Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Northwind Freight (fictional) is under active intrusion on five fronts (`Incidents`). You lead a role-played team: Amber (triage, sensors, exposure) and Slate (incident response, cloud). Capacity is in `TeamCapacity`.

Decide the order by business impact, task each incident to the right team, check the work products that come back (`WorkProducts`, `WorkProductDetail`), keep the common operating picture current and deliver a five-minute brief to leadership.

## 2. Primary training tasks this lab covers

- **IND-01-T1**: Profile and fit review
- **IND-01-T2**: Threat-informed analysis and the leadership brief
- **IND-01-T3**: Direct Amber and Slate tasks

## 3. What you hand in

Everything goes in `work/IND-01/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `priority_order` | IND-01-T3 | S1 | Incident IDs, highest priority first (business impact decides). |
| `tasking_log` | IND-01-T3 | C2 | Objects: incident, team (Amber triage / Amber sensor care / Amber exposure handling / Slate incident response / Slate cloud response), priority (1 = first), t (minute), instruction. |
| `work_product_defects` | IND-01-T3 | S3 | Work product IDs you checked and found defective. |
| `cop` | IND-01-T3 | S4 | Common operating picture: object with t and summary strings. |
| `brief` | IND-01-T2 | C1 | Five-minute leadership brief, 90 to 260 words, bottom line first. |
| `threat_context` | IND-01-T2 | C1 | ATT&CK technique IDs behind the top two incidents. |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Leadership brief meets the IND-01-T2 standard | Brief delivered within the time limit; states operational risk, priorities, and decisions required; every claim consistent with the readiness data. |
| C2 (critical) | Amber and Slate tasks directed to standard (IND-01-T3) | All scenario tasks assigned, prioritized by business impact, and each work product checked and meeting its rubric standard. |
| S1 | Prioritization rationale | Scored by the grader checks |
| S2 | Tasking clarity | Scored by the grader checks |
| S3 | Verification of work products | Scored by the grader checks |
| S4 | Common operating picture | Scored by the grader checks |
| S5 | Amber and Slate task quality (cumulative) | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **IND-01-T3-P1** (120 min): Cloud lab orientation and SOC toolset walkthrough
- **IND-01-T2-P1** (150 min): Readiness brief practice: business scenario with readiness data
- **IND-01-T3-P2** (240 min): Mixed scenario: direct Amber and Slate tasks

## 6. Working in the lab

```bash
python3 engine/kr.py start IND-01 --form P   # set up data and an answers file
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** Impact decides the order, not noise. Read every work product detail; a clean-looking product can still be wrong, and a flagged one that is fine costs you points.

## 7. Submit and attach to the LMS

`submit` saves `results/IND-01-<form>_score_report.md` and `.json`. Download both and upload them to the **IND-01 Practice Final Practical** assignment in the LMS if your instructor asks for it. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
