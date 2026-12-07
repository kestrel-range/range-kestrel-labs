# Slate 04: Platform Watch: hands-on lab guide

KESTREL program, Volume 2 (Slate). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one practice form, P, plus three rehearsal sets (R1, R2 and R3, below):

| Form | What it is | Start it with | Your answers file |
|---|---|---|---|
| P | The chapter practice scenario | `python3 engine/kr.py start SLT-04 --form P` | `work/SLT-04/answers.json` |

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Forms R1, R2 and R3 give you fresh data for the timed rehearsals and the practice Final Practical, with no hints (see below).

The graded Final Practicals are part of the Slate Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Northwind Freight (fictional) runs its dispatch platform in an Azure subscription. `AzureActivity` shows a quiet baseline and, on the incident day, malicious control-plane activity. `PostureFindings`, `PostureConfig` and `PostureStandard` describe the tenant. Identify and scope the activity, correct the configuration to the standard in a corrected config object, and confirm the posture re-check is clean.

## 2. Primary training tasks this lab covers

- **SLT-04-T1**: Monitor and investigate cloud control-plane and workload activity
- **SLT-04-T2**: Correct cloud misconfigurations and IAM exposure

## 3. What you hand in

Everything goes in `work/SLT-04/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `malicious_operations` | SLT-04-T1 | C1 | The operations the intruder performed (OperationName values). |
| `actor` | SLT-04-T1 | C1 | Object: identity, source_ip. |
| `control_plane_summary` | SLT-04-T1 | S1 | What the activity did in order (40+ words). |
| `workload_findings` | SLT-04-T1 | S2 | Objects: resource, finding, evidence (from activity or config). |
| `corrected_config` | SLT-04-T2 | C2 | Your corrected PostureConfig: nested object with the same keys as PostureConfig (for example st_exports.min_tls). |
| `iam_changes` | SLT-04-T2 | S3 | Objects: principal, change, reason. |
| `recheck_findings_count` | SLT-04-T2 | S4 | Number of findings open after your re-check (0 when clean). |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Malicious activity identified and scoped (SLT-04-T1) | Malicious control-plane and workload activity identified and scoped. |
| C2 (critical) | Findings corrected and confirmed by posture re-check (SLT-04-T2) | Findings corrected; posture re-check shows no new findings. |
| S1 | Control-plane investigation | Scored by the grader checks |
| S2 | Workload investigation | Scored by the grader checks |
| S3 | IAM and misconfiguration correction | Scored by the grader checks |
| S4 | Posture verification | Scored by the grader checks |
| S5 | Cumulative front-line quality | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **SLT-04-T1-P1** (180 min): Investigate injected control-plane activity
- **SLT-04-T1-P2** (180 min): Correlate workload activity with the control-plane finding
- **SLT-04-T2-P1** (180 min): Correct misconfigurations and IAM exposure
- **SLT-04-T2-P2** (180 min): Confirm with a posture re-check
- **SLT-04-P1** (180 min): Integrated scenario with front-line tasks (triage, exposure handling, infrastructure and sensor checks)
- **SLT-04-P2** (180 min): Rubric walk-through: score a sample SLT-04 work product
- **SLT-04-P3** (180 min): Timed rehearsal 1: Platform Watch
- **SLT-04-P4** (180 min): Coached clinic lab: fix your open defects
- **SLT-04-P5** (180 min): Timed rehearsal 2: Platform Watch

## Forms R1, R2 and R3: rehearsals and the practice Final Practical

These three forms are the same kind of case as form P, on data you have not seen: different hosts, accounts, addresses and answers. Use them under Final Practical conditions: on your own, within the time in the book, with no hints. The tool runs them with no hints: `check` shows only which fields are missing, and `submit` shows met or not met for each check, with no feedback text and no hints. The score report still shows the points for each row.

| Form | Use it for | Start it with | Your answers file |
|---|---|---|---|
| R1 | Timed rehearsal 1 | `python3 engine/kr.py start SLT-04 --form R1` | `work/SLT-04-R1/answers.json` |
| R2 | Timed rehearsal 2 | `python3 engine/kr.py start SLT-04 --form R2` | `work/SLT-04-R2/answers.json` |
| R3 | The practice Final Practical | `python3 engine/kr.py start SLT-04 --form R3` | `work/SLT-04-R3/answers.json` |

The answer fields are the ones in the form P table above. Start each form once; `--reset` gives you a clean answers file if you need to begin again.

## 6. Working in the lab

```bash
python3 engine/kr.py start SLT-04 --form P   # set up data and an answers file (or --form R1, R2 or R3)
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** Start from the foreign caller address and follow what it changed; every change it made is a finding to correct. Your corrected_config uses the same keys as PostureConfig.

## 7. Submit and attach to the LMS

`submit` saves `results/SLT-04-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **SLT-04 Practice Final Practical** assignment in the LMS only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
