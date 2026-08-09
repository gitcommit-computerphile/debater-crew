# Debater

A CrewAI setup that argues both sides of a topic, then judges itself.

One agent writes a speech for the topic, then a speech against it, each with an opening, three arguments, a rebuttal, and a closing. A second agent, the judge, reads both and scores them on logic, evidence, persuasiveness, and rebuttal strength, then picks a winner. Output lands in `proposer_argument.md`, `opposer_argument.md`, and `verdict.md`.

## Setup

Needs Python 3.10 to 3.13 and [uv](https://docs.astral.sh/uv/).

```bash
pip install uv
crewai install
```

Add your `OPENAI_API_KEY` to `.env`.

## Running it

```bash
crewai run
```

Set the topic in `src/debater/main.py` (`inputs['topic']`). Agent personalities and speech instructions live in `src/debater/config/agents.yaml` and `tasks.yaml`.

## Other commands

```bash
train N filename.pkl   # N training iterations
replay task_id         # re-run from a task
test N eval_model       # N test iterations against an eval LLM
```