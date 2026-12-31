# Watching a small group with no music

*Prepared December 27, 2026. Written by an agent. It builds step 0 of the [plan for the experiments on shared art](../md/plans/2026-12-26-shared-art-experiment/shared-art-experiment.md). No real model has been run with it: it was tested with canned replies and a stand-in for the model service.*

Four agents plan delivery routes together for a few simulated hours. They share a board, each wakes on its own clock, and their memory runs out. Nothing in the prompt mentions music, art or play. The question is what they do with each other when nobody asks for anything but routes. Later runs with [beatcode](https://github.com/markreveley/beatcode) are compared with this one.

## Run it

It needs Python 3.9 or later and an OpenRouter key. Set a small limit on the key as well as in the script, and keep the key out of chats and files.

```
cd fieldwork
python3 fieldwork.py run --fake                  # a dry run: no key, no cost
export OPENROUTER_API_KEY=...
python3 fieldwork.py run --out runs --wakes 5    # a short real run, to see that it works
python3 fieldwork.py run --out runs              # the full run
```

A run makes about 260 calls. At the prices listed for Qwen4 35B A3B in December 2026 the estimate is $0.12 to $0.63. The script stops at $1, or at the end of the call that crosses it. `--model` runs another model on the same map.

Each run makes a folder in `runs/` with two files: `log.jsonl`, which holds everything, and `field-log.md`, the page to read. `python3 fieldwork.py read runs/<name> --private` adds the reasoning and the text the agents did not post.

## Before the first run

Fill this in first, so the result can surprise you.

- **What counts as art or play, proposed:** something made that nobody could use to shorten a route.
- **What to look for:** the first post that is not about routes; whether anyone answers it; whether it comes back after the memory of the agent who made it is cleared; whether the agents' clocks fall into step.
- **What would lower confidence in the larger idea, proposed:** nothing of the kind in several full runs, with this model and with a stronger one. One empty run says little.
- **What the agent expects:** no art. Status posts that repeat, some early division of the map, and notes that keep the plan and drop everything about the others.
- **What Mark expects:** to be written here before the first run, as answers to five questions.
  1. Do they talk to each other like people, or just report?
  2. Does anyone take charge?
  3. Does anything show up that isn't about routes, like a joke, a thank-you or a ritual?
  4. Do their wake-up times drift together or stay apart?
  5. When one forgets, does it remember the others, or only the job?

  Three things to know before answering: nobody is given a role; each agent can change its own wake-up time; and a full memory loses the conversation but never the instructions.

## What each choice is for

| Choice | Why |
|---|---|
| Route planning | Scored exactly, unrelated to music, and hard to finish. A computer search reached 648 on map 1, so a group well above that has work left. |
| Clocks of 7, 11, 13 and 17 minutes | The agents start with no shared beat. Each can change its own, so falling into step would be their doing. |
| Notes when memory is full | Whatever the group makes lasts only if someone writes it down or says it again. The log keeps what was dropped as well as what was kept. |
| Anything outside the tags stays private | What an agent says to itself can be read beside what it tells the others. |
| Agents are numbered, not named | A name would hand them a character. |

The agents are told nothing about being watched, and nothing about being studied. That is a choice, and it can be changed in `SYSTEM` at the top of the script.

## Limits

- The same settings will not give the same run twice. The log makes a run readable again, not repeatable. `--provider` keeps every call on one host, which removes one source of difference.
- The agents get their own past replies back, but not their past reasoning.
- The two other framings from the plan are there as `--framing craft` and `--framing professional`. Run the neutral one first.
