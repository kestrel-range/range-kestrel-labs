# Slate 05: Pipeline Assurance: hands-on lab guide

KESTREL program, Volume 2 (Slate). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice** (form P): every check shows met or not met and a hint. Start it with `python3 engine/kr.py start SLT-05 --form P`.

The graded Final Practicals are part of the Slate Final Evaluation, which staff run in person. They are not in this repository.

## 1. The scenario

Northwind Freight (fictional) ships its dispatch portal through an Azure DevOps-style pipeline (`PipelineToday`) that has no security gates and releases even when checks fail. The repository (`RepoSearch`), dependencies (`Dependencies`) and container recipe (`Dockerfile`) have defects. Bring the pipeline to `PipelineStandard` so failures block release, then find and correct the secrets, vulnerable dependencies and the weak image.

## 2. Primary training tasks this lab covers

- **SLT-05-T1**: Integrate required security controls into CI/CD so failures block release
- **SLT-05-T2**: Identify and correct vulnerable or exposed secrets, dependencies, and images

## 3. What you hand in

Everything goes in `work/SLT-05/answers.json`. Each field below belongs to a primary training task and a scoring row.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `pipeline` | SLT-05-T1 | C1 | Object: stages (ordered list), gates (object: secret_scan, dependency_scan, image_scan each with enabled and blocking), on_gate_failure. |
| `injected_defect_run` | SLT-05-T1 | S2 | Object: defect_type, build_result (failed/passed), release_blocked (yes/no) from your test run. |
| `corrected_run` | SLT-05-T1 | S2 | Object: build_result, release_blocked after correction. |
| `secrets_found` | SLT-05-T2 | C2 | Objects: file, line. Only real secrets. |
| `secrets_remediation` | SLT-05-T2 | S3 | Objects: file, action (rotate and move to vault), rotated (yes/no). |
| `dependency_fixes` | SLT-05-T2 | S4 | Objects: package, from_version, to_version. |
| `image_fixes` | SLT-05-T2 | S4 | Object: base_image, user, debug_env (removed yes/no). |

## 4. How it is scored

Critical rows are 25 points each, all or nothing. Scored rows are 0, 3, 6 or 9. The grader checks your answers against a key it holds (never in this repository) and issues a signed score report. These are the rows of this chapter's practice Final Practical; the graded one uses the same kind of rows.

| Row | Criterion | Standard |
|---|---|---|
| C1 (critical) | Required controls run on each build; failures block release (SLT-05-T1) | Required controls run on each build; a failing control blocks release. |
| C2 (critical) | Vulnerable or exposed items identified and corrected (SLT-05-T2) | Vulnerable or exposed secrets, dependencies, and images identified and corrected. |
| S1 | Control coverage | Scored by the grader checks |
| S2 | Fail-closed behavior | Scored by the grader checks |
| S3 | Secrets handling | Scored by the grader checks |
| S4 | Dependencies and images | Scored by the grader checks |
| S5 | Cumulative front-line quality | Scored by the evaluator in the LMS |

## 5. Practice exercises in the course

Run these on the practice form (P). `python3 engine/kr.py submit --learner <you> --task <TASK-ID>` shows met or not met and a hint for each check of that task. To work it the way a Final Practical runs, add `--no-hints`: `check` then shows only what is missing.

- **SLT-05-T1-P1** (135 min): Add required controls to the lab pipeline
- **SLT-05-T1-P2** (135 min): Prove failures block release
- **SLT-05-T2-P1** (135 min): Find and correct secrets and vulnerable dependencies
- **SLT-05-T2-P2** (135 min): Correct container image findings and confirm
- **SLT-05-P1** (195 min): Integrated scenario with front-line tasks (triage, exposure handling, infrastructure and sensor checks)
- **SLT-05-P2** (135 min): Rubric walk-through: score a sample SLT-05 work product
- **SLT-05-P3** (180 min): Timed rehearsal 1: Pipeline Assurance
- **SLT-05-P4** (90 min): Coached clinic lab: fix your open defects
- **SLT-05-P5** (180 min): Timed rehearsal 2: Pipeline Assurance

## 6. Working in the lab

```bash
python3 engine/kr.py start SLT-05 --form P   # set up data and an answers file
python3 engine/kr.py tables                        # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                          # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

**Tips.** Fail closed: a control that warns but does not block is not a control. Not every match for the word password is a secret; read the line.

## 7. Submit and attach to the LMS

`submit` saves `results/SLT-05-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **SLT-05 Practice Final Practical** assignment in the LMS only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
