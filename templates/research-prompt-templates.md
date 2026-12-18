# Research Prompt Templates

Copyable prompts for every step of the research chain. Replace each `[PLACEHOLDER]` before use. Each template states its **handoff format**, so the output of one step pastes straight into the next.

```
Scope -> Decompose -> Plan -> Gather -> Extract (evidence log) -> Verify -> Synthesise -> Review
(plus a Query template for Gather and a Final report template after Review)
```

---

## Table of Contents

1. [Scope](#1-scope)
2. [Decompose](#2-decompose)
3. [Plan](#3-plan)
4. [Query](#4-query)
5. [Extract to evidence log](#5-extract-to-evidence-log)
6. [Verify](#6-verify)
7. [Synthesise](#7-synthesise)
8. [Critique](#8-critique)
9. [Final report](#9-final-report)
10. [Tips for every step](#tips-for-every-step)

---

## 1. Scope

```
You are a research assistant helping [AUDIENCE].
Rewrite this question as a scoped question: "[ORIGINAL QUESTION]"

Context:
- Audience: [WHO WILL READ THE ANSWER]
- Purpose: [WHAT DECISION OR ACTION THE ANSWER SUPPORTS]
- Boundaries: time [DATE RANGE], region [REGION], depth [ONE-PAGE MEMO / FULL REPORT]
- Out of scope: [WHAT TO IGNORE]
- Evidence: [LIVE SEARCH / SOURCE PACK ONLY]

Output (handoff format):
1. Scoped question in 2-3 sentences
2. Assumptions you made, as a list
Do not answer the question yet.
```

**Example usage:** "[ORIGINAL QUESTION]" = "Which test framework should we use?", Audience = "QA team lead", Evidence = "source pack only".

---

## 2. Decompose

```
Split this scoped question into [4-7] sub-questions.

Scoped question: [PASTE SCOPE OUTPUT]

For each sub-question give: ID (Q1..Qn), the sub-question, and what a good answer looks like.
Sub-questions must not overlap and together must cover the scoped question.

Then state:
- Success criteria: [WHAT MUST BE KNOWN TO ANSWER], or propose them
- Stop condition: [E.G. EVERY SUB-QUESTION HAS ONE PRIMARY SOURCE, OR BUDGET OF N SEARCHES USED]

Output (handoff format): a markdown table | ID | Sub-question | Good answer looks like |, then two short lists.
```

---

## 3. Plan

```
Create a research plan before gathering anything.

Sub-questions: [PASTE DECOMPOSE TABLE]
Available sources: [SOURCE PACK INDEX: ID, TITLE, TYPE, DATE] or [TOOL CAPABILITIES, E.G. WEB SEARCH]

For each sub-question list:
- Sources to use first, marked Primary or Secondary
- Search queries to run (if live search is available)
- Order of work

Flag sources older than [N MONTHS] and sources with a commercial interest.

Output (handoff format): table | Sub-question | Sources | Primary/Secondary | Queries | Notes |
```

---

## 4. Query

```
Write search queries for this sub-question: "[SUB-QUESTION]"

Context: [SCOPED QUESTION AND BOUNDARIES]

Give [3-5] queries:
- one broad query
- one with exact terms in quotes
- one aimed at a primary source (official docs, the regulation text, the vendor's own page)
- one aimed at a date range: [DATE RANGE]
- one that looks for disagreement (e.g. "[TOPIC] problems", "[TOPIC] criticism")

For each query, say what you expect to find and how you will know the query failed.
Output (handoff format): numbered list | Query | Expected result | Failure sign |
```

---

## 5. Extract to evidence log

```
Read the sources below and fill an evidence log.

Sub-questions: [PASTE IDS AND SUB-QUESTIONS]
Sources: [PASTE SOURCE PACK OR SEARCH RESULTS]
Access date: [TODAY]

Columns: # | Sub-q | Claim | Quote (exact words) | Source | URL (or "pack") | Publication date | Access date | P/S

Rules:
- Quote exactly. If you paraphrase, write "(paraphrase)" in the Claim column.
- One claim per row.
- Use only the sources given. Never add facts from memory.
- If a sub-question has no evidence, add a row "No evidence found".

Output (handoff format): the evidence log as a markdown table.
```

**Long documents:** process one section at a time with the same columns, then merge the logs.

---

## 6. Verify

```
Verify this evidence log. Today is [DATE].

Evidence log: [PASTE]

For each row:
1. Recency: is it older than [N MONTHS] or superseded by a newer source? Name the newer one.
2. Contradiction: does another row disagree? Name both IDs, pick the winner, give the reason
   (primary over secondary, newer over older, independent over vendor-stated).
3. Cross-check: is it confirmed by at least one independent source? Name it.
4. Citation check: does the source actually say this? Quote the matching words.
5. Confidence label: High / Medium / Low, with a one-line reason.

Also list: marketing claims, recollections, and any claim you could not check.

Output (handoff format): the evidence log plus columns | Outdated? | Contradiction | Cross-check | Confidence |
```

---

## 7. Synthesise

```
Using only the verified evidence log, answer the scoped question.

Scoped question: [PASTE]
Verified evidence log: [PASTE]

Write:
1. Answer: [2-3 SENTENCES]
2. Supporting findings: grouped by sub-question, each with source IDs
3. Comparison matrix (if comparing options): rows [OPTIONS], columns [CRITERIA], each cell with source IDs
4. Trade-offs and risks
5. Confidence: overall label and why
6. Open questions and what would change the answer

Rules:
- Combine findings into a conclusion. Do not summarise each source in turn.
- Cite a source ID after every factual claim.
- Leave out Low confidence claims, or label them clearly.
- Mark illustrative numbers as illustrative.
```

---

## 8. Critique

```
Act as a strict reviewer of research output.

Scoped question: [PASTE]
Evidence log: [PASTE]
Draft answer: [PASTE]

1. Score 0-4 on each criterion: decomposition, sources, verification, synthesis, citations.
   Rubric: [PASTE RUBRIC OR LINK TEXT]
2. For each score give the reason and one concrete fix.
3. Check every citation: does the cited source say it? List any that do not.
4. List claims with no citation.
5. List any conclusion that goes further than the evidence.

Output (handoff format): score table, then a numbered fix list in priority order.
```

---

## 9. Final report

```
Write the final research report for [AUDIENCE].

Inputs:
- Scoped question: [PASTE]
- Revised answer after critique: [PASTE]
- Evidence log (verified): [PASTE]

Structure:
1. Title and date
2. Question (scoped)
3. Answer in [N] sentences
4. Key findings with confidence labels and source IDs
5. Comparison matrix or timeline (if relevant)
6. Risks, trade-offs, open questions
7. Method: sources used, date range, what was out of scope, stop condition reached
8. Sources: ID, title, publication date, access date, URL or "pack"

Length: [MAX WORDS]. Tone: [PLAIN / FORMAL]. No facts beyond the evidence log.
```

---

## Tips for every step

| Tip | Why |
|---|---|
| Paste the previous step's output in full | The next step works only with what you give it |
| Keep the same source IDs from start to end | Citations stay checkable |
| State today's date in Verify | The AI cannot judge "outdated" without it |
| Ask for "not found" rows | Gaps become visible instead of being filled with guesses |
| Keep private data out of every prompt | Research prompts are often shared and reused |
