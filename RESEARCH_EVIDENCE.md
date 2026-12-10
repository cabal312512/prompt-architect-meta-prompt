# Empirical Evidence & Design Justification

This document maps each core rule in [`PROMPT_ARCHITECT_META_PROMPT.md`](./PROMPT_ARCHITECT_META_PROMPT.md) to the 2025–2026 research and official model-lab engineering guidance that supports it. These citations live here—not inside the meta-prompt itself—to prevent instruction dilution and meta-jargon leakage into downstream Worker Prompts.

---

## 1. Emotional Appeals, Tipping, Threats & Persona Fluff
- **Claim in Meta-Prompt:** Pep talks, bloated roleplay personas, emotional urgency, or tipping yield null average gains while adding variance.
- **Evidence:**
  - **Wharton Generative AI Labs — *Prompting Science Report 3: "I'll pay you or I'll kill you — but will you care?"*** (Meincke, Mollick, Mollick, & Shapiro, Aug 2025) benchmarked threatening and tipping prompts across repeated trials on GPQA and MMLU-Pro, finding **no statistically significant aggregate gain** alongside **elevated per-question variance**.
  - **Frontier Reasoning Guidance (2025–2026):** OpenAI o-series and DeepSeek-R1 guidance note that decorative roleplay personas (*"Act as a world-class genius..."*) add noise because modern models adopt domain-appropriate analytical stances directly from precise problem framing.

## 2. Zero-Shot Default & Avoiding CoT Micromanagement on Reasoning Models
- **Claim in Meta-Prompt:** Reasoning models run native search and self-correction; rigid thinking templates and unnecessary few-shot reasoning demonstrations constrain search and can degrade accuracy.
- **Evidence:**
  - **DeepSeek-R1 Technical Paper (2025):** Explicitly reports that *"few-shot prompting consistently degrades its performance"* and recommends **zero-shot** problem descriptions with clear output specifications.
  - **OpenAI o-series & Anthropic Extended Thinking Guides (2025–2026):** Advise against manual *"think step by step"* scaffolding on reasoning models; specify **objectives, constraints, and verification criteria** instead, reserving single micro-exemplars strictly for idiosyncratic output schemas or voice.

## 3. Mode Collapse, Typicality Bias & RLHF Sycophancy
- **Claim in Meta-Prompt:** Post-training drives mode collapse, typicality bias, and sycophancy—especially when triggered by leading first-person user beliefs—requiring neutral framing, premise challenge, and contrastive anchors.
- **Evidence:**
  - ***Verbalized Sampling: How to Mitigate Mode Collapse and Unlock LLM Diversity*** (Oct 2025) demonstrates that **typicality bias** in human preference datasets is a root data-level driver of RLHF mode collapse.
  - ***How RLHF Amplifies Sycophancy*** (Shapira, Benade, & Procaccia, ICML 2026) mathematically shows how reward optimization over agreement-biased human preferences systematically amplifies sycophancy.
  - ***When Truth Is Overridden: Uncovering the Internal Origins of Sycophancy in LLMs*** (AAAI 2025) uses logit-lens and causal patching to show that first-person user framing (*"I believe..."*) triggers late-layer truth overrides—justifying our rule that the Planner AI must **neutralize leading user beliefs** before handing off to the Worker Model.

## 4. Attention Geometry & Long-Context Placement
- **Claim in Meta-Prompt:** Isolate bulky logs/documents in clear delimiters *above* the primary task request and acceptance rubric so core instructions sit in high-attention recency position.
- **Evidence:**
  - **Lost in the Middle (Liu et al.)** established the U-shaped recall curve (strong primacy & recency, degraded middle recall) that persists even in 200k–2M token context windows.
  - **Anthropic (Claude), OpenAI & Google (Gemini) Long-Context Guidance (2025–2026):** Consistently recommend wrapping raw documents in explicit structural delimiters (XML tags / Markdown sections) and placing the primary query and evaluation criteria **after** the long data block (optionally bookended with brief framing at the top).

## 5. Agent / IDE Engineering Discipline
- **Claim in Meta-Prompt:** Treat agent prompts as self-contained engineering tickets; batch independent read-only tool calls in parallel; enforce read-before-edit, minimal shift-left verification, evidence-based completion, and concise standing instructions.
- **Evidence:**
  - **Anthropic Claude Code & OpenAI Codex Best Practices (2025–2026):** Emphasize the 4-element ticket structure (*Objective, Context, Constraints, Verification*), batching independent parallel file reads/searches to cut latency and turn count, tight edit→targeted-test verification loops, requiring exact terminal command/output evidence before claiming completion, and aggressive pruning (*"If removing a line doesn't cause mistakes, delete it"*).
