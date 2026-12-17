# KESTREL training range

Author: Paul Gault.

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/kestrel-range/range-kestrel-labs?quickstart=1)

Hands-on labs for every course of the KESTREL program. One repository, one learner tool (`engine/kr.py`), one grader. Each course has a pack in `packs/<CODE>/`: fictional seeded data, a lab guide, an answers template and an auto-checked scoring key held only on the grader.

All names, hosts, accounts, addresses and events are fictional. No real organization data and no controlled or sensitive information. All labs run in the Azure cloud lab.

## Start, on your own GitHub account

Codespaces hours are billed to the person who creates the workspace, and you use your own free monthly hours. Do this:

1. Accept the invitation to this private repository with the GitHub account you will work in (a personal account; managed user accounts cannot use Codespaces).
2. Open the lab link in your LMS course. It starts a Codespaces workspace on **your** account from this repository (you do not need to fork it). The first start takes a few minutes. If you use the badge above instead of the LMS link, you get the default **2-core** workspace.
3. In the terminal: `python3 engine/kr.py list`, then `python3 engine/kr.py start <CODE> --form P` for practice. Your LMS lab item names the form to use (P, P2, R1, R2 or R3).
4. Read `packs/<CODE>/LAB_GUIDE.md`, work in `work/<CODE>/answers.json` (for a second practice form such as P2, `work/<CODE>-P2/answers.json`), then `python3 engine/kr.py check` and `python3 engine/kr.py submit --learner <LMS username>`.
5. Practice form **P** shows met or not met and a hint for each check. **Every lab in this repository is practice only.** Form P is the chapter's practice scenario; form P2, where a pack has it, is the chapter's combined case (one realistic case that brings the chapter's skills together with Chapter 1K). Both show met or not met and a hint for each check and have no attempt limit. Forms **R1** and **R2** (the timed rehearsals) and **R3** (the practice Final Practical) are new data of the same kind as form P, run under Final Practical conditions: **no hints**. `check` shows only what is missing and `submit` shows met or not met per check, with no feedback text and no hints. Any form can run that way with `--no-hints` on `start`, `check` or `submit`, or with `export KR_NO_HINTS=1`. The graded Final Practicals for every track are part of that track's Final Evaluation, run in person by staff in a separate lab, never from this repository. Keep the files in `results/`; download the score report and upload it to the LMS practice assignment if your instructor asks for it.

Stop the workspace when you finish (Codespaces menu, Stop Current Codespace) so it does not keep using your hours.

## Workspaces and hours

The default workspace is **light**: 2 cores, 8 GB, Python and `kr sql`. Free personal accounts get 120 core-hours a month, which is about 60 hours on this machine.

These packs need the **kql** workspace (4 cores, 16 GB, Microsoft Kusto emulator). Use the LMS link, which selects it, or add `devcontainer_path=.devcontainer/kql/devcontainer.json` to the Codespaces URL. A 4-core hour uses 4 core-hours (about 30 hours in the free monthly allowance).

| Pack | Why 4 cores |
|---|---|
| IND-02, IND-04, IND-05 | Hunt and detection work in the Kusto emulator |
| SLT-01 | Operations foundations queries in the Kusto emulator |
| AMB-01, AMB-02 | Assessment queue work in the Kusto emulator |

Starting a kql workspace accepts the license of the Microsoft Kusto emulator container (`ACCEPT_EULA=Y`; see https://learn.microsoft.com/en-us/azure/data-explorer/kusto-emulator-overview). `kr sql` works in both workspaces.

The grader is on a free plan and sleeps after about 15 minutes idle. The first submit can take a minute; wait and try again if it does not answer at once.

## If something doesn't work

Run `python3 engine/kr.py selftest` first. It checks the lab tools with built-in data that belongs to no course, so it never shows an answer.

| What you see | What to do |
|---|---|
| KQL emulator not ready (the Kusto emulator is not answering) | It needs about a minute after the workspace starts. Run the start command again. Meanwhile `kr sql` works on the same data. |
| SQL error: ... | The command stops with an error status. Check the table and column names with `kr tables`, then run it again. |
| Counts or sorting look wrong | Run `kr selftest`. If it reports a problem, copy its output and send it to your instructor or the LMS help page. |
| submit takes a long time | The grader sleeps when idle. Wait a minute and run submit again. |

## Layout

| Path | What it is |
|---|---|
| `engine/kr.py` | Learner tool: start, tables, sql, query (KQL), check, submit, selftest |
| `packs/<CODE>/` | Lab guide, answers template(s), `pack.json`, `data/P` (and `data/P2`, `data/R1` to `data/R3` where the pack has them), LMS link snippet |
| `.devcontainer/` | Default 2-core `devcontainer.json`, plus `kql` and `light` definitions |
| `lms/links.csv` | Lab link per course for the LMS link-out items |

The grader, answer keys, model solutions and test suite are not in this repository. `kr submit` sends your answers to the grading service and shows the result.
