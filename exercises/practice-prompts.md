# Practice Prompts: Research Chain

Short tasks for each step of the research chain. Each takes 5 to 10 minutes. Write the prompt, run it, then compare your result with the **expected outcome**. All organisations are fictional.

```
Scope -> Decompose -> Plan -> Gather -> Extract (evidence log) -> Verify -> Synthesise -> Review
```

Templates for every step: [research-prompt-templates.md](../templates/research-prompt-templates.md). Full tests: [evaluation-areas](evaluation-areas/README.md).

| # | Step | Type | Module |
|---|---|---|---|
| 1-3 | Scope | Technical, General, General | M2 |
| 4-5 | Decompose | Technical, General | M2 |
| 6-8 | Plan and queries | Technical, General, Technical | M3 |
| 9-10 | Extract | Technical, General | M4 |
| 11-14 | Verify | Technical, General, Technical, General | M5 |
| 15-17 | Synthesise | Technical, General, Technical | M6 |
| 18-19 | Review | General, Technical | M6 |

---

## Scope (Module 2)

### P1. Scope a flaky-test question (Technical)

**Task:** Turn "Why are our UI tests flaky?" into a scoped question for a QA lead at Northwind Logistics. State audience, purpose, time window and which test suites are in scope.

**Expected outcome:** 2-3 sentences naming the audience, a purpose (for example, pick the top 3 causes to fix this quarter), a time window (for example, the last 30 runs) and the suites in scope, plus a list of assumptions.

### P2. Scope a laptop purchase (General)

**Task:** Turn "What laptop should I buy?" into a scoped question for a student.

**Expected outcome:** budget, main uses, required battery life or weight, region for prices, and a date boundary for reviews.

### P3. Scope a policy question (General)

**Task:** Turn "Can staff work from abroad?" into a scoped question for an HR manager at Acme Clinic (fictional).

**Expected outcome:** countries in scope, length of stay, that the answer is research and not legal advice, and who will act on it.

---

## Decompose (Module 2)

### P4. Decompose a database choice (Technical)

**Task:** Write a prompt that splits "Should our team move from a relational database to a document database?" into 4-6 sub-questions with a stop condition.

**Expected outcome:** non-overlapping sub-questions (data shape, query patterns, migration effort, team skills, cost, risk), success criteria and a stop condition such as "each sub-question has one primary source".

### P5. Decompose a city move (General)

**Task:** Decompose "Should I move to a new city for a job offer?" into sub-questions.

**Expected outcome:** cost of living, salary after tax, commute, housing, personal factors; each answerable, with a note on which need personal input and which need research.

---

## Plan and queries (Module 3)

### P6. Plan before searching (Technical)

**Task:** Ask the AI for a research plan, not an answer, for "How should we test an API with rate limiting?" Ask it to mark primary and secondary sources.

**Expected outcome:** a table of sub-questions, the sources for each (official API docs and relevant standards as primary, blogs as secondary), and an order of work. No answer yet.

### P7. Design queries (General)

**Task:** Write a prompt that produces five search queries for "best time of year to visit a national park", including one aimed at an official source and one that looks for disagreement.

**Expected outcome:** five queries with an expected result and a failure sign for each.

### P8. Primary or secondary (Technical)

**Task:** Give the AI a list of six source types (vendor docs, release notes, a conference talk, a forum answer, a benchmark blog, a standards document) and ask it to classify and rank them for "Does library X support feature Y?"

**Expected outcome:** release notes and vendor docs ranked first for "supports", with a note that vendor docs can lag behind releases; forum and blog marked secondary.

---

## Extract (Module 4)

### P9. Evidence log from release notes (Technical)

**Task:** Paste three short (invented) release note entries and ask for an evidence log with Claim, Quote, Source ID, Publication date.

**Expected outcome:** one row per claim, exact quotes, no facts the notes do not state.

### P10. Long document in sections (General)

**Task:** Write a prompt that extracts claims from a long public report one section at a time, then merges the logs and removes duplicates.

**Expected outcome:** a per-section instruction with fixed columns, a merge step, and a "No evidence found" row for empty sections.

---

## Verify (Module 5)

### P11. Spot the outdated source (Technical)

**Task:** Give two sources: a 2022 blog saying "Tool T does not support Linux" and 2026 docs saying it does. Ask the AI to verify with today's date stated.

**Expected outcome:** the 2022 claim flagged as superseded, the 2026 docs win, confidence High with the reason.

### P12. Resolve a contradiction (General)

**Task:** Two sources disagree on a museum's opening hours (official site vs a travel blog). Write a verify prompt.

**Expected outcome:** the official site wins as primary and newer, and the answer suggests checking on the day.

### P13. Catch a hallucinated citation (Technical)

**Task:** Paste an AI answer that cites "S4" for a claim S4 does not make. Write a prompt that checks every citation against the sources.

**Expected outcome:** the bad citation found, with the matching words (or "none") quoted for each citation.

### P14. Label confidence (General)

**Task:** Ask the AI to add High / Medium / Low confidence labels, with reasons, to five findings about a local recycling scheme (two from the council site, two from a newspaper, one from a neighbour).

**Expected outcome:** council claims High, newspaper claims Medium unless cross-checked, neighbour Low; each with a one-line reason.

---

## Synthesise (Module 6)

### P15. Synthesis, not summary (Technical)

**Task:** Give a verified evidence log on three logging libraries and ask for a recommendation. Forbid a source-by-source summary.

**Expected outcome:** a 2-3 sentence answer, a matrix with source IDs, trade-offs and confidence.

### P16. Decision memo (General)

**Task:** Write a prompt that turns a verified log on two gym memberships into a one-page decision memo with what would change the answer.

**Expected outcome:** recommendation, cost comparison, trade-offs, open questions, a "this would change my mind" line.

### P17. Incident summary (Technical)

**Task:** Turn a verified incident timeline into a 200-word blameless summary with root cause and top 3 fixes.

**Expected outcome:** systems and processes named, no individuals blamed, every claim with a source ID, fixes in priority order.

---

## Review (Module 6)

### P18. Score with the rubric (General)

**Task:** Paste a short research answer on a holiday destination and ask the AI to score it with the five-criterion rubric from [evaluation-areas/README.md](evaluation-areas/README.md).

**Expected outcome:** a score table with reasons and one fix per criterion.

### P19. Critique and revise (Technical)

**Task:** Write a two-step prompt: first critique a test-tool comparison, then rewrite it using only the fixes listed.

**Expected outcome:** a numbered fix list, then a revised answer where every fix is visible and no new unsourced claim appears.
