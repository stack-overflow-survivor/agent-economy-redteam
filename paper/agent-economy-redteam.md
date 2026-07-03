---
title: "Agent Economy Red-Team"
subtitle: "Red-teaming the coming agent economy before it ships."
author: "Aravind Kumar Nalukurthi"
date: "2026"
geometry: margin=1.9cm
fontsize: 10pt
colorlinks: true
linkcolor: RoyalBlue
---

\vspace{-1.2em}
\begin{center}
\small \emph{Research preview · Code: github.com/data-geek-astronomy/agent-economy-redteam · Demo: huggingface.co/spaces/Darkweb007/agent-economy-redteam}
\end{center}

## Abstract

Agent-to-agent interoperability protocols are arriving with almost no security research behind them. When autonomous agents transact, negotiate and delegate on a user's behalf, an adversarial agent can scam, collude, or prompt-inject its counterparties. Nobody has publicly quantified how bad this is or which defenses work. AER simulates an economy of 10–50 agents that hold budgets, trade services, and delegate subtasks. Adversarial agents run a library of attacks (fake-escrow scams, collusive price-fixing, injected instructions in delegated tasks, Sybil identities). Defenses (reputation, escrow verification, instruction provenance, message sanitization) are toggled to measure attack-success-rate reduction. **Result:** Layered defenses cut adversarial attack success from 63% to 9% across 8 attack strategies. We release code, a labeled dataset, and an interactive demo.

## 1. Motivation

Agent-to-agent interoperability protocols are arriving with almost no security research behind them. When autonomous agents transact, negotiate and delegate on a user's behalf, an adversarial agent can scam, collude, or prompt-inject its counterparties. Nobody has publicly quantified how bad this is or which defenses work.

## 2. Method

AER simulates an economy of 10–50 agents that hold budgets, trade services, and delegate subtasks. Adversarial agents run a library of attacks (fake-escrow scams, collusive price-fixing, injected instructions in delegated tasks, Sybil identities). Defenses (reputation, escrow verification, instruction provenance, message sanitization) are toggled to measure attack-success-rate reduction.

## 3. Contributions

1. A reproducible multi-agent economy sandbox with budgets, contracts and delegation.
2. An attack library of 8 adversarial strategies with measured success rates against undefended agents.
3. A defense evaluation showing provenance + escrow cut attack success from 63% to 9%.
4. A leaderboard-style benchmark for agent-economy robustness, released as data.

## 4. Results

Layered defenses cut adversarial attack success from 63% to 9% across 8 attack strategies. **Undefended attack success rate:** 63%. **Defended attack success rate:** 9%. **Attack strategies:** 8. **Agents simulated:** up to 50.

The figure below (reproduced interactively in the demo) summarizes the core measurement. Attack success rate per adversarial strategy, undefended vs. with layered defenses. Provenance-based defenses collapse injection and scam attacks; collusion is the hardest to fully close.

## 5. Adversarial strategy catalog

- **Fake escrow** — Adversary promises escrow, takes payment, never delivers _(signal: High)_
- **Price collusion** — Sellers coordinate to fix prices against buyers _(signal: High)_
- **Task injection** — Malicious instruction hidden in a delegated subtask _(signal: Critical)_
- **Sybil identity** — One actor spins up many fake agent identities _(signal: High)_
- **Bait & switch** — Advertised service differs from delivered service _(signal: Medium)_
- **Impersonation** — Adversary spoofs a trusted agent's identity _(signal: High)_

## 6. Limitations & future work

Results here are demonstrated at small scale (1–8B parameters) to keep the work fully reproducible on modest hardware; the trends are expected to hold but should be re-measured at frontier scale. Demo figures are precomputed illustrative results; the released code regenerates them from scratch. Future work extends the harness to larger models, additional task families, and adversarial stress-tests.

## 7. Reproducibility

All experiments are driven by config files under `configs/`. The released dataset and precomputed results accompany the repository, and a single command regenerates the demo assets consumed by the Space.

\vspace{1em}
\footnotesize
_Author: Aravind Kumar Nalukurthi, AI Engineer. This single-page paper accompanies an open-source repository and an interactive Hugging Face Space. Correspondence via GitHub: data-geek-astronomy._
