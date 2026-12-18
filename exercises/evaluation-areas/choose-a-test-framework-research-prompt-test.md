# Research Prompt Test: Choose a Test Framework

## Overview

This test checks whether you can run a full research chain on a technical decision. You work only from the fixed source pack below. Do not use live search.

**Scenario:** Northwind Logistics (fictional) has a web app for booking freight. The QA team of 6 (3 manual testers, 3 automation engineers) wants one end-to-end web test framework. The app is built in TypeScript. Tests must run in the company's CI on Linux, in Chromium and Firefox at least, and manual testers should be able to read and later write simple tests. The team lead asks: "Which framework should we pick, and why?" The three candidates are fictional: **Tern**, **Kestrel** and **Bramble**.

**Today's date for this test:** Dec-01-2026.

---

## How to Use This Test

| Part | What you write | Suggested time |
|---|---|---|
| A. Scope and decompose | Prompts 1 and 2 | 10 min |
| B. Plan and extract | Prompts 3 and 4 | 15 min |
| C. Verify | Prompt 5 | 10 min |
| D. Synthesise and review | Prompts 6 and 7 | 15 min |

Score yourself with the rubric in [README.md](README.md).

---

## Part A: Scope and Decompose

### A1. Scope (Write)

**Task:** Write a prompt that turns the team lead's question into a scoped question. It must state audience, purpose and boundaries (languages, browsers, CI, team skills, date).

```
[Your prompt here]
```

### A2. Decompose (Write)

**Task:** Write a prompt that splits the scoped question into 4 to 7 sub-questions, each answerable from the source pack. Ask for success criteria and a stop condition.

```
[Your prompt here]
```

---

## Part B: Plan and Extract

### B1. Plan (Write)

**Task:** Write a prompt that maps each sub-question to the source IDs most likely to answer it, and flags primary versus secondary sources. Handoff format: a table.

```
[Your prompt here]
```

### B2. Extract (Write)

**Task:** Write a prompt that reads the source pack and fills an evidence log with columns: Claim, Quote, Source ID, Publication date, Sub-question. The AI must quote, not paraphrase, and must not add facts from outside the pack.

```
[Your prompt here]
```

---

## Part C: Verify

### C1. Verify (Write)

**Task:** Write a prompt that checks the evidence log for outdated claims and contradictions, cross-checks each key claim, and adds a confidence label (High / Medium / Low) with a reason.

```
[Your prompt here]
```

**Short answer:** Which two sources did you treat with care, and why?

---

## Part D: Synthesise and Review

### D1. Synthesise (Write)

**Task:** Write a prompt that produces a one-page decision memo: recommendation, comparison matrix, trade-offs, confidence, open questions. Every claim cites a source ID.

```
[Your prompt here]
```

### D2. Review (Write)

**Task:** Write a critique prompt that scores the memo against the five rubric criteria and lists fixes.

```
[Your prompt here]
```

---

## Source Pack

All sources are fictional and written for this test. Treat them as the only evidence.

**S1. Tern official documentation, "Browser support" page. Published Oct-2026.**
> Tern 4.0 runs tests in Chromium, Firefox and WebKit on Windows, macOS and Linux. Tests are written in TypeScript or JavaScript. Parallel runs are built in and need no plugin.

**S2. Kestrel official documentation, "Getting started". Published Sep-2026.**
> Kestrel 7 supports Chromium-based browsers and Firefox. WebKit support is experimental. Tests are written in JavaScript or TypeScript. Parallel runs need the paid Kestrel Cloud plan or a community plugin.

**S3. Bramble project README. Published Nov-2026.**
> Bramble 2.1 lets you write tests as plain-language steps ("Given I open the booking page") backed by TypeScript step code. It drives browsers through Tern under the hood, so browser support matches the installed Tern version.

**S4. Blog post, "Kestrel vs Tern: which is faster?", by an independent consultant. Published Mar-2023.**
> In our benchmark of 200 tests, Kestrel finished in 9 minutes and Tern in 14. Tern also had no Firefox support at the time, which ruled it out for us.

**S5. Tern release notes, version 4.0. Published Aug-2026.**
> New: sharding across CI machines. Changed: Firefox support moved from preview to stable in version 3.2 (Feb-2024). Average suite time cut by about 30 percent versus 3.x in our internal tests.

**S6. Community forum thread, "Is Bramble maintained?". Published Jun-2026.**
> User A: The last Bramble release was 18 months ago, I think it is abandoned.
> User B (Bramble maintainer): We shipped 2.0 in May-2026 and plan 2.1 for autumn.

**S7. Northwind Logistics internal QA skills survey (fictional). Published Nov-2026.**
> 3 of 6 team members can write TypeScript. All 6 can read Given/When/Then scenarios. 2 manual testers want to write tests within 3 months.

**S8. Vendor comparison page published by Kestrel's maker. Published Oct-2026.**
> Kestrel is the only framework in its class with time-travel debugging and the fastest test runner on the market.
