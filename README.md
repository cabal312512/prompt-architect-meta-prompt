<div align="center">

# Prompt Architect Meta-Prompt

**An evidence-backed system prompt for a Planner AI that compiles raw user requests into minimal, peak-leverage prompts for downstream Worker Models (Chat & Agent/IDE).**

[![Meta-Prompt](https://img.shields.io/badge/Meta--Prompt-v2.0%20Evidence--Backed-0f766e?style=for-the-badge)](./PROMPT_ARCHITECT_META_PROMPT.md)
[![Targets](https://img.shields.io/badge/Targets-Chat%20%7C%20Codex%20%7C%20Claude%20Code%20%7C%20Antigravity-2563eb?style=for-the-badge)](./PROMPT_ARCHITECT_META_PROMPT.md)
[![Research](https://img.shields.io/badge/Grounded%20In-2025%E2%80%932026%20LLM%20Eval%20Science-7c3aed?style=for-the-badge)](./RESEARCH_EVIDENCE.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-d97706?style=for-the-badge)](./LICENSE)

*Elicit full frontier capability without instruction dilution, reasoning interference, sycophancy, or wasted tool-call quota.*

</div>

---

## Why a Two-Stage Planner → Worker Prompt Architecture?

Modern frontier models rarely fail because they lack raw intelligence. They fail because ad-hoc prompts leave them anchored to their post-training defaults (**mode collapse**, **typicality bias**, and **sycophancy**), bury core objectives under noisy logs, or trigger costly agentic sprawl (serial file reads, full-repo dumps, unnecessary refactors, and slow test loops).

**[`PROMPT_ARCHITECT_META_PROMPT.md`](./PROMPT_ARCHITECT_META_PROMPT.md)** turns any strong LLM into a disciplined **Prompt Architect** that compiles your rough intent into a tight, zero-bloat, immediately pasteable prompt calibrated to **task complexity**, **worker model class**, and **execution environment**.

```mermaid
flowchart LR
    U["Raw User Request<br/>(Goal + Context + Env)"] --> P["Planner AI<br/>(PROMPT_ARCHITECT_META_PROMPT.md)"]
    P --> G{"Fatal Ambiguity?"}
    G -- "Yes (1–3 Qs + defaults)" --> U
    G -- "No" --> R["Route by Complexity,<br/>Model Class & Environment"]
    R --> C["Chat Worker Prompt<br/>(Zero-Shot / Rubric / Contrastive)"]
    R --> A["Agent / IDE Ticket<br/>(Parallel Reads / Minimal Verify / Stop-Loss)"]
```

---

## Evidence-Backed Design Principles

Every rule in the meta-prompt is backed by verified 2025–2026 empirical research and official lab guidance (full citations in [`RESEARCH_EVIDENCE.md`](./RESEARCH_EVIDENCE.md)):

| Design Rule | Underlying Phenomenon | Empirical Basis |
| :--- | :--- | :--- |
| **No pep talks, tipping, threats, or bloated personas** | Null average gain on hard benchmarks; increases per-question variance | Wharton *Prompting Science Report 3* (Meincke et al., 2025) |
| **Zero-shot default for reasoning models; no rigid CoT rituals** | Few-shot demos and prescribed thinking steps constrain native RL search and degrade accuracy | DeepSeek-R1 Technical Paper; OpenAI o-series & Anthropic Extended Thinking guides |
| **Neutralized framing + explicit premise challenge** | RLHF amplifies sycophancy via reward bias; first-person user beliefs trigger late-layer truth overrides | Shapira et al. (ICML 2026); *When Truth Is Overridden* (AAAI 2025) |
| **Contrastive anchors, cliché bans & trade-off hierarchies** | Human preference typicality bias drives RLHF mode collapse toward safe, generic prose | *Verbalized Sampling / Typicality Bias* (2025) |
| **Data/context above, primary query & rubric at the end** | U-shaped transformer recall (*Lost in the Middle*); recency maximizes instruction activation | Liu et al.; Anthropic, OpenAI & Gemini long-context guidance |
| **Batched parallel reads + minimal shift-left verification** | Serial tool turns, broad scans, and unverified completion claims are the primary Agent/IDE quota sinks | Anthropic Claude Code & OpenAI Codex engineering best practices (2025–2026) |

---

## Quick Start

1. **Load the Meta-Prompt:** Paste [`PROMPT_ARCHITECT_META_PROMPT.md`](./PROMPT_ARCHITECT_META_PROMPT.md) into your Planner AI's **System Prompt**, **Custom GPT / Gem**, or **Project Instructions**.
2. **Give a Rough Task + Target Environment:**
   ```text
   Environment: Agent / IDE (Claude Code)
   Worker Model: Frontier reasoning coding model
   Task: Fix intermittent 401 errors on token refresh in src/auth/session.ts without touching other modules.
   ```
3. **Copy-Paste the Output Directly:** The Planner AI emits a single cleanly fenced Worker Prompt (zero preamble, zero meta-jargon) ready to paste straight into your Worker Model.

---

## Adaptive Scaling Matrix

| Complexity | Target Length | Added Levers | Forbidden Overhead |
| :--- | :---: | :--- | :--- |
| **Low** *(localized edit, direct lookup)* | `~3–10 lines` | Inputs, exact goal, scope boundary, deliverable format | Multi-step plans, option comparisons, heavy verification |
| **Medium** *(edge-case bug, structured analysis)* | `~10–25 lines` | Top 2–3 task-specific failure modes, trade-off priority, cheapest check | Extra design/plan markdown files, full-repo scans |
| **High** *(system design, root-cause debug, refactor)* | *Compact spec* | Premise verification, genuine subproblem split, real fork comparison, strict rubric | Filler options, invented word caps, unrelated refactors |

See [`examples/planner_io_examples.md`](./examples/planner_io_examples.md) for three end-to-end Planner Input → Worker Prompt transformations across Chat and Agent/IDE workflows.

---

## Repository Structure

```text
prompt-architect-meta-prompt/
├── PROMPT_ARCHITECT_META_PROMPT.md   # Production v2.0 meta-prompt (89 lines, paste-ready)
├── README.md                         # Overview, architecture diagram & quick start
├── RESEARCH_EVIDENCE.md              # 2025–2026 empirical papers & lab guidance mapping
├── LICENSE                           # MIT License
└── examples/
    └── planner_io_examples.md        # End-to-end Planner → Worker prompt examples
```
