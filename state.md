---
type: handoff
updated: 2027-01-01
---

# State

> What is true now, and nothing else: no history (git has it) and no next steps (repo-template R30). `/end` rewrites this file (repo-template R30).

## Now

- [`fieldwork/fieldwork.py`](fieldwork/README.md) is written and works with canned replies and with a stand-in for the model service. No real model has been run with it, and there are no runs here yet.
- The first experiment, the group with no music, is Mark's to run. Its steps are on his own task list. The experiments after it are in [md/issues/](md/issues/README.md).
- The [plan for the experiments on shared art](md/plans/2026-12-26-shared-art-experiment/shared-art-experiment.md) is proposed and nothing in it is decided. The fieldwork script is its step 0.
- The script has no spec: it was written before it came here (repo-template R47).

## Environment facts

- The script needs Python 3.9 or later, nothing installed, and an OpenRouter key in `OPENROUTER_API_KEY`. A Claude cloud session can't reach OpenRouter unless its domain is allowed there.
- A run's `log.jsonl` records the settings it was started with, the output folder's full path on that machine included. Start it with `--out runs` from `fieldwork/` to keep that path out.
- Dry runs (`runs/*-fake/`) are git-ignored.
