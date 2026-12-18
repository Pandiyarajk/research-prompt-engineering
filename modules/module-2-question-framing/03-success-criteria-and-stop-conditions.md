# Module 2: Question Framing

## Lesson 3: Success Criteria and Stop Conditions

---

## 🎯 Lesson Overview

**Time Required:** 40 minutes
**Difficulty:** Beginner
**Prerequisites:** Module 1, Lessons 2.01 and 2.02

Research with AI never runs out of things to look at. Without a definition of "done", you either stop too early with a thin answer or keep going long after the answer is clear. This lesson shows you how to write success criteria for each sub-question and stop conditions for the whole chain, before you gather anything.

---

## 📚 Two Ideas: Success Criteria and Stop Conditions

**Success criteria** describe what a good answer contains. They are written per sub-question and for the final answer.

A **stop condition** is the rule that says research is enough. There are three kinds: criteria met, budget used, or sources exhausted.

```
┌──────────────────────────────────────────────────────────────────┐
│  WHEN DOES RESEARCH STOP?                                        │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│   Gather ──► Check ──► Any stop condition true? ──no──► Gather   │
│                               │                                  │
│                              yes                                 │
│                               │                                  │
│         ┌─────────────────────┼─────────────────────┐            │
│         ▼                     ▼                     ▼            │
│   CRITERIA MET          BUDGET USED          SOURCES EXHAUSTED   │
│   Every sub-question    Time, queries or     New searches return │
│   meets its criteria    steps used up        nothing new         │
│         │                     │                     │            │
│         ▼                     ▼                     ▼            │
│   Synthesise with       Synthesise and       Synthesise and      │
│   normal confidence     mark gaps as         state the evidence  │
│                         "not researched"     is thin; lower      │
│                                              confidence          │
└──────────────────────────────────────────────────────────────────┘
```

All three outcomes are legitimate. The point is that you choose the rule in advance and report honestly which one ended the research.

### Writing Success Criteria

Good criteria are **checkable**. Someone else should be able to look at the answer and say yes or no.

| Weak criterion | Checkable criterion |
|---|---|
| "A good overview" | "Covers all 4 options on the same 3 criteria" |
| "Reliable sources" | "Each claim has at least one primary source; key numbers are cross-checked in a second, independent source" |
| "Up to date" | "Every source published or updated within the last 24 months, with the date recorded" |
| "Clear answer" | "Ends with a yes/no recommendation and one-line reason" |
| "Enough detail" | "Fits on one page; each option has cost, effort and main risk" |

A useful set of criteria often covers four things:

1. **Coverage:** which parts must be answered.
2. **Evidence:** how many sources and what kind; whether a **cross-check** is needed.
3. **Freshness:** how recent sources must be.
4. **Form:** the shape and length of the output.

### Choosing a Budget

A budget is a limit you set before starting. Examples:

- **Time:** "45 minutes in total."
- **Steps:** "At most 3 search rounds per sub-question."
- **Sources:** "Read at most 8 sources; prefer official ones."

Budgets match the stakes. A quick check before a meeting deserves 15 minutes. A decision that commits a team for a year deserves more. When the budget runs out first, you do not hide it: you report which criteria were not met.

### Recognising "Sources Exhausted"

Sources are exhausted when new searches stop adding anything: the same few pages appear, or new pages repeat the same facts. This often means:

- the topic is new and little has been published yet, or
- the sub-question is too narrow, or
- you are searching with the wrong words (Module 3 covers query design).

Stop, say so, and lower your confidence. Do not let the AI fill the gap with plausible guesses.

### When to Re-Scope Instead of Stopping

Sometimes research shows the question itself was wrong: the decision is not what you thought, or a key assumption is false. That is not a stop; it is a **re-scope**. Go back to Lesson 2.01, write a new version of the scoped question, and note why it changed.

### Handoff Format: the Research Brief

Put the work of this module together into one block. This research brief is the handoff to Module 3 (planning).

```
RESEARCH BRIEF v1
SCOPED QUESTION: ...
SUB-QUESTIONS: (table from Lesson 2.02)
SUCCESS CRITERIA (final answer):
  - Coverage: ...
  - Evidence: ...
  - Freshness: ...
  - Form: ...
SUCCESS CRITERIA (per sub-question, where different): ...
STOP CONDITIONS:
  - Criteria met: all sub-questions meet their criteria
  - Budget: ...
  - Sources exhausted: ...
REPORT AT STOP: which condition ended research; unmet criteria; gaps
```

---

## 🔑 Key Points

| Idea | Practical rule |
|---|---|
| Success criteria | Checkable; cover coverage, evidence, freshness, form |
| Stop condition | Criteria met, budget used, or sources exhausted |
| Decide first | Write both before gathering starts |
| Budget | Match it to the stakes of the decision |
| Honest stop | Report which condition ended research and what is missing |
| Re-scope | If the question was wrong, write a new version; do not just stop |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak: open-ended research

```
Research everything about accessibility requirements for our website and
keep going until you are done.
```

**What goes wrong:**

- "Everything" has no edge, so there is no way to know when it is done.
- "Until you are done" hands the stop decision to the AI, which may stop after one search or produce pages of padding.
- No freshness rule, so outdated guidance may appear.
- No form, so the output may be unusable.

### ✅ Strong: research brief with criteria and stop conditions

```
Help me finish a research brief. Do not research yet.

Scoped question: "Which accessibility requirements must the public
booking pages of a fictional clinic, Acme Clinic, meet, according to
the current version of the widely used WCAG guidelines at level AA, and
which of those are most often failed by booking forms?"

Sub-questions:
SQ1 Which WCAG AA success criteria apply to forms and booking flows?
SQ2 Which of these are most commonly failed in forms, per published audits?
SQ3 Which apply to our three booking pages? (judgement)

Propose:
1. Success criteria for the final answer: coverage, evidence, freshness,
   form. Make each one checkable.
2. Per sub-question criteria where they differ.
3. Stop conditions: criteria met, a budget suitable for a 1-day task,
   and a sources-exhausted rule.
Use the RESEARCH BRIEF format.
```

**Why it works:**

- It asks for criteria and stops before any gathering.
- It requires checkable wording.
- It sets the budget relative to the stakes ("a 1-day task").
- It uses a known handoff format.

---

## 🛠️ Worked Example 1 (technical): Brief for Choosing a Load-Testing Tool

**Situation:** A QA engineer at the fictional Northwind Logistics must recommend an open-source load-testing tool for API tests. Scope and sub-questions are done.

```
SCOPED QUESTION: Which open-source load-testing tool should the API team
adopt to run nightly load tests in CI, given the team writes tests in
JavaScript or Python?
SUB-QUESTIONS:
SQ1 Which actively maintained open-source tools support scripting in
    JavaScript or Python?
SQ2 How does each integrate with CI and report results?
SQ3 What are the known limits (protocols, scale, distributed runs)?
SQ4 Which fits the team best? (judgement)
```

**Prompt**

```
Using the scoped question and sub-questions above, propose success
criteria and stop conditions in the RESEARCH BRIEF format.
Budget: 3 hours total. The recommendation goes to a team lead.
Make every criterion checkable.
```

**Sample output (illustrative)**

```
SUCCESS CRITERIA (final answer):
  - Coverage: 3 to 4 candidate tools, each assessed on SQ1-SQ3.
  - Evidence: every capability claim backed by the tool's official
    documentation or repository; "actively maintained" shown by a release
    within the last 12 months (date recorded).
  - Freshness: documentation pages accessed during this research; access
    date recorded.
  - Form: one comparison table plus a 5-line recommendation with the main
    risk.
PER SUB-QUESTION:
  - SQ1: name the scripting language from official docs, not blog posts.
  - SQ3: at least one limit per tool, or an explicit "none documented".
STOP CONDITIONS:
  - Criteria met: all cells of the comparison table filled with a source.
  - Budget: 3 hours, or 2 search rounds per tool per sub-question.
  - Sources exhausted: if a tool's docs do not mention a capability after
    2 rounds, record "not documented" and move on.
REPORT AT STOP: which condition ended research; cells marked "not
documented"; anything not checked.
```

**Engineer's review:** adds "a 30-minute hands-on trial of the top 2 tools" to the evidence criterion, because documentation alone may not show CI friction. Budget stays at 3 hours, so the engineer drops the fourth candidate tool to make room.

**Result:** when research stops, everyone knows why, and the lead can see at a glance which table cells rest on documentation and which on a trial.

---

## 🛠️ Worked Example 2 (general): Brief for Planning a Community Event Venue

**Situation:** A volunteer is choosing a venue for a neighbourhood fundraising evening for about 80 people. Scope and sub-questions are done.

```
SCOPED QUESTION: Which local venue can host an 80-person fundraising
evening on a Saturday in spring, within a budget of 600 (illustrative,
local currency), with step-free access?
SUB-QUESTIONS:
SQ1 Which venues within 3 km hold 80+ people?
SQ2 What does each charge for a Saturday evening, including extras?
SQ3 Which have step-free access and accessible toilets?
SQ4 Which are available on our 3 candidate dates?
SQ5 Which should we book? (judgement)
```

**Prompt**

```
Propose success criteria and stop conditions in the RESEARCH BRIEF format.
Budget: one evening of research (about 2 hours) plus phone calls the next
day. Make criteria checkable.
```

**Sample output (illustrative)**

```
SUCCESS CRITERIA (final answer):
  - Coverage: at least 3 venues assessed on capacity, cost, access and
    dates.
  - Evidence: capacity and price from the venue's own website or a written
    reply; access confirmed by the venue, not only by a review site.
  - Freshness: prices for this year; dates confirmed in the last week.
  - Form: a short table and a first and second choice.
STOP CONDITIONS:
  - Criteria met: 2 venues meet every requirement on at least one date.
  - Budget: 2 hours online, then calls only to the top 4.
  - Sources exhausted: if fewer than 3 venues within 3 km hold 80 people,
    widen to 5 km once, then stop and report.
REPORT AT STOP: which venues were contacted, which did not reply, and any
requirement no venue met.
```

**Volunteer's review:** notices the "criteria met" rule lets research stop after 2 suitable venues, which is good: there is no value in finding a fifth. The sources-exhausted rule includes one planned widening, which is a deliberate, recorded re-scope rather than drift.

---

## 🌍 Real-World Scenario: A Developer Chases a Memory Leak With No Stop Condition

**Role:** developer

**Context:** A developer at the fictional Acme Clinic is told that the appointment reminder service "uses more and more memory and gets restarted every few days". The service is written in Python. They have Friday afternoon to find out whether it is a known problem in one of the libraries the service uses, before deciding whether to profile it in depth next week.

### First try: research with no brief

```
Why would a Python service leak memory over several days? Search for
known memory leak issues in the libraries we use: an HTTP client, a
scheduler, a database driver and a templating library.
```

**What went wrong:**

- The search returned dozens of old issue threads for each library. With no rule about versions, the developer read threads about versions from years ago that were already fixed.
- With no budget, one interesting thread about the scheduler led to another, and three hours later the developer was reading about garbage collector internals.
- There was no "done" test. At 6 pm there were 14 open tabs, some theories and no answer for Monday.

### The fix: a brief with success criteria and stop conditions

```
Scoped question: Is the reminder service's memory growth explained by a
known, documented leak in one of its four main libraries at the versions
we run, or do we need to profile our own code?

Versions (from our lock file): HTTP client 2.31, scheduler 3.10,
database driver 2.9, templating library 3.1. (Illustrative.)

Propose success criteria and stop conditions in the RESEARCH BRIEF
format. Budget: 2 hours. Make every criterion checkable.
```

Sample output (illustrative):

```
SUCCESS CRITERIA (final answer):
  - Coverage: each of the 4 libraries checked at our exact version.
  - Evidence: a known leak counts only if the project's own issue tracker
    or changelog confirms it AND it affects our version range. Blog posts
    and forum answers are leads, not evidence.
  - Freshness: record the date of each issue and whether it is open,
    closed or fixed in a later version.
  - Form: a 4-row table (library, version, known leak yes/no, source)
    and one line: "upgrade X" or "profile our code".
STOP CONDITIONS:
  - Criteria met: all 4 rows filled.
  - Found it early: if one library has a confirmed leak at our version
    whose symptoms match, stop searching the others and move to testing
    the upgrade.
  - Budget: 2 hours, or 20 minutes per library.
  - Sources exhausted: no matching issue in the tracker and changelog
    after 20 minutes means "none found", recorded, and move on.
REPORT AT STOP: which condition ended research; rows marked "none
found"; what was not checked.
```

**Developer's review:** adds one criterion: "symptoms must match ours (slow growth over days, not a crash under load)". Several old threads described a different problem with the same word "leak".

**Second run, with the brief:** the developer works library by library with a timer.

```
| Library     | Version | Known leak?            | Source (accessed Friday)          |
|-------------|---------|------------------------|-----------------------------------|
| HTTP client | 2.31    | none found (20 min)    | issue tracker, changelog          |
| Scheduler   | 3.10    | yes, fixed in 3.11     | changelog 3.11: "fix job history  |
|             |         |                        |  growing without limit"           |
| DB driver   | 2.9     | not checked            | stopped early: found-it rule      |
| Templating  | 3.1     | not checked            | stopped early: found-it rule      |
```

**Outcome (illustrative):** the scheduler matched the symptoms. The research stopped after 55 minutes, which was recorded along with the two libraries not checked. The developer upgraded the scheduler in a test environment and left it running over the weekend with a memory chart. Memory stayed flat, so the in-depth profiling was not needed. Had it kept growing, the "not checked" rows told them exactly where to look next.

**Lesson:** without a stop condition, research ends when you run out of time or energy, not when you have an answer. Write the "done" test and the "found it early" rule before you search, and record what you did not check.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| No criteria | "Is this enough?" debates at the end | Write checkable criteria first |
| Vague criteria | "Good sources" cannot be checked | Name the source type, count and date range |
| No budget | Research grows to fill all available time | Set time, rounds or source limits up front |
| Letting the AI decide when to stop | Stops after one search, or pads | State stop conditions in the prompt |
| Hiding an early stop | Reader assumes full coverage | Report which condition ended research and the gaps |
| Treating thin evidence as normal | Confident answer on 1 weak source | Mark "sources exhausted" and lower confidence |
| Drifting instead of re-scoping | Question quietly changes | Write a new scoped question version and say why |

---

## 📝 Exercises

### Exercise 1: Make criteria checkable

Rewrite each criterion so it can be checked:

1. "Use good sources."
2. "Make it recent."
3. "Compare the options properly."

**Expected outcome:** 1 "Each claim has an official or peer-reviewed source; key numbers are confirmed in a second independent source." 2 "All sources dated within the last 18 months, date recorded." 3 "Every option assessed on the same 4 named criteria in one table."

### Exercise 2: Pick the stop condition

Which stop condition applies in each case, and what should the report say?

1. After 2 hours (the full budget) two of five sub-questions have no answer.
2. Three search rounds for a new regulation return only the same two news articles.
3. Every cell in the comparison table has a primary source.

**Expected outcome:** 1 budget used; report the two unanswered sub-questions as "not researched". 2 sources exhausted; report thin evidence and low confidence, and suggest checking again later. 3 criteria met; synthesise normally.

### Exercise 3: Finish your research brief

Take your scoped question (Lesson 2.01) and sub-questions (Lesson 2.02). Use the strong prompt in this lesson to produce a full RESEARCH BRIEF v1. Edit it until every criterion is checkable.

**Expected outcome:** A one-page brief you could hand to a colleague, who could then run the research and know when to stop.

---

## ✅ Key Takeaways

- Success criteria describe what a good answer contains; make every one checkable.
- Cover coverage, evidence, freshness and form.
- Stop conditions are criteria met, budget used or sources exhausted; all three are valid.
- Write criteria and stop conditions before gathering, not after.
- Always report which condition ended the research and what is missing.
- If the question turns out to be wrong, re-scope with a new version instead of drifting.

---
**Next:** [Module 3: Research Planning](../module-3-research-planning/README.md)
