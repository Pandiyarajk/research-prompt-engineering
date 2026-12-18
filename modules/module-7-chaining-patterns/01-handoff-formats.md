# Module 7: Chaining Patterns

## Lesson 1: Handoff Formats

---

## 🎯 Lesson Overview

**Time Required:** 45 minutes
**Difficulty:** Advanced
**Prerequisites:** Modules 1 to 6

A research chain is only as strong as its joins. Each step hands its output to the next one, and if that
output is loose free text, the next step has to guess what it means. This lesson shows how to give every
step a **handoff format**: a fixed structure that the next step can read, check and build on. You will
design four of them: the research brief, the plan table, the evidence log and the verify report.

---

## 📚 What a Handoff Format Is

A **handoff format** is the structured output of one step that the next step takes as input (glossary).
It has three parts:

```
┌──────────────────────────────────────────────────────────────────────┐
│  ONE HANDOFF                                                         │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│   Step N                 Handoff                  Step N+1           │
│  ┌────────┐      ┌─────────────────────┐      ┌──────────────┐       │
│  │ prompt │ ───► │ 1. fixed fields or  │ ───► │ input check  │       │
│  │        │      │    columns          │      │  pass? ──────┼─► work│
│  └────────┘      │ 2. IDs that persist │      │  fail? ──────┼─► stop│
│                  │ 3. explicit gaps    │      └──────────────┘  and  │
│                  │    ("not found")    │                      report │
│                  └─────────────────────┘                             │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

1. **Fixed fields or columns.** The same names, in the same order, every time.
2. **IDs that persist.** Q1 stays Q1 from Decompose to the final report. Source S4 stays S4. Row R12
   stays R12. Citations only work if IDs never change.
3. **Explicit gaps.** "Not found", "No evidence", "UNKNOWN". A blank cell is ambiguous; a gap marker
   is information.

### Why free text breaks chains

Free text looks fine to a person and fails in a chain for four reasons:

| Problem | What happens in the next step |
|---|---|
| No fixed structure | The next prompt extracts the wrong part, or misses an item buried in a paragraph |
| Facts and opinions mixed | A guess in step 3 becomes a "finding" in step 5 |
| No IDs | The synthesis cannot cite; the reviewer cannot trace a claim back |
| Gaps hidden in prose | "Sources mostly agree" hides the one sub-question with no evidence |

Each step also tends to smooth and summarise what it receives. Over five or six steps, small losses add
up: a caveat dropped here, a date dropped there. A fixed format makes those losses visible, because a
missing column or ID is easy to spot.

### The four core formats

The course templates already name a handoff format for each step. Four of them carry most of the chain:

| Format | Produced by | Read by | Core fields |
|---|---|---|---|
| Research brief | Scope (+ Decompose) | Plan, and every later step | Scoped question, audience, purpose, boundaries, sub-questions with IDs, success criteria, stop condition |
| Plan table | Plan | Gather, Extract | Sub-q ID, sources, P/S, queries, order, notes |
| Evidence log | Extract | Verify, Synthesise | `# | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S` |
| Verify report | Verify | Synthesise, Review | The log plus Outdated?, Contradiction, Cross-check, Confidence; and a caveat list |

The research brief is special: it travels with the chain. Every later prompt gets the brief again, so no
step loses sight of the question.

---

## 🔑 Rules for Good Handoff Formats

| Rule | Why |
|---|---|
| Name every field and keep the order | The next prompt can refer to fields by name |
| One item per row or line | Rows can be checked, counted and cited one by one |
| IDs are assigned once and never renumbered | Citations stay valid across the whole chain |
| Gaps use a fixed marker | "Not found" can be counted; silence cannot |
| Keep facts, judgements and notes in separate fields | Opinions do not turn into findings |
| Every format has an input check | The next step stops on a broken handoff instead of guessing |
| Prefer tables or labelled lists over prose | Easier to check by eye and by prompt |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak Prompt (a step with no handoff format)

```
Read these sources and tell me what they say about my sub-questions.
```

**What goes wrong:**

- The answer comes back as paragraphs, one per source, with no sub-question IDs.
- Quotes and paraphrases are mixed, and you cannot tell which is which.
- A sub-question with no evidence is simply not mentioned.
- The verify step that follows has to re-read the sources to find out what was claimed.

### ✅ Strong Prompt (output format plus an input check for the next step)

```
Read the sources below and fill an evidence log.

Research brief (do not change it): [PASTE BRIEF]
Sources: [PASTE SOURCE PACK, each with an ID S1..Sn]
Access date: [TODAY]

Output: one markdown table with exactly these columns, in this order:
# | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S

Rules:
- Row IDs R1, R2, ... in order. Never reuse or renumber.
- Sub-q must be one of the IDs in the brief.
- Quote: exact words. If you paraphrase, write "(paraphrase)" in Claim.
- Source: the source ID (S1..Sn) only.
- Unknown publication date: write "undated".
- For every sub-question with no evidence, add one row:
  Claim = "No evidence found", other fields "n/a".
After the table, write one line:
COVERAGE: Q1=<rows> Q2=<rows> ... (count of rows per sub-question)
```

And the input check at the start of the **next** step (Verify):

```
Before verifying, check the evidence log you received:
1. Are all 9 columns present, in the stated order?
2. Is every Sub-q an ID from the brief?
3. Is every Source an ID from the source list?
4. Does every sub-question have at least one row (evidence or "No evidence found")?
5. Does the COVERAGE line match the table?
If any check fails, output "INPUT CHECK FAILED", list the failures,
and stop. Do not verify a broken log.
```

**Why it works:**

- The format is fixed, so the next step can be written once and reused.
- IDs tie every claim to a sub-question and a source.
- The "No evidence found" row and the COVERAGE line make gaps countable.
- The input check catches a broken handoff at the join, where it is cheap to fix.

---

## 🛠️ Worked Example 1 (technical): A chain for choosing a contract-testing approach

**Scoped question:** "Should the fictional Contoso Payments QA team add consumer-driven contract tests
between its web front end and three internal REST services, given a team of five, CI on Linux containers,
and a decision needed this quarter?"

### Step 1: Research brief (Scope + Decompose)

**Sample output:**

```
RESEARCH BRIEF v1
Scoped question: Should the Contoso Payments QA team (5 people) add
  consumer-driven contract tests between the web front end and three
  internal REST services this quarter?
Audience: QA lead and engineering manager
Purpose: go / no-go decision and, if go, a pilot plan
Boundaries: open-source approaches only; public docs and articles from
  the last 3 years; source pack only, no live search
Sub-questions:
  Q1 What problem do contract tests solve that our end-to-end tests do not?
  Q2 What setup and upkeep do they need (broker, CI steps, ownership)?
  Q3 What failure modes do teams report?
  Q4 What is the smallest useful pilot?
Success criteria: each Q has at least one primary source (official docs)
Stop condition: all four Qs covered, or the 8-source pack exhausted
```

Note that the brief carries the stop condition and success criteria. Later steps check against them.

### Step 2: Plan table

**Sample output (shortened):**

| Sub-q | Sources | P/S | Queries | Order | Notes |
|---|---|---|---|---|---|
| Q1 | S1, S2 | P, S | n/a (pack) | 1 | S2 is a blog; use for examples only |
| Q2 | S1, S3 | P, P | n/a | 2 | S3 is the broker's own docs |
| Q3 | S4, S5, S6 | S, S, S | n/a | 3 | All secondary; flag for cross-check |
| Q4 | S1, S7 | P, S | n/a | 4 | |

### Step 3: Evidence log (from the strong prompt above)

**Sample output (shortened):**

| # | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S |
|---|---|---|---|---|---|---|---|---|
| R1 | Q1 | Contract tests check each consumer's expectations of a provider without running both together | "..." | S1 | pack | 2025-03 | 2026-12-18 | P |
| R2 | Q2 | A shared store for contracts is recommended | "..." | S3 | pack | 2026-01 | 2026-12-18 | P |
| R3 | Q3 | Teams report contracts going stale when nobody owns them (paraphrase) | "..." | S5 | pack | 2024-08 | 2026-12-18 | S |
| R4 | Q4 | No evidence found | n/a | n/a | n/a | n/a | n/a | n/a |

```
COVERAGE: Q1=2 Q2=3 Q3=3 Q4=0 (one "No evidence found" row)
```

### Step 4: Input check in Verify

**Sample output:**

```
INPUT CHECK: passed 5 of 5.
Note: Q4 has only a "No evidence found" row. The success criterion
"each Q has at least one primary source" is not met for Q4.
Proceeding with verification of Q1 to Q3. Q4 is reported as a gap.
```

The check did two things: it confirmed the log was well formed, and it compared coverage with the brief's
success criteria. Without the COVERAGE line, the missing pilot evidence would most likely have been
filled in by the synthesis from general knowledge.

### Step 5: Verify report

**Sample output (shortened):**

| # | ... | Outdated? | Contradiction | Cross-check | Confidence |
|---|---|---|---|---|---|
| R1 | ... | No | None | R2 (S3) consistent | High: official docs, consistent |
| R3 | ... | No | None | Not cross-checked | Low: one blog post |

```
CAVEAT LIST: R3 (single secondary source)
GAPS: Q4 (no evidence)
```

The synthesis now receives a clean table, a caveat list and a gap list. It cannot honestly recommend a
pilot size, so the decision memo says "go, pilot size to be set by the QA lead" instead of inventing one.

---

## 🛠️ Worked Example 2 (general): Planning a return-to-study decision

**Scoped question:** "Should a working adult at the fictional Northwind Logistics take a part-time,
two-year evening diploma in data analysis, or a set of short online courses, given about 8 hours a week
and a fixed budget?"

### The free-text chain (first try)

The learner ran the chain with free text between steps. The plan step said:

```
I'd look at course pages, some reviews, and maybe forum posts about
workload. The diploma seems more respected but the short courses are
flexible. Cost is probably similar overall.
```

The next step (gather) read "cost is probably similar" as a finding. By the synthesis it had become
"costs are similar (see plan)". No source ever said so.

### The same chain with handoff formats

**Research brief (shortened):**

```
Sub-questions:
  Q1 Weekly time needed for each option
  Q2 Total cost for each option, including fees and materials
  Q3 How employers in the region view each option
Stop condition: Q1 and Q2 answered from official course pages;
  Q3 from at least two independent sources
```

**Plan table (shortened):**

| Sub-q | Sources | P/S | Notes |
|---|---|---|---|
| Q1 | Diploma prospectus (S1), course pages (S2, S3) | P | |
| Q2 | S1 fee page, S2, S3 price pages | P | Check for exam or material fees |
| Q3 | Job ads (S4), a careers article (S5) | S | Opinion; needs cross-check |

The plan now has no "probably" claims. Guesses either become sub-questions or stay out.

**Evidence log rows for Q2 (illustrative figures):**

| # | Sub-q | Claim | Quote | Source | ... | P/S |
|---|---|---|---|---|---|---|
| R4 | Q2 | Diploma fee is 3,200 per year | "Annual tuition: 3,200" | S1 | ... | P |
| R5 | Q2 | Short courses total 900 for four courses | "225 per course" | S2 | ... | P |
| R6 | Q2 | Diploma exam fees are extra | "Examination fees are charged separately" | S1 | ... | P |

The "similar cost" guess is gone. The real figures (illustrative here) differ by a factor of about seven,
and R6 shows a further cost the free-text plan never mentioned.

**What you learned:** a handoff format does not only help machines. It stops your own guesses from being
promoted to findings as they move down the chain.

---

## 🌍 Real-World Scenario

**Role:** a policy officer at a fictional city council, "Lakemere Borough Council".

**Context:** The officer is asked to brief councillors on how other towns run late-night bus services.
She uses an AI chain over three days: one session to plan, another to gather from public reports, a third
to write the briefing. Each session starts fresh, with no memory of the last.

### What went wrong first

At the end of day one she saved the AI's plan as a paragraph. On day two she pasted it in and asked for
evidence. On day three she pasted the day-two answer and asked for the briefing.

The briefing said: "Most towns that tried late-night buses kept them." When a councillor asked which towns,
she could not say. The day-two answer had mentioned five towns in prose, with no sources attached, and the
day-three session had turned "three of five kept them, two had no data" into "most".

### The fix: a brief that travels and a log that persists

She rebuilt the chain with handoff formats.

```
RESEARCH BRIEF v2 (paste at the top of every session)
Scoped question: How have comparable towns (population 50,000 to
  150,000, same country) run late-night bus pilots since 2020, and
  which were kept after the pilot?
Sub-questions:
  Q1 Which towns ran pilots? (list)
  Q2 For each, was it kept, stopped, or unknown?
  Q3 What reasons were given?
Rules for every session:
  - Keep town IDs T1..Tn and source IDs S1..Sn from earlier sessions.
  - "Unknown" is a valid answer for Q2. Never infer it.
```

Day two now ended with an evidence log and a per-town table:

| Town | Pilot years | Outcome | Rows | Confidence |
|---|---|---|---|---|
| T1 | 2021 to 2022 | Kept | R2, R3 | High |
| T2 | 2022 | Stopped | R5 | Medium |
| T3 | 2023 | Kept | R7 | High |
| T4 | 2021 | Unknown | none | n/a |
| T5 | 2022 to 2023 | Kept | R9 | Medium |

Day three started with an input check: "Count towns by Outcome. Do not use 'most', 'many' or 'few'; give
counts." The briefing said: "Of five comparable towns, three kept their service, one stopped it, and for
one we found no public outcome."

### Outcome

The councillors received counts with sources. When one asked about the stopped pilot, the officer had the
row ID and the source to hand. The brief and log were filed with the briefing, so the next officer asked to
update it could start from day two, not day one. (Towns and outcomes are fictional.)

**What this shows:** across sessions, the handoff format is the only memory the chain has.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Free-text output between steps | The next step misreads or drops items | Give every step a fixed table or labelled list |
| IDs renumbered at each step | Citations point to the wrong row | Assign IDs once; tell every prompt "never renumber" |
| Blank cells for gaps | Gaps vanish in the next step | Use a fixed marker: "No evidence found", "UNKNOWN" |
| Guesses in the plan | "Probably" turns into a finding later | Turn guesses into sub-questions, or leave them out |
| Brief not passed to later steps | The synthesis drifts from the scoped question | Paste the brief at the top of every step |
| No input check | A broken log is verified and synthesised anyway | Start each step with a check and a stop rule |
| Format too big | Prompts hit context limits; the AI fills columns badly | Keep only fields a later step actually uses |

---

## 📝 Exercises

### Exercise 1: Audit one join

Take a chain you ran in Modules 4 to 6. Pick one handoff (for example Extract to Verify). List every field
the second step actually used, and every item that was lost or reworded on the way.

**Expected outcome:** a short list of losses, and a field list for a handoff format that would have
prevented them.

### Exercise 2: Write an input check

Write an input check for the Synthesise step. It should test the verify report: columns present, every
row has a confidence label, the caveat list and gap list are present.

**Expected outcome:** a numbered check list of 4 to 6 items, ending with "INPUT CHECK FAILED ... stop".
Run it once on a deliberately broken report (delete a column) and confirm it stops.

### Exercise 3: A brief that travels

Write a research brief for a new question of your own, with sub-question IDs, success criteria and a stop
condition. Use it at the top of two separate sessions.

**Expected outcome:** both sessions use the same IDs, and the second session's output can be pasted into a
third step without editing.

---

## ✅ Key Takeaways

- A handoff format is the structured output one step gives the next: fixed fields, persistent IDs and
  explicit gaps.
- Free text between steps lets guesses become findings and hides gaps.
- The four core formats are the research brief, the plan table, the evidence log and the verify report.
- The research brief travels with the chain: paste it into every step.
- Every step starts with an input check and stops on a broken handoff.
- Across sessions, the handoff formats are the chain's only memory.

---
**Next:** [Lesson 2: Critique and Reflection Loops](02-critique-and-reflection-loops.md)
