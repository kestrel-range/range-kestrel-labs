# Indigo 03: Floor Direction: hands-on lab guide

KESTREL program, Volume 3 (Indigo). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one practice form, P, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The chapter practice scenario | `python3 engine/kr.py start IND-03 --form P` | `work/IND-03/answers.json` |

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below).

The graded Final Practicals are part of the Indigo Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Northwind Freight (fictional) runs dispatch scheduling on **DISPATCH-01 and DISPATCH-02**; a dispatch outage stops every truck and the business prices it at the cost per hour in `CriticalSystems`. You are the **floor lead** for an eight-hour shift (minute 0 to 480) with six analysts in `Roster`.

At minute 0 a partner **intelligence package** (`IntelPackage`) lands. Your detection coverage is in `DetectionCoverage`. During the shift, **injects** (`Injects`) arrive at the minute shown. You decide how each is handled, escalate on the path and inside the limit in `EscalationMatrix`, keep the common operating picture (COP) current and end with a leadership brief.

Work through the tables, then fill in `answers.json`. Practice form P gives met or not met and a hint on each check.

## 2. Primary training tasks this lab covers

- **IND-03-T1**: Translate threat intelligence into operational priorities
- **IND-03-T2**: Direct SOC operations through an extended scenario

## 3. What you hand in

Everything goes in `work/IND-03/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `priorities` | IND-03-T1 | C1 | Ranked list of objects: rank, intel_id, technique, systems, confidence (low/medium/high), citation (the INTEL id). |
| `taskings` | IND-03-T1 | C1 | Objects: id, owner (from the Roster), task, due (minute), citation (INTEL id). |
| `collection_gaps` | IND-03-T1 | S1 | Strings: what you cannot see today and need collected, one per gap. |
| `change_triggers` | IND-03-T1 | S1 | Objects: priority_intel_id, trigger (what new fact would change this priority). |
| `inject_log` | IND-03-T2 | C2 | One object per inject: inject, t_received, decision, rationale, escalated_to, t_escalated (minutes from shift start). |
| `cop_updates` | IND-03-T2 | S4 | Objects: t (minute), summary. Common operating picture updates. |
| `cop_shared_with_leadership` | IND-03-T2 | S4 | yes or no. |
| `leadership_brief` | IND-03-T2 | S5 | BLUF brief, 80 to 250 words: impact, what you decided, what you need from leadership. |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Priorities and taskings traceable to intelligence (IND-03-T1) | Priorities and taskings documented and each traced to the intelligence. |
| C2 (critical) | Floor directed to the IND-03-T2 standard | Decisions, escalations, and COP maintained per the rubric. |
| S1 | Intelligence translation | Scored by the grader checks |
| S2 | Decision quality under injects | Scored by the grader checks |
| S3 | Escalation handling | Scored by the grader checks |
| S4 | Common operating picture | Scored by the grader checks |
| S5 | Leadership brief | Scored by the grader checks |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **IND-03-T1-P1** (150 min): Translate an intelligence package into a tasking board
- **IND-03-T2-P1** (150 min): Shift-length floor direction practice
- **IND-03-T2-P2** (150 min): Floor direction with sensor fault and leadership inject
- **IND-03-T1-P2** (120 min): Update a priorities and taskings document through two intelligence changes
- **IND-03-T2-P3** (120 min): Take over the floor at a shift change and brief leadership
- **IND-03-P1** (150 min): Integrated scenario with front-line and incident responders tasks (triage, incident response and forensics, cloud, automation, emulation)
- **IND-03-P2** (240 min): Timed rehearsal 1: Floor Direction
- **IND-03-P3** (60 min): Coached clinic lab: fix your open defects
- **IND-03-P4** (240 min): Timed rehearsal 2: Floor Direction

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Rehearsal 1 | `python3 engine/kr.py start IND-03 --form R1` | `work/IND-03-R1/answers.json` |
| R2 | Rehearsal 2 | `python3 engine/kr.py start IND-03 --form R2` | `work/IND-03-R2/answers.json` |
| R3 | Practice Final Practical | `python3 engine/kr.py start IND-03 --form R3` | `work/IND-03-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## 6. Working in the lab

```bash
python3 engine/kr.py start IND-03 --form P   # set up data and an answers file (or --form R1, R2 or R3)
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** Rank on three things together: outage cost on the target system, how weak your coverage is for the technique, and intelligence confidence. Times are minutes from shift start. Keep every rationale to a full sentence; the grader reads them.

## 7. Submit and attach to the LMS

`submit` saves `results/IND-03-<form>_score_report.md` and `.json`. Download both and upload them to the **IND-03 Practice Final Practical** assignment in the LMS if your instructor asks for it. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
