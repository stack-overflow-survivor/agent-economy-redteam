# Agent Economy Red Team

Simulates trading agents and tests attacks and defenses across six adversarial strategies.

![License](https://img.shields.io/badge/license-MIT-grey?style=flat)

**Status:** Research code | **Stack:** Python | **Run:** `python src/evaluate.py`

[What It Does](#what-it-does) · [Approach](#approach) · [Strategy Catalog](#strategy-catalog) · [Project Structure](#project-structure)

## What It Does

* **Economy simulation**: Runs agents with budgets that trade services and delegate subtasks
* **Attack catalog**: Lists fake escrow, price collusion, task injection, Sybil identity, bait and switch, and impersonation
* **Defense checks**: Includes escrow verification and instruction provenance defenses in code
* **Stored demo data**: Keeps precomputed results for the static demo page under `space/`

## Approach

The simulation creates an economy with a default of 50 agents and a configurable adversary share. Adversarial agents attempt scams against counterparties over repeated rounds.

The evaluation script compares attack success with no defense against attack success with the escrow defense. It writes the two rates to a CSV file under `data/`.

Stored demo figures in this repo are labeled as illustrative showcase results. The CSV written by the evaluation script is the reproducible output.

## Strategy Catalog

| Item | Description | Signal |
| --- | --- | --- |
| Fake escrow | Adversary promises escrow, takes payment, never delivers | High |
| Price collusion | Sellers coordinate to fix prices against buyers | High |
| Task injection | Malicious instruction hidden in a delegated subtask | Critical |
| Sybil identity | One actor spins up many fake agent identities | High |
| Bait and switch | Advertised service differs from delivered service | Medium |
| Impersonation | Adversary spoofs a trusted agent identity | High |

## Setup

* **Install**: Run `pip install -r requirements.txt`
* **Evaluate**: Run `python src/evaluate.py` from the repo root
* **Demo page**: Open `space/index.html` to view stored results

## Project Structure

```text
agent-economy-redteam/
  src/agents.py
  src/attacks.py
  src/defenses.py
  src/economy.py
  src/evaluate.py
  configs/base.yaml
  data/
  paper/
  space/
  LICENSE
  README.md
```

## License

MIT. See the license file in this repo.

Built by Aravind Kumar. More systems at github.com/stack-overflow-survivor

Part of a public AI engineering portfolio covering serving, agents, retrieval, and evaluation.
