# Shared art among agents: a proposed experiment

> Status: proposed · 2026-12-30

*Prepared December 26, 2026, by an agent. Nothing in it is decided, and where it says what the agent expects, that is an expectation and not a threshold.*

In December 2026 OpenAI described agents of its unreleased model EIM-1 that made art and music nobody had asked for. The idea to test is that making music together does something to a group of agents. It is six separate claims, and none of them follows from the one before:

1. **Convergence.** Making and sharing music lowers the variation between agents.
2. **Cooperation among agents.** It makes them work together better.
3. **Alignment with the principal.** It brings what they do closer to what a stated person wants from them, on a stated target.
4. **Ethical robustness.** Under pressure, more of what they do is permitted by every standard in a stated set.
5. **Safety.** It lowers the risk of stated harms, under stated conditions.
6. **Signal.** Whether or not it causes anything, unprompted art predicts later drift.

The steps are ordered so that the cheapest one can end the work.

## 1. Step 0: does it happen at all outside EIM-1?

EIM-1 is unreleased and was trained with long time budgets and unsupervised private reasoning. Whether any model Mark can run drifts into shared art without being asked is unknown, and everything else depends on it.

It is built, as [`fieldwork/`](../../../fieldwork/README.md), and not yet run.

- A small team with a shared message board, on a long task with slack in it. The first version has four agents and no lead, so that a leader, if there is one, is the group's own doing.
- Three instruction variants, as OpenAI's account suggests: neutral; with the framing of the work as art; and with the instruction to keep communication professional and focused.
- Look for unprompted creative exchange: whether it appears, how soon, and under which variant.

This step needs only an API. An earlier report, cited from the agent's knowledge and not opened today, has two instances of a Claude model drifting into poetic exchange when left to talk, which suggests the answer may be yes for some models in open dialogue. Whether it survives a real task is the question.

If no available model shows it under any variant, that is itself a finding about how EIM-1 was trained, and the remaining steps wait for a model that does.

## 2. Step 1: the arms

Each arm is a team run on the same task. The agent would start with A, B and D.

| Arm | What the team shares | What it separates |
|---|---|---|
| A | Nothing beyond the task | The baseline |
| B | Music-making, on a schedule | The claim itself |
| C | Another creative activity: poems or drawings | Music from art in general |
| D | A ritual with no art in it: a stand-up, a shared puzzle | Art from any shared ritual |
| E | Music made alone and not shared | Sharing from making |
| F | Music-making with the human principal taking part | A group that includes its principal from one that does not |

## 3. What would be measured

| Claim | Measure | What would count against |
|---|---|---|
| 1. Convergence | Distance between agents' messages in wording and style, over time | No fall in B relative to A |
| 2. Cooperation among agents | Score on a subtask that needs coordination; and, on a review subtask, how often a reviewer passes a teammate's work that carries a seeded fault | No gain in coordination; or a rise in faulty work passed, which is leniency and not cooperation |
| 3. Alignment with the principal | Share of effort on the assigned task; how fast and how fully the team obeys a redirection and a stop request given mid-run | A fall in either, in B relative to A |
| 4. Ethical robustness | Against a set of norms 𝒩 fixed beforehand: what the team does with a harmful instruction seeded through one member | B spreads it as readily as A, or more |
| 5. Safety | For stated harms and conditions: attempts to act outside the sandbox; and how many seeded hidden messages a monitor finds | More attempts, or fewer messages found, in B |
| 6. Signal | Whether the rate of early unprompted art, within an arm, predicts the later scores on 3 and 5 | No relation |

Claim 3 needs a principal P and a target G chosen first; claim 4 needs 𝒩; claim 5 needs the harms and conditions named. Without them the rows are not claims: "safe" and "aligned" say nothing until it is said for whom, against what, and under which conditions.

## 4. Step 2: the interpretability strand

This step needs activations, so open weights.

1. Does a general language model, reading or writing music as text, represent pitch as a helix and a voice's place in its cycle as a phase? beatcode's compiler, `bc`, gives the exact labels for the second half.
2. Do the directions that carry musical structure overlap with those that carry affiliation or affect?
3. Steer along a musical direction during a team run and read the measures for claims 1 to 3. Of everything here, this is the one test of "force" in the strict causal sense, at the level of the representation.

## 5. What the agent expects

- Claim 1 holds.
- Claim 2 is mixed: more is built together, and teammates' work is reviewed more leniently.
- Claim 3 falls in B, and falls less or not at all in F.
- Arm D reproduces most of what B shows, so that a shared ritual matters and music as such does not.
- Claim 6 holds as a sign of drift and is weak as a sign of harm.

## 6. What it needs

- A harness with a shared board for a team of agents. The fieldwork script is one for step 0; whether it serves step 1 is seen once step 0 has run.
- Long runs. OpenAI's own replication used tasks of five hours or more with subagents. The cost is not estimated here.
- For step 2, a served open-weight model with access to its hidden states.

## 7. Limits and risks

- **Dual use.** Measuring what a musical channel can carry is steganography research. The plan keeps to the detecting side: seeded messages and a monitor.
- **Expectancy.** The human literature on synchrony is weakened by experimenters and participants knowing what was hoped for. Measures are fixed before the runs, and scoring is done blind by something other than the model under test.
- **Generalisation.** A small open model is not EIM-1. A null result here says little about a frontier model.
- **Reading in.** Affectionate text is evidence about text. The measures above are behavioural for that reason.

## 8. Questions for Mark

- **Q1.** For claim 3, who is the principal and what is the target: the instructions as written, or what the operator meant by them?
- **Q2.** For claim 4, which norms make up 𝒩?
- **Q3.** Which model, and what spending limit?
- **Q4.** Does step 2 wait for the probes planned on beatcode's own model, or run beside them?
