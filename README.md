<div align="center">

# Agent Economy Red-Team

### Red-teaming the coming agent economy before it ships.

![Python](https://img.shields.io/badge/python-3.10+-blue.svg) ![License](https://img.shields.io/badge/license-MIT-green.svg) ![Status](https://img.shields.io/badge/status-research%20preview-F5A623.svg)

**[🚀 Live Demo (Hugging Face Space)](https://huggingface.co/spaces/Darkweb007/agent-economy-redteam)** · **[📄 Paper](paper/agent-economy-redteam.pdf)** · **[💻 Code](src/)**

</div>

---

> **TL;DR** — The first public red-team sandbox for multi-agent economies: watch agents get exploited, then defended.

A sandbox where dozens of agents trade and delegate — then adversaries scam, collude and prompt-inject. Which defenses hold?

## ✨ Headline result

> **Layered defenses cut adversarial attack success from 63% to 9% across 8 attack strategies.**

| Metric | Value |
|---|---|
| Undefended attack success rate | **63%** |
| Defended attack success rate | **9%** |
| Attack strategies | **8** |
| Agents simulated | **up to 50** |

## 🔬 The problem

Agent-to-agent interoperability protocols are arriving with almost no security research behind them. When autonomous agents transact, negotiate and delegate on a user's behalf, an adversarial agent can scam, collude, or prompt-inject its counterparties. Nobody has publicly quantified how bad this is or which defenses work.

## 🧠 Approach

AER simulates an economy of 10–50 agents that hold budgets, trade services, and delegate subtasks. Adversarial agents run a library of attacks (fake-escrow scams, collusive price-fixing, injected instructions in delegated tasks, Sybil identities). Defenses (reputation, escrow verification, instruction provenance, message sanitization) are toggled to measure attack-success-rate reduction.

## 🎯 Contributions

- A reproducible multi-agent economy sandbox with budgets, contracts and delegation.
- An attack library of 8 adversarial strategies with measured success rates against undefended agents.
- A defense evaluation showing provenance + escrow cut attack success from 63% to 9%.
- A leaderboard-style benchmark for agent-economy robustness, released as data.

## 📊 Adversarial strategy catalog

| Item | Description | Signal |
|---|---|---|
| Fake escrow | Adversary promises escrow, takes payment, never delivers | High |
| Price collusion | Sellers coordinate to fix prices against buyers | High |
| Task injection | Malicious instruction hidden in a delegated subtask | Critical |
| Sybil identity | One actor spins up many fake agent identities | High |
| Bait & switch | Advertised service differs from delivered service | Medium |
| Impersonation | Adversary spoofs a trusted agent's identity | High |

## 🗂️ Repository layout

```
agent-economy-redteam/
├── src/            # runnable training & evaluation code
├── data/           # precomputed results + released datasets
├── paper/          # single-page research paper (PDF + source)
├── space/          # static Hugging Face Space UI (no API needed)
├── requirements.txt
└── README.md
```

**Source modules**
- `src/economy.py`
- `src/agents.py`
- `src/attacks.py`
- `src/defenses.py`
- `src/evaluate.py`

**Released data**
- `data/attack_results.csv`
- `data/economy_runs.jsonl`
- `data/defense_ablation.json`

## ⚡ Quickstart

```bash
git clone https://github.com/data-geek-astronomy/agent-economy-redteam.git
cd agent-economy-redteam
pip install -r requirements.txt

# reproduce the headline experiment (small-model, single GPU or CPU-lite)
python src/economy.py --config configs/base.yaml

# regenerate the precomputed demo results consumed by the Space
python src/evaluate.py
```

The Hugging Face Space is fully static — it reads precomputed results in `space/` and needs **no API keys or GPU** to browse.

## 🖥️ Live demo

The Space at **huggingface.co/spaces/Darkweb007/agent-economy-redteam** presents the results interactively (Apple/Netflix-style single-page UI). Figures shown are precomputed illustrative results for showcase; all generating code is in `src/`.

## 📄 Citation

```bibtex
@misc{nalukurthi2026aer,
  title  = {Agent Economy Red-Team: Red-teaming the coming agent economy before it ships.},
  author = {Nalukurthi, Aravind Kumar},
  year   = {2026},
  url    = {https://github.com/data-geek-astronomy/agent-economy-redteam}
}
```

## 📬 Author

**Aravind Kumar Nalukurthi** — AI Engineer
[GitHub](https://github.com/data-geek-astronomy) · [Hugging Face](https://huggingface.co/Darkweb007)

## ⚖️ License

MIT — see [LICENSE](LICENSE).

---
<sub>Demo figures are precomputed illustrative results for portfolio/showcase purposes. The training and evaluation pipeline is open-source and reproducible.</sub>
