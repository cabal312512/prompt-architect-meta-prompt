<div align="center">

# Prompt Architect Meta-Prompt

**Unlock a Worker LLM's full capability without hand-writing bespoke prompts—and without sabotaging it with a bloated universal system prompt.**

[![Meta-Prompt](https://img.shields.io/badge/Meta--Prompt-v2.1%20Evidence--Backed-0f766e?style=for-the-badge)](./PROMPT_ARCHITECT_META_PROMPT.md)
[![Targets](https://img.shields.io/badge/Targets-Chat%20%7C%20Codex%20%7C%20Claude%20Code%20%7C%20Antigravity-2563eb?style=for-the-badge)](./PROMPT_ARCHITECT_META_PROMPT.md)
[![Research](https://img.shields.io/badge/Grounded%20In-2025%E2%80%932026%20LLM%20Eval%20Science-7c3aed?style=for-the-badge)](./RESEARCH_EVIDENCE.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-d97706?style=for-the-badge)](./LICENSE)

*A thin, dynamic Planner layer that turns rough user intent into minimal, difficulty-scaled, high-leverage Worker prompts.*

</div>

---

## The Core Problem: Why Neither Pep Talks Nor Universal Prompts Work

Most people want one simple thing from an AI: **elicit its full latent capability on the current task without spending 15 minutes hand-crafting a surgical prompt every single time.**

In practice, the two obvious shortcuts both fail:

1. **Shortcut A — Generic pep talks (`"Try your hardest!"`, `"Give 100%!"`) fail.**
   Empirical benchmarks (e.g., Wharton *Prompting Science Report 3*) show that exhortations, tipping, and urgency produce **near-zero average gain** while merely **increasing random variance**. What actually shifts a model away from safe, mediocre defaults is task-specific rubrics, explicit trade-off priorities, and concrete failure boundaries—exactly the detailed phrasing most users don't want to write by hand.
2. **Shortcut B — One giant universal system prompt backfires.**
   The natural next instinct is to write a single comprehensive "master prompt" and attach it directly to the Worker Model forever. That fails for three structural reasons:
   - **Attention / Instruction Dilution:** General rules that don't apply to the current task compete for attention with the few constraints that truly matter.
   - **Performative Formalism:** The Worker Model burns tokens and effort *performing* your static checklist or template ritual instead of thinking deeply about the actual problem.
   - **Native Search Path Interference:** Frontier reasoning models (o-series, DeepSeek-R1, extended thinking) already possess RL-trained internal search and backtracking. Forcing a permanent, all-purpose reasoning template onto them disrupts their native search habits and can actively degrade accuracy.

---

## The Solution: Decouple Planning From Execution (Dynamic Compilation)

Instead of overloading the Worker Model with a static universal prompt, insert **one thin compilation layer**—a **Planner AI** powered by [`PROMPT_ARCHITECT_META_PROMPT.md`](./PROMPT_ARCHITECT_META_PROMPT.md):

- **All general prompting knowledge lives once in the Planner AI**—never dumped wholesale into the Worker Model.
- **You stay concise:** Give the Planner AI your rough, lazy 1–2 sentence intent plus raw context.
- **Dynamic complexity scaling:** The Planner evaluates actual task difficulty, Worker model class, and execution environment (Chat vs. Agent/IDE), then compiles a **lean, zero-bloat, task-specific prompt** containing *only* the exact levers this task warrants (3–10 lines for a quick fix; a sharp rubric + failure-mode guardrails for hard design or debugging).
- **Unobstructed Worker execution:** The Worker Model receives a crystal-clear target, zero checklist theater, zero irrelevant rules, and full freedom to run its native reasoning search.

```mermaid
flowchart LR
    U["Rough User Intent<br/>(Lazy 1–2 Sentences)"] --> P["Planner AI Layer<br/>(Holds General Meta-Rules Once)"]
    P --> G{"Fatal Gap?"}
    G -- "Yes (1–3 Qs + defaults)" --> U
    G -- "No" --> D["Dynamic Difficulty, Model-Class<br/>& Environment Router"]
    D --> C["Lean Chat Prompt<br/>(Zero-Shot / Rubric / Contrastive)"]
    D --> A["Lean Agent / IDE Ticket<br/>(Parallel Reads / Minimal Verify / Stop-Loss)"]
    C --> W["Worker Model<br/>(Clean Context & Native Search Intact)"]
    A --> W
```

---

## Evidence-Backed Design Principles

Every rule inside the Planner layer maps to verified 2025–2026 research and official lab engineering guidance (full citations in [`RESEARCH_EVIDENCE.md`](./RESEARCH_EVIDENCE.md)):

| Planner Rule | Why It Matters | Empirical Basis |
| :--- | :--- | :--- |
| **Zero pep talks, tipping, threats, or persona fluff** | Null aggregate gain on hard benchmarks; adds stochastic variance | Wharton *Prompting Science Report 3* (Meincke et al., 2025) |
| **Zero-shot default for reasoning models; zero CoT theater** | Few-shot demos & rigid thinking rituals interfere with native RL search | DeepSeek-R1 Paper; OpenAI o-series & Anthropic Extended Thinking guides |
| **Neutralized framing + explicit premise challenge** | RLHF amplifies sycophancy; first-person user beliefs trigger late-layer truth overrides | Shapira et al. (ICML 2026); *When Truth Is Overridden* (AAAI 2025) |
| **Contrastive anchors, cliché bans & trade-off hierarchies** | Human preference typicality bias drives RLHF mode collapse | *Verbalized Sampling / Typicality Bias* (2025) |
| **Delimited context above, core query & rubric at the end** | U-shaped transformer recall (*Lost in the Middle*); recency boosts instruction fidelity | Liu et al.; Anthropic, OpenAI & Gemini long-context guidance |
| **Batched parallel reads + minimal shift-left verification** | Serial tool turns, full-repo dumps, and unverified claims are the true Agent/IDE quota sinks | Anthropic Claude Code & OpenAI Codex best practices (2025–2026) |

---

## Quick Start

1. **Load the Meta-Prompt:** Paste [`PROMPT_ARCHITECT_META_PROMPT.md`](./PROMPT_ARCHITECT_META_PROMPT.md) into your Planner AI's **System Prompt**, **Custom GPT / Gem**, or **Project Instructions**.
2. **Send Rough Intent + Target Environment:**
   ```text
   Environment: Agent / IDE (Claude Code)
   Task: Fix intermittent 401 errors on concurrent token refresh in src/auth/session.ts without touching other modules.
   ```
3. **Paste Straight Into Your Worker Model:** The Planner outputs a single cleanly fenced Worker Prompt—zero preamble, zero meta-jargon, scaled precisely to task difficulty.

---

## Dynamic Complexity Scaling Matrix

| Complexity | Target Worker Prompt | Levers Compiled In | Formalism Blocked |
| :--- | :---: | :--- | :--- |
| **Low** *(localized edit, direct lookup)* | `~3–10 lines` | Inputs, exact goal, scope boundary, deliverable format | Multi-step plans, option lists, heavy verification |
| **Medium** *(edge-case bug, structured analysis)* | `~10–25 lines` | Top 2–3 task-specific failure modes, trade-off priority, cheapest check | Extra plan/summary docs, full-repo scans |
| **High** *(system design, root-cause debug, refactor)* | *Compact spec* | Premise verification, genuine subproblem split, real fork comparison, strict rubric | Filler options, invented word caps, unrelated refactors |

See [`examples/planner_io_examples.md`](./examples/planner_io_examples.md) for three end-to-end Planner Input → Worker Prompt transformations across Chat and Agent/IDE workflows.

---

## Repository Structure

```text
prompt-architect-meta-prompt/
├── PROMPT_ARCHITECT_META_PROMPT.md   # Production v2.1 meta-prompt (89 lines, paste-ready)
├── README.md                         # Core philosophy, architecture diagram & quick start
├── RESEARCH_EVIDENCE.md              # 2025–2026 empirical papers & lab guidance mapping
├── LICENSE                           # MIT License
├── assets/
│   └── social-preview.png            # 1280×640 (2:1) GitHub Social Preview & X/Twitter Card
├── scripts/
│   └── generate_social_preview.py    # Reproducible 2x-supersampled card generator
└── examples/
    └── planner_io_examples.md        # End-to-end Planner → Worker prompt examples
```
