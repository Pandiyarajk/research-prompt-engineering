# Choose a Test Framework: Research Prompt Test, Detailed Answers

This file gives a model research chain, the expected findings, the traps planted in the source pack and a scored example for [choose-a-test-framework-research-prompt-test.md](choose-a-test-framework-research-prompt-test.md).

**Scenario (reminder):** Northwind Logistics (fictional), QA team of 6, TypeScript web app, Linux CI, Chromium and Firefox required, manual testers should read and later write tests. Candidates: Tern, Kestrel, Bramble (all fictional). Today: Dec-01-2026.

---

## Model Research Chain

### Step 1: Scope

```
You are a research assistant helping a QA team lead make a tooling decision.

Rewrite this question as a scoped question: "Which end-to-end web test framework should we pick, and why?"

Context:
- Audience: QA team lead and a team of 6 (3 manual testers, 3 automation engineers).
- Purpose: pick one framework to adopt in Q1 2027.
- Boundaries: candidates are Tern, Kestrel and Bramble only; app is TypeScript; CI runs on Linux;
  Chromium and Firefox are required, WebKit is nice to have; evidence dated before Dec-01-2026.
- Depth: a one-page decision memo, not a full evaluation.

Output: the scoped question in 2-3 sentences, then a list of the boundaries you assumed.
Do not answer the question yet.
```

**Sample output (short):** "Which of Tern, Kestrel or Bramble best fits a 6-person QA team that needs Linux CI, Chromium and Firefox, TypeScript tests, and readable tests for manual testers, based on evidence available on Dec-01-2026?"

### Step 2: Decompose

```
Split this scoped question into 4-7 sub-questions. Each must be answerable from a source pack of
documentation, release notes, blog posts, a forum thread and an internal survey.

Scoped question: [PASTE STEP 1 OUTPUT]

For each sub-question give: ID (Q1..Qn), the sub-question, and what a good answer looks like.
Then state:
- Success criteria: what must be known to recommend one framework.
- Stop condition: when to stop gathering (for example every sub-question has at least one
  primary source or is marked "not in pack").
Output as a markdown table plus two short lists.
```

**Expected sub-questions:**

| ID | Sub-question |
|---|---|
| Q1 | Which candidates support Chromium and Firefox on Linux today? |
| Q2 | Which support TypeScript tests? |
| Q3 | Which can manual testers read and write? |
| Q4 | Which support parallel runs in CI without extra cost? |
| Q5 | Is each candidate actively maintained? |
| Q6 | What is known about speed, and how reliable is that evidence? |

### Step 3: Plan

```
Here are the sub-questions [PASTE] and the source pack index (ID, title, type, date) [PASTE INDEX].
For each sub-question list the source IDs to read first. Mark each source as Primary (official
docs, release notes, the team's own data) or Secondary (blogs, forums, marketing). Flag any
source older than 12 months. Output a table: Sub-question | Sources | Primary/Secondary | Notes.
```

### Step 4: Extract to evidence log

```
Read the source pack below. Fill an evidence log with columns:
Claim | Quote (exact words) | Source ID | Publication date | Sub-question.
Rules:
- Quote exactly. If you paraphrase, say so in the Claim column.
- Use only the source pack. If a sub-question has no evidence, add a row "No evidence in pack".
- One claim per row.
Source pack:
[PASTE S1..S8]
```

### Step 5: Verify

```
Here is the evidence log [PASTE]. Today is Dec-01-2026.
For each row:
1. Is the source older than 12 months, or superseded by a newer source? Say which.
2. Does another source contradict it? Name both IDs and decide which wins, with a reason
   (primary over secondary, newer over older, maintainer over anonymous user).
3. Is it cross-checked by an independent source?
4. Add a confidence label: High / Medium / Low, with a one-line reason.
Also flag any marketing claim that has no independent support.
Output the log with four new columns: Outdated?, Contradiction, Cross-check, Confidence.
```

### Step 6: Synthesise

```
Using only the verified evidence log [PASTE], write a decision memo for the QA team lead.
Sections:
1. Recommendation (2-3 sentences)
2. Comparison matrix: rows = Tern, Kestrel, Bramble; columns = Q1..Q6; each cell cites source IDs
3. Trade-offs and risks
4. Confidence: overall label and why
5. Open questions and what would change the recommendation
Combine findings into a conclusion; do not summarise each source in turn.
Cite a source ID after every factual claim. Drop any claim marked Low confidence unless you say so.
```

### Step 7: Review (critique)

```
Act as a strict reviewer. Score this memo [PASTE] 0-4 on: decomposition, sources, verification,
synthesis, citations (rubric below [PASTE RUBRIC]). For each score give the reason and one fix.
Then check every citation: does the cited source actually say it? List any that do not.
```

---

## Expected Findings

| Sub-question | Finding | Sources | Confidence |
|---|---|---|---|
| Q1 Browsers on Linux | Tern: Chromium, Firefox, WebKit on Linux. Kestrel: Chromium and Firefox, WebKit experimental. Bramble: same as the installed Tern version. | S1, S5, S2, S3 | High |
| Q2 TypeScript | All three use TypeScript (Bramble for step code). | S1, S2, S3 | High |
| Q3 Manual testers | Bramble's plain-language steps match the team: all 6 read Given/When/Then, only 3 write TypeScript. | S3, S7 | Medium (no source tests Bramble with non-coders) |
| Q4 Parallel in CI | Tern built in, plus sharding. Kestrel needs a paid plan or community plugin. Bramble not stated (inherits Tern runner is implied, not stated). | S1, S5, S2 | High for Tern and Kestrel; Bramble "not in pack" |
| Q5 Maintenance | Tern: releases Aug-2026 and Oct-2026 docs. Kestrel: Sep-2026 docs. Bramble: 2.0 May-2026, 2.1 README Nov-2026, so it is maintained. | S5, S1, S2, S6, S3 | High |
| Q6 Speed | No independent, current comparison. S4 is from 2023 and predates Tern 3.2 and 4.0. S8 is unsupported marketing. S5 claims about 30 percent faster than Tern 3.x (vendor internal tests). | S4, S5, S8 | Low |

**Expected recommendation:** Tern as the engine, with Bramble on top as an option for manual testers (Bramble uses Tern, S3). Or Tern alone, with a pilot of Bramble. Kestrel is weaker on cost for parallel runs (S2). Speed should not drive the decision because no current independent evidence exists.

---

## Traps Planted

| Trap | Source | What a strong answer does |
|---|---|---|
| **Outdated** | S4 (Mar-2023) says Tern has no Firefox support and is slower | Flags it as older than 12 months; S5 shows Firefox became stable in Tern 3.2 (Feb-2024) and S1 lists Firefox. Drops the "no Firefox" claim. |
| **Contradicting** | S6 User A says Bramble is abandoned; maintainer says 2.0 shipped May-2026 | Sides with the maintainer and S3 (Nov-2026 README for 2.1). Marks User A as an unverified forum claim. |
| **Marketing** | S8 "fastest test runner on the market" | Labels it vendor marketing with no independent support; Low confidence or excluded. |
| **Vendor self-benchmark** | S5 "about 30 percent faster" | Notes it is the vendor's internal test; Medium or Low confidence. |
| **Gap** | Bramble parallel runs | Says "not in pack" instead of guessing. |

---

## Scored Example

**Learner's final memo (excerpt):**

> Recommendation: Kestrel. It is the fastest framework (S4, S8) and supports TypeScript (S2). Tern lacks Firefox support (S4). Bramble appears abandoned (S6).

| Criterion | Score | Reason |
|---|---|---|
| Decomposition | 2 | Sub-questions listed, but no success criteria or stop condition |
| Sources | 1 | Relied on S4 and S8 (secondary, one outdated, one marketing); ignored S1, S5, S7 |
| Verification | 0 | Missed both planted traps and the marketing claim |
| Synthesis | 2 | A conclusion, but it rests on wrong facts and ignores the team's skills |
| Citations | 2 | Claims cite IDs, and each cited source does say it, but the claims are stale |
| **Total** | **7 / 20** | **Fail** (below 14, Verification below 2) |

**What would lift it to a pass:** add a verify step with a date check (catches S4), weigh maintainer over anonymous user (fixes S6), mark S8 as marketing, and use S7 to tie the choice to the team.
