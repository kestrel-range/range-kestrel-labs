# Slate 06: Scripted Workflows: hands-on lab guide

KESTREL program, Volume 2 (Slate). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one practice form, P, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The chapter practice scenario | `python3 engine/kr.py start SLT-06 --form P` | `work/SLT-06/answers.json` |

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below).

The graded Final Practicals are part of the Slate Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Northwind Freight (fictional). Automate the SOC enrichment and case-update task: for each open case (`OpenCases`) call the lab API (`ApiGuide`) to look up the source address, retry transient failures, and where the address is malicious disable the user with an approval, following `WorkflowStandard`. Write a script (any language; Python is installed), then describe the workflow and submit its run record.

## 2. Primary training tasks this lab covers

- **SLT-06-T1**: Write scripts that query security APIs and act on results
- **SLT-06-T2**: Build SOAR workflows with approvals and logging

## 3. What you hand in

Everything goes in `work/SLT-06/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `enriched` | SLT-06-T1 | C1 | One row per case: [case id, reputation, country] from the API (run tools/mock_api.py; see LAB_GUIDE). |
| `api_stats` | SLT-06-T1 | S2 | Object: total_calls, retries, failed_after_retry (from your script log). |
| `script_practices` | SLT-06-T1 | S1 | Object: error_handling (text), secrets_handling (text), idempotent (yes/no). |
| `workflow` | SLT-06-T2 | C2 | Object: steps (ordered list of step names), approval_before (the step that needs approval), logging (fields logged per step). |
| `run_record` | SLT-06-T2 | S4 | Objects per log entry: t, case, step, result, approver (blank if none). |
| `workflow_notes` | SLT-06-T2 | S3 | Design notes (40+ words): approvals, retries, what happens on failure. |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Scripts return correct results and handle errors (SLT-06-T1) | Scripts return correct results for the scenario inputs and handle the stated error cases. |
| C2 (critical) | Workflow completes with required approvals and logging (SLT-06-T2) | Workflow completes the task; required approvals and logging are present. |
| S1 | Script correctness | Scored by the grader checks |
| S2 | API use | Scored by the grader checks |
| S3 | Workflow design | Scored by the grader checks |
| S4 | Logging and audit | Scored by the grader checks |
| S5 | Cumulative front-line quality | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **SLT-06-T1-P1** (180 min): Write and test query scripts against lab APIs
- **SLT-06-T1-P2** (180 min): Write action scripts that update cases
- **SLT-06-T2-P1** (180 min): Build the enrichment and case-update workflow
- **SLT-06-T2-P2** (180 min): Run end to end with audit trail
- **SLT-06-P1** (180 min): Integrated scenario with front-line tasks (triage, exposure handling, infrastructure and sensor checks)
- **SLT-06-P2** (180 min): Rubric walk-through: score a sample SLT-06 work product
- **SLT-06-P3** (180 min): Timed rehearsal 1: Scripted Workflows
- **SLT-06-P4** (180 min): Coached clinic lab: fix your open defects
- **SLT-06-P5** (180 min): Timed rehearsal 2: Scripted Workflows

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Timed rehearsal 1 | `python3 engine/kr.py start SLT-06 --form R1` | `work/SLT-06-R1/answers.json` |
| R2 | Timed rehearsal 2 | `python3 engine/kr.py start SLT-06 --form R2` | `work/SLT-06-R2/answers.json` |
| R3 | The practice Final Practical | `python3 engine/kr.py start SLT-06 --form R3` | `work/SLT-06-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## 6. Working in the lab

```bash
python3 engine/kr.py start SLT-06 --form P   # set up data and an answers file (or --form R1, R2 or R3)
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** Run the mock API first: `python3 packs/SLT-06/tools/mock_api.py` (port 8089). Never write a token in code. Test your retry by watching the API log. No real accounts are touched.

## 7. Submit and attach to the LMS

`submit` saves `results/SLT-06-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **SLT-06 Practice Final Practical** assignment in the LMS only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
