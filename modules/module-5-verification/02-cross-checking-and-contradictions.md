# Module 5: Verification

## Lesson 2: Cross-Checking and Contradictions

---

## 🎯 Lesson Overview

**Time Required:** 45 minutes
**Difficulty:** Intermediate
**Prerequisites:** Modules 1 to 4, Module 5 Lesson 1

A credible source can still be wrong, and two credible sources can disagree. This lesson shows how to
**cross-check** a claim in an independent source, how to tell real independence from copies, and how to
handle contradictions: resolve them when you can, and record them honestly when you cannot.

---

## 📚 What Is a Cross-Check?

A **cross-check** confirms a claim in at least one independent source. "Independent" is the hard word.
Two articles that both copy the same press release are one source, not two.

```
┌──────────────────────────────────────────────────────────────────────┐
│  REAL vs FAKE INDEPENDENCE                                           │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  FAKE (one source, echoed):                                          │
│                                                                      │
│       Press release ──┬──► News site A                               │
│                       ├──► News site B                               │
│                       └──► Blog C        "3 sources agree!"          │
│                                          (no, 1 source agrees)       │
│                                                                      │
│  REAL (independent paths to the fact):                               │
│                                                                      │
│       Official docs ─────────────► claim                             │
│       Your own test run ─────────► claim     2 independent paths     │
│       Separate study, own data ──► claim     = cross-checked         │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

Ask of every confirming source: **did it get this fact on its own, or from the first source?**

### Ways to get an independent check

| Method | Good for | Example |
|---|---|---|
| A second primary source | Facts with more than one origin | Release notes plus the code's own changelog |
| A source with its own data | Measurements, statistics | A second study with a different sample |
| A direct test | Technical behaviour | Run the command and see the result |
| An authority that would know | Rules, official figures | The regulator's own page, not a summary |
| A source with an opposite motive | Contested claims | A competitor or critic who still agrees |

The last one is powerful: if a source that would gain from disagreeing still confirms the claim, that is a
strong check.

---

## 📚 Contradictions: Four Kinds

When two rows in your evidence log disagree, first find out what kind of disagreement it is. Most
"contradictions" are not real.

```
┌──────────────────────────────────────────────────────────────────────┐
│  CONTRADICTION TRIAGE                                                │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  Two sources disagree                                                │
│          │                                                           │
│          ▼                                                           │
│  1. DIFFERENT SCOPE?   Same words, different thing measured,         │
│          │             region, version or group  ──► both can be true │
│          ▼                                                           │
│  2. DIFFERENT TIME?    One is older; the fact changed ──► keep newer, │
│          │             note the change (Lesson 3)                     │
│          ▼                                                           │
│  3. ONE IS WRONG?      Misquote, typo, weaker source ──► trace to     │
│          │             primary, keep the correct one                  │
│          ▼                                                           │
│  4. GENUINE DISPUTE    Credible sources, same scope, same time,       │
│                        still disagree ──► record both, say so         │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

Check them in that order. Scope and time explain most conflicts. A genuine dispute is the last answer,
not the first.

---

## 🔑 The Cross-Check Columns

| Column | Values | Example |
|---|---|---|
| **Cross-check** | Confirmed / Partly confirmed / Not confirmed / Contradicted / Not checked | Confirmed |
| **Check source** | The independent source, or "own test" | "Project changelog v3.4" |
| **Conflict note** | Kind (scope, time, wrong, dispute) and resolution | "Time: v3.2 default was 0, v3.4 is 1" |

Rule of thumb for effort: cross-check every claim your final answer depends on, and every claim rated
Medium or Low in Lesson 1. A High-rated background fact you will not lean on can stay "Not checked".

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak Prompt

```
Double-check these facts and tell me if they're correct.
```

**What goes wrong:**

- The AI "checks" against its own memory, which is the same thing that may have produced the error.
- It tends to agree. Asked "is this correct?", models often say yes and add detail.
- It does not tell you which source confirmed what, so the check cannot be repeated.
- Contradictions get smoothed over into one confident sentence.

### ✅ Strong Prompt

```
You are a fact-checker. Your job is to find problems, not to confirm.

For each claim below:
1. Search for (or look in the source pack for) at least one source that is
   INDEPENDENT of the original source. Independent means it did not get the
   fact from the original (not a copy, quote or summary of it).
2. Report: Confirmed / Partly confirmed / Not confirmed / Contradicted.
3. Give the independent source's name, URL and the exact quote you used.
4. Say how you know it is independent (own data, own test, different
   organisation, primary source).
5. If you cannot find an independent source, say "Not confirmed" and do not
   use your own memory as a source.

Then list every pair of claims in the log that disagree. For each pair,
classify the conflict:
- SCOPE (they describe different things, groups, regions or versions)
- TIME (one is older and the fact changed)
- WRONG (one misreports the primary source)
- DISPUTE (credible, same scope and time, still disagree)
Explain the classification in one line.

Output two tables: Cross-check table and Conflict table.

Claims:
[paste evidence log rows with claim, quote, source, URL, dates, credibility]
```

**Why it works:**

- The role and "find problems, not confirm" push against the AI's habit of agreeing.
- It defines independence and demands proof of it.
- It forbids the AI's own memory as a source.
- It forces a conflict type, which forces the AI to look at scope and time before calling a dispute.
- The output is a table you can merge straight into the evidence log.

---

## 🛠️ Worked Example 1 (technical): Default timeout of an HTTP client library

**Scoped question:** "What is the default request timeout in our HTTP client library, current version,
and do we need to set it ourselves in our API test suite?"

Evidence log rows (fictional library "fetchlite", illustrative URLs):

| # | Claim | Source | Pub. date | Credibility |
|---|---|---|---|---|
| 1 | Default timeout is 30 seconds | Tutorial blog | 2023 | Medium |
| 2 | Default timeout is none (waits forever) | Official docs, "Timeouts" | Updated 2026 | High |
| 3 | Default timeout is 30 seconds | Q&A site answer | 2024 | Low |
| 4 | Version 2.0 removed the default timeout | Release notes 2.0 | 2024 | High |

### Step 1: Run the fact-checker prompt

**Sample output, cross-check table (shortened):**

| # | Status | Independent source | How independent |
|---|---|---|---|
| 1 | Contradicted | Official docs (row 2) | Primary source, different author |
| 2 | Confirmed | Release notes 2.0 (row 4) | Separate primary document |
| 3 | Contradicted | Official docs | Row 3 quotes row 1 almost word for word: NOT independent of row 1 |
| 4 | Confirmed | Library source code, `DEFAULT_TIMEOUT = None` | Own data (the code itself) |

**Sample output, conflict table:**

| Pair | Type | Explanation |
|---|---|---|
| 1 vs 2 | TIME | Row 1 is from 2023 and describes v1.x; row 4 shows v2.0 changed the default |
| 3 vs 2 | TIME + copy | Row 3 copies row 1, so it is the same old fact, not a second source |

### Step 2: Check the independence claim

The AI says row 3 copies row 1. Check it:

```
Show the sentence from row 1 and the sentence from row 3 side by side.
Is row 3 a copy, a paraphrase, or an independent statement? Does row 3
link to row 1?
```

**Sample output:**

```
Row 1: "fetchlite gives you a sensible 30 second timeout out of the box."
Row 3: "fetchlite has a sensible 30s timeout out of the box (see [link to row 1])."
Row 3 is a paraphrase and links to row 1. Treat them as one source.
```

### Step 3: Run a direct test

For technical facts, the strongest cross-check is often your own run:

```
Write the smallest script that shows the default timeout of fetchlite in
the installed version: print the library version, then the default timeout
value from the client config. Do not set any timeout yourself.
```

You run it and get `version 2.3.1, timeout None`. That is an independent check you made yourself. Record
"own test, v2.3.1" as the check source.

### Step 4: Update the log

| # | Cross-check | Check source | Conflict note |
|---|---|---|---|
| 1 | Contradicted | Docs, own test | TIME: true for v1.x only |
| 2 | Confirmed | Release notes 2.0, own test | |
| 3 | Contradicted | Docs | Copy of row 1; merged |
| 4 | Confirmed | Source code, own test | |

**Answer for the synthesis step:** the current version has no default timeout, so the test suite must set
one. Old tutorials say 30 seconds because that was true before 2.0.

---

## 🛠️ Worked Example 2 (general): How much notice must a tenant give?

**Scoped question:** "In the fictional city of Riverton, how much written notice must a tenant on a
monthly rental give before moving out? For a tenant renting a flat, current rules."

Evidence log rows (all fictional):

| # | Claim | Source | Credibility |
|---|---|---|---|
| 1 | Tenants must give 30 days notice | Riverton housing authority page | High |
| 2 | Tenants must give 60 days notice | Property blog | Medium |
| 3 | Tenants must give 2 months notice | Letting agent's FAQ | Medium |
| 4 | Notice must be one full rental period | Tenant advice charity | High |

### Step 1: Triage the conflict

Run the strong prompt. **Sample conflict table:**

| Pair | Type | Explanation |
|---|---|---|
| 1 vs 2 | SCOPE | Row 2 is about landlords giving notice to tenants, not tenants to landlords |
| 1 vs 3 | SCOPE | Row 3's FAQ refers to the agent's own contract terms, which can be longer than the legal minimum |
| 1 vs 4 | SCOPE (minor) | For a monthly rental, one full period is about a month; row 4 adds that it must end on a rent day |

### Step 2: Verify the scope readings yourself

The AI says row 2 is about the landlord's notice. Ask for the quote:

```
Quote the exact sentence from row 2 that gives 60 days. Who is giving the
notice in that sentence: tenant or landlord?
```

**Sample output:**

```
"Landlords in Riverton must give tenants at least 60 days written notice."
The landlord gives the notice. Row 2 does not state a rule for tenants.
```

So it is not a contradiction. Row 2 answers a different question.

### Step 3: Record what is left

| # | Cross-check | Check source | Conflict note |
|---|---|---|---|
| 1 | Confirmed | Tenant advice charity (row 4) | Different organisation, cites the housing act |
| 2 | Not relevant | | SCOPE: landlord notice; remove from this question |
| 3 | Partly confirmed | | SCOPE: contract can require more; check your own contract |
| 4 | Confirmed | Housing authority (row 1) | Adds "ends on a rent day" detail |

**What you learned:** four sources, three different numbers, and no real contradiction. All three
differences were scope. The answer is "the legal minimum is about a month, ending on a rent day, but your
contract may require more". The last part sends the reader to their own contract, which the AI cannot see.

---

## 📚 When It Is a Genuine Dispute

Sometimes credible sources really disagree: two studies with different results, two expert bodies with
different advice. Do not pick one quietly. Record both and let Module 6 state the uncertainty.

```
Two credible sources disagree on the same scope and time. For each:
- state its position in one sentence,
- give its method or basis,
- list any reason it might be biased or limited.
Do not choose a winner. Then say what evidence would settle the question.
```

That last line is useful: it often points to one more search that resolves the dispute.

---

## 🌍 Real-World Scenario

**Role:** a market analyst at a fictional company, "Northwind Logistics", preparing one slide for a
board pack.

**Context:** The sales director wants a single line: "The market for cold-chain delivery in our region
is worth X." An AI gave a figure in a previous chat. The analyst must cross-check it before it goes on
a slide that executives will quote for a year. All figures below are illustrative.

### The first try

```
What is the size of the cold-chain delivery market in our region? Give one number.
```

**Sample output:**

```
The regional cold-chain delivery market is worth about 4.8 billion
(currency units) and is growing 12% a year, according to industry reports.
```

**What went wrong:** "industry reports" is not a source. When the analyst asks for the report name, the
AI names a report that exists, but the figure in its free summary is 3.1 billion, for a different year,
and it covers the whole country, not the region. The 4.8 came from a second report that includes
pharmaceutical warehousing. Two definitions were mixed into one confident number.

### The fix: cross-check with definitions side by side

She collects three sources herself (two research firm summaries and one trade association page) and
pastes the relevant paragraphs.

```
I need to cross-check one claim: "the regional cold-chain delivery market
is worth X".
For each source below, extract into a table:
  figure | currency | year the figure is for | publication date |
  geography | what is included (definition) | method if stated | quote
Then say:
  1. Do the figures measure the same thing? List each difference in
     definition, year or geography.
  2. Classify each disagreement as: different definition, different
     date, different method, or genuine conflict.
  3. Which figures, if any, can be compared directly?
Do not convert currencies or adjust years yourself. Do not average.
```

**Sample output (shortened):**

| Src | Figure | Year for | Geography | Includes | Method |
|---|---|---|---|---|---|
| A | 3.1 bn | 2024 | National | Transport only | Survey of carriers |
| B | 4.8 bn | 2025 | National | Transport plus storage | Not stated |
| C | 0.9 bn | 2025 | Our region | Transport only | Member revenue totals |

```
1. A and B differ in definition (B adds storage) and year. A and B are
   national; C is regional.
2. A vs B: different definition and different date. A or B vs C:
   different geography. No genuine conflict found.
3. Only C matches the scoped question (region, transport only). It is a
   single source and is based on association members only, so it may
   undercount non-members.
```

### One more check

```
Source C says it covers "member companies". Does the page state what share
of the regional market its members represent? Quote it, or say "not stated".
```

```
"Our members account for roughly two thirds of regional refrigerated
freight capacity."
```

### Outcome

- The slide now reads: "About 0.9 bn in 2025 (trade association, members only, about two thirds of
  capacity). The full regional market is likely larger. Confidence: Medium."
- The 4.8 bn figure is kept in the evidence log, labelled "national, includes storage", so nobody
  re-imports it later.
- The board question "why is this lower than the number I saw?" now has a one-line answer.

**What this shows:** most "contradictions" in market figures are different definitions, years or
geographies. A cross-check prompt that forces those columns finds them in minutes.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Counting copies as sources | "Five sources agree" from one press release | Ask where each source got the fact |
| Checking against the AI's memory | "Yes, that's correct" with no source | Forbid memory; require a URL and quote |
| Asking "is this right?" | The AI agrees and adds detail | Ask it to find problems, not to confirm |
| Calling every conflict a dispute | Report full of "sources disagree" | Triage: scope, time, wrong, then dispute |
| Picking a winner quietly | Minority view vanishes | Record both; state it in the synthesis |
| Skipping direct tests | Technical facts left to blogs | Run a small script when you can |
| Cross-checking everything | Hours spent on background facts | Check what the answer depends on, plus Medium/Low rows |

---

## 📝 Exercises

### Exercise 1: Independence audit

Pick a claim in your evidence log that has two or more supporting sources. For each, find where it got the
fact.

**Expected outcome:** a short note per source: "own data", "cites X", or "copies Y". You will often find
fewer independent sources than you thought.

### Exercise 2: Triage three conflicts

Find (or create from the worked examples) three pairs of conflicting rows. Classify each as SCOPE, TIME,
WRONG or DISPUTE, with the quote that proves it.

**Expected outcome:** at least two of the three turn out to be scope or time.

### Exercise 3: A direct test

For one technical claim in your log, write or ask for the smallest test that shows the fact directly. Run
it.

**Expected outcome:** a log row with "own test" as the check source, plus the version you tested.

---

## ✅ Key Takeaways

- A cross-check needs an **independent** source: one that did not get the fact from the first.
- Tell the AI to find problems, forbid its memory as a source, and require a URL and quote.
- Triage every conflict in order: scope, time, wrong, dispute. Most are scope or time.
- For technical facts, your own small test is often the best cross-check.
- Record genuine disputes with both sides. Do not pick a winner quietly.
- Spend checking effort on the claims your answer depends on.

---
**Next:** [Lesson 3: Recency and Dates](03-recency-and-dates.md)
