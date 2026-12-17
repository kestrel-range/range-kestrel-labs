# Amber 00: Start: hands-on lab guide

KESTREL program, Volume 1 (Amber). All names, hosts, accounts, addresses and events in this lab are fictional. No real organization data. All times are UTC. Author: Paul Gault.

This lab is **practice**. It has one form, P: `python3 engine/kr.py start AMB-00 --form P`. Your answers go in `work/AMB-00/answers.json`.

Form P shows met or not met and a hint for every check, and you can submit as often as you like. Nothing in this repository is graded; the graded Final Practicals are part of the Amber Final Evaluation (Chapter 8).

## Where each book exercise is practiced

| Book | Exercise | In this lab |
|---|---|---|
| Primer and Before You Begin | Read the Primer first; Before You Begin is run in person | orientation drill (form P) proves your workspace works before Chapter 1 |

Steps that need the live cloud lab consoles (Microsoft Sentinel, Defender and Entra screens, ATT&CK Navigator layer exports, partner work and role-play) are run with your instructor. This lab gives you the same kind of seeded data to analyze and checks your decisions.

## Form P: the orientation drill

### The scenario

Amber 00: Start has no hands-on lab of its own. The practical alternative is a short **orientation drill** that proves your lab workspace works before Chapter 1. Read the `ShiftHandover` table (a fictional shift handover), answer the questions and submit. Before You Begin, including your Right Seat Profile and Work Style Profile, is done in person, and the orientation interview is scored by your instructor.

### Tasks this form covers

- **AMB-00-T1**: Orientation and readiness

### What you hand in

Everything goes in `work/AMB-00/answers.json`.

| Field | Task | Row | What goes in it |
|---|---|---|---|
| `tool_check` | AMB-00-T1 | C1 | Object: python_version, started_form (P), tables_loaded (number of tables kr tables showed). |
| `high_severity_count` | AMB-00-T1 | C2 | How many items have Severity High. |
| `open_items` | AMB-00-T1 | C2 | Item ids still open. |
| `top_category` | AMB-00-T1 | S1 | The category with the most items. |
| `query_used` | AMB-00-T1 | S2 | The kr sql command you used for the open items (paste it). |
| `track_reflection` | AMB-00-T1 | S3 | Two or three sentences: what you expect to find easy and hard in this track (25+ words). |
| `minutes_spent` | AMB-00-T1 | S4 | Minutes spent (number). |

### What the checks look at

| Row | What it checks |
|---|---|
| C1 (critical) | Lab workspace is working (the AMB-00-T1 readiness check) |
| C2 (critical) | Readiness answers are correct (AMB-00-T1) |
| S1 | Reading the data |
| S2 | Using the tools |
| S3 | Reflection on the track |
| S4 | Time on task |
| S5 | Orientation interview (instructor observed) (scored by your instructor) |

**Tips.** This drill is a dress rehearsal for every later lab: start, look at the data, answer, check, submit.

## How the checks work

Each form has two critical rows and five scored rows, the same 95-point shape as the practice Final Practicals in the book (76 of 95 with both critical rows met). The grader holds the practice keys; they are never in this repository.

**S5 is scored by your instructor.** S5 (9 points) is the orientation interview. Until your instructor scores it, your report shows your auto-checked points out of 86. Both critical rows met and 76 or more shows **GO (provisional)**. 67 to 75 shows **PENDING EVALUATOR**, because S5 can still bring you to 76. Below 67 is **NO GO**.

## Your first five minutes

New to a terminal? Do this once before the drill. Nothing here is scored.

1. In the terminal, run `python3 engine/kr.py selftest`. Every line should say OK. If one says PROBLEM, send the output to your instructor.
2. Run `python3 engine/kr.py start AMB-00 --form P`, then `python3 engine/kr.py tables` to see the tables and their columns.
3. Look at a few rows: `python3 engine/kr.py sql "select * from ShiftHandover limit 3"`. The text in quotes is SQL; change the table name or the number to see more.
4. Open `work/AMB-00/answers.json` in the editor. Set `minutes_spent` to a number, such as 12 (no quotes), and save. Run `python3 engine/kr.py check`: the `minutes_spent` line now shows OK. Text answers go in double quotes, lists in square brackets.
5. When you submit, your report lands in `results/`. Find it in the file list on the left.

## Working in the lab

```bash
python3 engine/kr.py start AMB-00 --form P
python3 engine/kr.py tables                 # what data you have
python3 engine/kr.py sql "select * from <table> limit 10"
python3 engine/kr.py check                   # preflight your answers
python3 engine/kr.py submit --learner <LMS username>
```

## Submit and attach to the LMS

`submit` saves `results/AMB-00-<form>_score_report.md` and `.json`. Download both score report files (.md and .json) and upload them to the **AMB-00 Practice Final Practical** assignment in the LMS (ungraded) only if your instructor asks for them. The grader is on a free service that sleeps when idle: the first submit can take a minute.

When you finish, stop the workspace (Codespaces menu, Stop Current Codespace) so it does not use your free hours.
