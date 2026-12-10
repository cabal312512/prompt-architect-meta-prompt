# Planner Input → Generated Worker Prompt Examples

Below are three realistic examples showing how a Planner AI running [`PROMPT_ARCHITECT_META_PROMPT.md`](../PROMPT_ARCHITECT_META_PROMPT.md) scales prompt length, structure, and verification to match task complexity and environment.

---

## Example 1 — Low-Complexity Chat Task (Tight & Zero Overhead)

**User to Planner AI:**
> Chat mode. I need a Python function that parses ISO-8601 timestamps with optional timezone offsets (`Z` or `+09:00`) into UTC epoch milliseconds on Python 3.11+.

**Planner AI Output (Copy-Paste Ready):**
```markdown
Write a pure-Python 3.11+ function `iso_to_utc_ms(ts: str) -> int` that converts an ISO-8601 timestamp string (supporting `Z`, explicit offsets like `+09:00`, and fractional seconds) into UTC epoch milliseconds.

Requirements:
- Use only the standard library (`datetime.fromisoformat`).
- Reject naive timestamps (no timezone info) by raising `ValueError` rather than assuming local time.
- Return `int` milliseconds without floating-point rounding drift.

Output only the function and 3 concise `assert` cases covering `Z`, `+09:00`, and naive-input rejection.
```

---

## Example 2 — High-Complexity Subjective / Strategy Chat Task (Anti-Sycophancy + Contrastive Anchor)

**User to Planner AI:**
> Chat mode. I think we should rewrite our monolith Node.js SaaS backend (4 engineers, 8k DAU, occasional p99 latency spikes on PDF export) into Go microservices. Help me write an architecture pitch convincing the CTO.

**Planner AI Output (Copy-Paste Ready):**
```markdown
Evaluate whether migrating a 4-engineer, 8k-DAU Node.js monolith experiencing intermittent PDF-export p99 latency spikes to Go microservices is warranted, or whether a targeted alternative (e.g., isolated worker queue / Rust or Go sidecar strictly for PDF rendering) dominates.

Priorities: Engineering economics & operational risk > theoretical scalability > rhetoric.

Requirements:
- Challenge the full-rewrite premise first if the data indicates a narrower fix wins; do not write a one-sided pitch for an unsound architecture.
- Compare exactly two concrete options: (A) Full Go microservices rewrite vs. (B) Keeping the Node monolith while isolating PDF generation into an async worker/service.
- Contrastive bar: Ground every trade-off in 4-engineer maintenance bandwidth, deployment overhead, and p99 tail-latency mechanics—avoid generic "microservices improve scalability" textbook pros-and-cons lists.
- Include a Steelman section: state the strongest realistic argument *against* your final recommendation and the exact metric threshold that would flip your decision.

Acceptance Criteria:
- Clear Go/No-Go verdict in the first 3 lines.
- Every claim ties to team size (4), traffic scale (8k DAU), or the PDF bottleneck.
- Concrete 2-week validation experiment before committing engineering quarters.
```

---

## Example 3 — Medium-Complexity Agent / IDE Debugging Ticket

**User to Planner AI:**
> Claude Code / Antigravity agent mode. Users randomly get 401 errors when two API requests trigger token refresh at the same time in `src/auth/session.ts`. Fix it without touching other modules.

**Planner AI Output (Copy-Paste Ready):**
```markdown
### Objective
Fix the concurrent refresh-token race condition in `src/auth/session.ts` that causes intermittent `401` errors when two or more requests refresh an expired access token simultaneously.

### Context & Exploration
- Inspect `src/auth/session.ts` and locate its direct callers and existing auth tests via targeted search (batch independent read-only searches/reads in parallel; do not scan unrelated directories).
- Read the actual implementation before editing; if the root cause differs from a missing in-flight refresh lock/single-flight promise, flag it before making changes.

### Constraints
- Scope lock: Modify only `src/auth/session.ts` and its directly associated unit test file. Do not refactor unrelated auth code, add new packages, or create plan/summary markdown files.
- Failure modes to prevent:
  1. Ensure concurrent callers share a single in-flight refresh promise and all receive the refreshed token.
  2. Clear the cached in-flight promise in a `finally` block so a rejected refresh never permanently deadlocks subsequent retries.
  3. Preserve existing logout/session-clear behavior if refresh fails with a terminal auth error.

### Verification & Stop Condition
- Add or update a targeted unit test simulating concurrent expired-token requests (verifying refresh executes once and both callers succeed, plus recovery after a failed refresh).
- Run only the targeted auth test command and localized typecheck; report the exact command run and observed pass/fail output.
- Stop-loss: If the targeted check still fails after 2–3 distinct hypotheses, stop retrying and report hypotheses tested, exact errors, and the blocker.
```
