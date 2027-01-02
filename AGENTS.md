# musical-interpretability: working rules

Rules for any agent (Claude Code, Codex, Gemini and others) and for people. The rules every repo shares are in [repo-template's README](https://github.com/markreveley/repo-template#the-rules); this file adds the repo's own. `CLAUDE.md` imports this file and adds nothing. It holds only the rules in force, with their reasons: no state, no next steps and no history (repo-template R32).

## Read first

1. `README.md`: what the repo is and the table of what is where.
2. `state.md` (what is true now): where the last thread stopped. `/start` reads it; `/end` rewrites it. What to work on comes from the operator's matters, which `/start` reads, and then from the open issues in `md/issues/`, not from reading other documents. The repo keeps no list of next steps (repo-template R30).
3. The README of the experiment you are working on.

## Where things are

- `fieldwork/`: the script that runs a small group of agents, its README and, in `runs/`, a folder per run.
- `openspec/` starts with the first change to what the script does, which also writes the script's spec (repo-template R42, R44, R47).
- `md/`: every other document about the repo. `md/README.md` lists the folders; each folder's README says what is in it here and links to repo-template's rules for it.
- `LOCAL.md` (git-ignored): names of private projects, local paths, and anything else that stays on one machine. This repo is public; name no private project in any tracked file.

## Working

- Commit and push straight to `main`, without asking (repo-template R29).
- Tests: `python3 fieldwork/fieldwork.py run --fake`, a dry run with canned replies that costs nothing. Run it before pushing a change to the script.
- Archive repo: named in `LOCAL.md` (repo-template R39). Threads are archived there with `/archive-thread`, not kept in this repo (repo-template R21).
- An analysis (findings and recommendations) is written in the archive repo, not in this repo, and names the commit it read here (repo-template R34). Plans, issues, audits and test reports stay here.
- No tracked file here links into the archive repo; it links here (repo-template R40). The analysis, thread and ratified statements behind a decision, plan or change are listed there, and the agent that writes one adds its entry there (repo-template R41).

## This repo's own rules

- What a person or an agent expects from a run is written down before the run, and a changed answer goes under the first one, which stays: an expectation written afterwards can't be wrong.
- An API key goes in the shell's environment and in no file, chat or log: this repo is public.

## Exceptions to repo-template

None. A departure from one of repo-template's rules is listed here, one bullet each, opening with the rule (`- R3: ...`), then what the repo does instead and why (repo-template R38).
