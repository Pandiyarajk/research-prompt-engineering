# Module 5: Verification

## Lesson 4: Hallucination and Citation Checks

---

## 🎯 Lesson Overview

**Time Required:** 45 minutes
**Difficulty:** Intermediate
**Prerequisites:** Modules 1 to 4, Module 5 Lessons 1 to 3

AI models can produce facts, quotes, statistics and whole citations that look real and are not. This is
called **hallucination**. This lesson shows where hallucinations hide in a research chain, how to check
every citation in your evidence log, and how to write prompts that make hallucination less likely and
easier to catch.

---

## 📚 What Is a Hallucination?

A hallucination is output that is fluent and confident but not supported by any real source. The model is
not lying on purpose: it produces text that is likely to follow, and a plausible citation is very likely
text.

```
┌──────────────────────────────────────────────────────────────────────┐
│  WHERE HALLUCINATIONS HIDE IN A RESEARCH CHAIN                       │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ┌───────────────┐  Citation does not exist at all                   │
│  │ FAKE SOURCE   │  (title, authors, URL all invented)               │
│  └───────────────┘                                                   │
│  ┌───────────────┐  Source exists, but the quote is not in it        │
│  │ FAKE QUOTE    │  (or is reworded into something it never said)    │
│  └───────────────┘                                                   │
│  ┌───────────────┐  Source and quote exist, but the claim goes       │
│  │ OVERREACH     │  further than the quote supports                  │
│  └───────────────┘                                                   │
│  ┌───────────────┐  Right fact, wrong source (the AI attached the    │
│  │ MISATTRIBUTION│  claim to a source that did not make it)          │
│  └───────────────┘                                                   │
│  ┌───────────────┐  Number, date or version slightly changed         │
│  │ DETAIL DRIFT  │  (2.3 becomes 2.4, 2019 becomes 2021)             │
│  └───────────────┘                                                   │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

The first one is the most famous, but the last four are more common in real research, and harder to see.

### When hallucination is most likely

| Situation | Why |
|---|---|
| No source pack and no search | The model can only write from memory |
| Asking for "sources" after the answer | It writes citations to fit the text it already wrote |
| Rare or niche topics | Less training text, more guessing |
| Exact numbers, dates, page numbers, quotes | Precise details are hard to remember and easy to invent |
| Long context near its limit | Details from early in the context get blurred |
| Pressure to answer | "You must give 5 sources" when only 2 exist |

---

## 🔑 The Citation Check

Every row in the evidence log gets a **citation status**:

| Status | Meaning | Action |
|---|---|---|
| **Verified** | You opened the source, the quote is there, it supports the claim | Keep |
| **Quote mismatch** | Source exists, quote is not there or says something different | Fix the quote or the claim |
| **Overreach** | Quote is there but supports less than the claim | Narrow the claim |
| **Not found** | URL dead, or no such title, author or document | Remove, or find a real source |
| **Not checked** | Not opened yet | Not allowed for claims the answer depends on |

### The four-step citation check

```
┌──────────────────────────────────────────────────────────────────────┐
│  FOUR-STEP CITATION CHECK (per row)                                  │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  1. EXISTS?    Open the URL or search the exact title.               │
│                Does the document exist, by that author/organisation?  │
│                       │ no ──► Not found                             │
│                       ▼                                              │
│  2. QUOTE?     Search the page for the quote (Ctrl+F on 4-6 words).  │
│                       │ no ──► Quote mismatch                        │
│                       ▼                                              │
│  3. SUPPORTS?  Read the sentences around it. Does it say what        │
│                the claim says, no more?                              │
│                       │ no ──► Overreach                             │
│                       ▼                                              │
│  4. DETAILS?   Numbers, dates, versions, names match exactly?        │
│                       │ no ──► Quote mismatch (detail drift)         │
│                       ▼                                              │
│                    Verified                                          │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

Steps 1 and 2 must be done by you, or by a tool that really fetches the page. An AI that says "I checked
the URL" without a fetch tool did not check it.

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak Prompt (gathering)

```
Write a summary of the research on code review and defect rates.
Include 5 academic citations.
```

**What goes wrong:**

- "Include 5 citations" is a quota. If the model cannot recall 5 real ones, it invents the rest.
- Citations are produced after the text, to fit it.
- No quotes, so nothing can be checked quickly.

### ✅ Strong Prompt (gathering)

```
Use ONLY the sources in the source pack below. Do not use your own memory
for facts, numbers or citations.

For every claim you make:
- give the source ID from the pack,
- give the exact quote (copy, do not paraphrase) that supports it.

If the pack does not support a claim, do not make it. If fewer sources
apply than I might expect, say so; I prefer 2 real sources to 5 uncertain
ones.

If you are unsure whether a quote supports a claim, mark it [UNSURE].

Source pack:
[S1] <title, author, date, URL>
<excerpt>
[S2] ...
```

### ❌ Weak Prompt (checking)

```
Are these citations real?
```

The model checks against memory, which is where the fake citation came from. It often says yes.

### ✅ Strong Prompt (checking)

```
You are checking citations. Assume nothing is verified.

For each row, using ONLY the source text I paste below it:
1. Is the quote present word for word? Answer YES, CLOSE (give the real
   wording), or NO.
2. Does the quote support the claim as written? Answer FULL, PARTIAL
   (say what the quote does support), or NO.
3. Do all numbers, dates, versions and names in the claim match the
   source exactly? List any difference.
4. Give a status: Verified / Quote mismatch / Overreach / Not found.

If I did not paste the source text for a row, output "NOT CHECKED: no
source text" and nothing else for that row.

Rows:
[claim, quote, source, URL]
Source text:
[pasted page text]
```

**Why the strong prompts work:**

- Gathering: a fixed source pack and "exact quote" leave little room to invent. Removing the quota removes
  the pressure. "2 real over 5 uncertain" gives permission to say less.
- Checking: the AI compares two pieces of text you gave it, which is a task it does well. It never judges
  existence from memory. "NOT CHECKED" stops it from guessing.

---

## 🛠️ Worked Example 1 (technical): Citations in a test strategy proposal

**Scenario:** A colleague used an AI to draft a short proposal: "Should we add mutation testing to our
pipeline?" The draft has four citations. Before it goes to the team, you check them.

Rows from the draft (fictional, illustrative):

| # | Claim | Citation given |
|---|---|---|
| 1 | Mutation testing finds weak assertions that line coverage misses | Tool's official docs, "Why mutation testing" |
| 2 | Mutation score correlates with real fault detection | A conference paper, 2019, three named authors |
| 3 | Mutation testing increases CI time by 10 to 20 times | Same paper as row 2, page 7 |
| 4 | Teams should aim for a mutation score of 80% | "Industry best practice guide", no author, no URL |

### Step 1: Exists?

You open the docs page for row 1. It exists. You search the paper title for rows 2 and 3 in a scholarly
search engine. It exists, with the same authors and year. Row 4 has no author or URL; a search for the
title finds nothing.

Row 4: **Not found.**

### Step 2 to 4: Run the checking prompt

You paste the docs page and the paper's text. **Sample output:**

| # | Quote present | Supports | Detail differences | Status |
|---|---|---|---|---|
| 1 | YES | FULL | none | Verified |
| 2 | CLOSE: paper says "is correlated with" in their sample of projects | PARTIAL: only for the studied projects | none | Overreach |
| 3 | NO | NO | Paper gives no CI time figure; page 7 is about mutant selection | Quote mismatch |
| 4 | NOT CHECKED: no source text | | | Not found (from step 1) |

### Step 3: Ask where row 3 came from

```
Row 3 says the paper reports "10 to 20 times" CI time. The paper text I
gave you does not contain this. Search the full source text for any
statement about runtime, cost or time. Quote it exactly, or say "none".
```

**Sample output:**

```
One statement: "Running the full mutant set was computationally expensive
for the larger subjects." No figure is given.
```

So "10 to 20 times" was invented, probably detail drift on top of a real but vague statement.

### Step 4: Fix the draft

| # | Fixed claim | Status |
|---|---|---|
| 1 | (unchanged) | Verified |
| 2 | "In the projects one 2019 study examined, mutation score was correlated with fault detection" | Verified |
| 3 | "One study notes the full mutant set was computationally expensive; we should measure the cost on our own pipeline" | Verified, plus an action |
| 4 | Removed. Add a target only after a pilot | n/a |

**What you learned:** only one of four citations was correct as written. Two were real sources used
wrongly, which a quick "is it real?" check would have passed.

---

## 🛠️ Worked Example 2 (general): A history fact for a school talk

**Scenario:** A parent prepares a 5-minute talk for a school about the history of the public library in
their (fictional) town of Millbrook. An AI chat without web search gave them this paragraph:

```
Millbrook Public Library opened in 1894 with a gift from a local mill owner,
Thomas Reed. In his opening speech he said, "A town that reads is a town
that thrives." (Millbrook Gazette, 12 May 1894). It was the first lending
library in the county.
```

### Step 1: Spot the high-risk parts

```
List every specific detail in this paragraph (names, dates, quotes, "first"
claims, publication references). For each, say how likely it is to be
invented if it came from memory alone, and why.
```

**Sample output:**

| Detail | Risk | Why |
|---|---|---|
| Opened 1894 | Medium | Exact year for a small local library |
| Thomas Reed, mill owner | High | Specific name, rare topic |
| The quote | High | Exact wording of a 19th century speech |
| Millbrook Gazette, 12 May 1894 | High | Precise newspaper date |
| First lending library in the county | High | "First" claims are often wrong |

### Step 2: Check against real sources

The parent contacts the library and reads its own history page (a primary source). It says: opened 1897,
funded by public subscription, with a reading room donated by the mill. No Thomas Reed. No speech.

### Step 3: Record the result

| Detail | Status |
|---|---|
| Opened 1894 | Quote mismatch (detail drift: 1897) |
| Thomas Reed | Not found |
| The quote | Not found |
| Gazette citation | Not found (the local archive lists no issue on that date) |
| First in county | Not checked: remove, no source |

### Step 4: Rewrite from the source only

```
Using ONLY the library history text below, write 3 sentences for a school
talk. Do not add names, dates or quotes that are not in the text.

[pasted history page]
```

**What you learned:** the paragraph was charming, specific and almost all invented. Precise details on a
rare topic, from memory, are the highest hallucination risk.

---

## 📚 A Final Pass Before Synthesis

Before you move to Module 6, run one last pass over the whole evidence log:

```
Here is my verified evidence log. List every row where ANY of these is true:
- Citation status is not "Verified"
- Credibility is Low and Cross-check is not "Confirmed"
- Freshness status is "Possibly stale" or "Stale"
- Cross-check is "Contradicted" with no conflict note

These rows must not be used as support in the synthesis without a caveat.
```

The result is your **caveat list**. Module 6 uses it to set confidence labels.

---

## 🌍 Real-World Scenario

**Role:** a university student checking the references in a 2,000-word essay on urban heat islands.

**Context:** The student used an AI to help find sources and draft the reference list. The essay is due
on Friday, and the course handbook says invented references count as academic misconduct. The student
has eight references to check. Titles, authors and journals below are fictional.

### The first try

```
Give me five academic sources that show green roofs reduce city temperatures,
with full references.
```

**Sample output (shortened):**

```
1. Marlow, J. and Okafor, T. (2021). "Green roofs and surface cooling in
   dense cities." Journal of Urban Climate Studies, 14(3), 211-229.
2. Pereira, L. (2019). "Rooftop vegetation and night-time heat."
   Environmental Planning Review, 8(2), 45-60.
...
```

**What went wrong:** the references look perfect: authors, volume, pages. When the student searches the
library catalogue, reference 1 does not exist. The journal is real-sounding but has no volume 14.
Reference 2 exists, but its abstract is about rooftop solar panels, not vegetation. The AI produced the
shape of a reference, not a found one.

### The fix: verify, do not generate

The student changes the job. The AI no longer supplies references; it checks the ones the student
found in the library database, using text the student pastes.

```
Below are my 8 references. For each, I have pasted the abstract or the
first page that I downloaded from the library database.
For each reference, check four things and answer each with
Verified / Mismatch / Cannot check:
  1. EXISTS: title, authors and year match the pasted page.
  2. SAYS IT: the sentence in my essay that cites it (pasted below) is
     supported by the pasted text. Quote the supporting words.
  3. NOT OVERREACHING: my sentence does not claim more than the source
     (for example "proves" when the source says "suggests").
  4. DETAILS: journal, volume, pages and DOI match.
Do not search the web. Do not suggest replacement sources. If the pasted
text is not enough, say "Cannot check" and what I should open.
```

**Sample output (shortened):**

| Ref | Exists | Says it | Overreach | Details | Note |
|---|---|---|---|---|---|
| 1 | Verified | Verified | Mismatch | Verified | Essay says "proves"; abstract says "is associated with" |
| 4 | Verified | Mismatch | | Verified | Source measures roof surface, essay claims street air temperature |
| 6 | Verified | Cannot check | | Mismatch | Pages differ (essay 12-30, page shows 112-130); open full text for the claim |

### Fixing each finding

- Ref 1: change "proves" to "is associated with".
- Ref 4: the student rewrites the sentence to say "roof surface temperature", which is what the study
  measured.
- Ref 6: correct the page numbers, then read the results section to check the claim herself.
- The two invented references from the first try never enter the essay.

### Outcome

All eight references were opened by the student, each claim matches its source, and the reference
list was built from the library database, not from the AI. The student keeps the evidence log (quote,
URL or DOI, access date) as proof of work in case a marker asks.

**What this shows:** use the AI to check citations against text you found, never to produce them.
"Exists" is only the first of four checks.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Asking for N citations | Invented sources to fill the quota | Ask for real ones only; fewer is fine |
| Asking for sources after the answer | Citations fit the text, not the facts | Gather quotes first, write second |
| Asking the AI "is this real?" | It confirms from memory | Paste the source text; compare text to text |
| Checking existence only | Real sources with fake quotes pass | Do all four steps: exists, quote, supports, details |
| Trusting precise details | Exact dates and names accepted | Precise plus rare plus from memory = high risk |
| AI says it opened a URL without a fetch tool | False "verified" | Only count checks with real fetched text |
| Leaving "Not checked" on key claims | Unverified claim in the final answer | Key claims must be Verified |

---

## 📝 Exercises

### Exercise 1: Four-step check

Take five rows from your evidence log. Do the four-step check by hand for two of them, and with the
checking prompt (pasting the source text) for the other three.

**Expected outcome:** a status for each row. Note any row that passed "exists" but failed a later step.

### Exercise 2: Provoke and catch

Without search, ask an AI for "three studies on <a niche topic you know well>, with authors and years".
Check each one.

**Expected outcome:** a table of the three citations with Verified, Quote mismatch or Not found. This
shows you how convincing a fake citation looks.

### Exercise 3: Build your caveat list

Run the final pass prompt on your full verified log.

**Expected outcome:** a short list of rows that need caveats. Keep it for Module 6, Lesson 3.

---

## ✅ Key Takeaways

- Hallucinations include fake sources, fake quotes, overreach, misattribution and detail drift.
- Never ask for a quota of citations. Ask for exact quotes from a source pack.
- Check citations in four steps: exists, quote, supports, details. You or a real fetch tool do steps 1 and 2.
- Ask the AI to compare text with text, not to judge from memory.
- Precise details on rare topics, from memory, are the highest risk.
- Finish with a caveat list. It feeds the confidence labels in Module 6.

---
**Next:** [Module 6: Synthesis](../module-6-synthesis/README.md)
