# Module 4: Gathering

## Lesson 3: Long Documents and Context

---

## 🎯 Lesson Overview

**Time Required:** 40 minutes
**Difficulty:** Intermediate
**Prerequisites:** Modules 1 to 3, Lessons 4.1 and 4.2

Some sources are long: a 200-page standard, a year of release notes, a large report. Every AI
has a limit on how much text it can consider at once (its context length), and even within that
limit, attention to details in the middle can weaken. This lesson shows how to split long
documents, extract from each part into the evidence log, and combine the results. It also
introduces the **source pack**: a fixed set of excerpts you give the AI instead of live search.

---

## 📚 Working Within Context Limits

The **context** is everything the AI sees in one request: your instructions, the conversation
so far, and any pasted or attached text. Its size is limited. When a document is too long:

- Some tools refuse or cut the text silently.
- Some tools summarise the file first and answer from the summary, losing detail.
- Even when the whole text fits, details buried deep in it are more easily missed or mixed up.

So the safe habit is: **do not ask one big question of one big document**. Split the work.

```
┌──────────────────────────────────────────────────────────────────────┐
│  MAP, THEN REDUCE                                                    │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│   Long document                                                      │
│        │                                                             │
│        ▼                                                             │
│   0. OUTLINE   get the table of contents; pick relevant sections     │
│        │                                                             │
│        ▼                                                             │
│   1. CHUNK     split relevant sections into parts that fit easily    │
│        │       (by heading, not by arbitrary character count)        │
│        ▼                                                             │
│   2. MAP       same extraction prompt on each chunk                  │
│        │       ──► evidence log rows, with section and page          │
│        ▼                                                             │
│   3. REDUCE    merge rows, remove duplicates, flag conflicts         │
│        │       (works on the log, not on the original text)          │
│        ▼                                                             │
│   4. CHECK     spot-check quotes against the original                │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

### Step 0: Outline first

Before chunking, ask for the structure. Most long documents have headings. Mapping your
sub-questions to sections means you may only need 10 percent of the document.

### Step 1: Chunk by structure

Split on headings or chapters, not at a fixed character count that may cut a table or a
sentence in half. Keep each chunk well under the tool's limit, so there is room for your
instructions and the output. Give every chunk a label: document name, section number, page
range.

### Step 2: Map with one fixed prompt

Run the same extraction prompt (Lesson 4.2) on each chunk, in a fresh request or with clear
separation. Each row records the chunk label, so you can find the quote again.

### Step 3: Reduce on the log, not the text

The combine step reads only the rows. It merges duplicates, notes where two sections disagree
(for example, a summary table that contradicts the detailed section), and lists sub-questions
with no rows.

### Step 4: Spot-check

Pick a few rows and find each quote in the original. Errors are most likely in this kind of
long-document work, so check more than you would for a short page.

### The source pack

A **source pack** is a fixed set of excerpts given to the AI instead of live search. Use one
when:

- The tool has no web search, or you do not want it to search.
- You need repeatable results (the same input gives a reviewable output).
- The sources are documents you hold (a PDF standard, an internal-style report you are allowed
  to share, meeting notes with private data removed).
- You want the AI to answer **only** from given evidence.

A good source pack labels each excerpt with source, URL or file and page, and publication
date, so the evidence log columns can be filled straight from it. The prompt says: "answer only
from the pack; if the pack does not contain the answer, say so".

---

## 🔑 Key Points

| Idea | In one line |
|------|-------------|
| Context limit | The AI sees a limited amount of text per request |
| Outline first | Map sub-questions to sections before reading everything |
| Chunk by structure | Split on headings; label each chunk |
| Map then reduce | Same extraction on every chunk, then merge the logs |
| Source pack | Fixed, labelled excerpts; answer only from them |
| "Not in the pack" | A valid and useful answer; it shows a gap |
| Spot-check more | Long-document extraction needs more quote checks |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### Weak

```
[attaches a 180-page standard]
What does this say about logging requirements?
```

**What goes wrong:**

- The tool may only read part of the file, or summarise it first, without telling you.
- The answer gives no section or page, so you cannot check it.
- Requirements scattered across several chapters are partly missed.
- You cannot tell a missing requirement from a missed one.

### Strong

```
Step 1 of 3. I attached a standard of about 180 pages.
Do not answer any content question yet.

Return the document's outline: each top-level and second-level heading
with its page range. Then mark which sections are likely relevant to
these sub-questions:
1. What events must be logged?
2. How long must logs be retained?
3. Who may access logs?
If you could not read the whole document, say which pages you could
read.
```

Then, for each relevant section:

```
Step 2. Extract from section <n> (pages <a>-<b>), pasted below, into the
evidence log: #, Sub-q, Claim, Quote, Source (document + section +
page), URL or file name, Publication date, Access date.
No quote, no row. Only sub-questions 1 to 3.
```

And finally:

```
Step 3. Here are the logs from sections <list>. Merge them:
- Remove duplicate claims (keep the most specific quote).
- List conflicts between sections.
- For each sub-question, say "covered", "partly covered" or
  "not found in the sections read".
Do not add any claim that is not already in the logs.
```

**Why it works:**

- The outline step reveals the structure and any reading limit.
- Extraction runs on small, labelled chunks with page references.
- The reduce step works only on logged rows, so it cannot invent new facts.
- "Not found in the sections read" is honest about coverage.

---

## 🛠️ Worked Example 1 (technical): Finding Breaking Changes in a Year of Release Notes

**Situation.** A test automation team plans to upgrade a widely used open source web framework
by four minor versions: the fictional framework "Brightway", from 4.2 to 4.6. The combined
release notes run to about 60 pages (illustrative), far more than anyone reads in one sitting. Sub-question: "Which changes
between our current version and the target version could break our tests?"

### Step 1: Outline

```
Step 1. Below is a list of release-note pages, one per version, from
4.2 to 4.6, with their lengths. Propose how to split them
into chunks of at most about 10 pages each, by version and section.
Do not extract anything yet.
```

Sample output (illustrative):

```
Chunk A: 4.3 notes, "Breaking changes" + "Deprecations"
Chunk B: 4.3 notes, "Bug fixes"
Chunk C: 4.4 notes, all sections (short)
Chunk D: 4.5 notes, "Breaking changes" + "Deprecations"
Chunk E: 4.6 notes, "Breaking changes" + "Behaviour changes"
Sections like "Documentation" and "Contributors" can be skipped for
this sub-question.
```

### Step 2: Map

The same prompt is run on each chunk:

```
Extract from chunk <label> into the evidence log:
#, Version, Claim, Quote, Source (page + section), URL, Publication
date, Access date, Likely test impact (High/Medium/Low, with a one-line
reason). Include deprecations and default-value changes, not only items
labelled "breaking". No quote, no row.
```

Sample rows (illustrative):

```
| # | Version | Claim                                            | Quote                                                       | Impact |
|---|---------|--------------------------------------------------|-------------------------------------------------------------|--------|
| 1 | 4.3     | Default request timeout changed from 30s to 10s  | "The default timeout is now 10 seconds (was 30)."           | High: slow test endpoints will fail |
| 2 | 4.5     | Old config key renamed                           | "`server.wait` is deprecated in favour of `server.timeout`."           | Medium: warnings now, errors later  |
```

### Step 3: Reduce

```
Merge the logs from chunks A to E. Remove duplicates. Sort by impact.
Flag any change that was deprecated in one version and removed in a
later one. Do not add new claims.
```

The merged log shows a deprecation in one version that became a removal two versions later.
Neither chunk alone made that obvious.

### Step 4: Spot-check

The engineer checks the High-impact rows against the original notes. All quotes match. One
Medium row had the version wrong (the change was in 4.4, not 4.5); it is corrected.

**What the method did.** A single "what are the breaking changes?" question over everything
would likely have listed only items under "Breaking changes" headings and missed the default
timeout change, which was listed as a behaviour change.

---

## 🛠️ Worked Example 2 (general): Reading a Long Rental Contract

**Situation.** A tenant receives a 40-page rental agreement from a fictional agency, Woodgrove
Lettings. They want to know: "What are my obligations and costs on leaving early?" They remove
names, addresses and account numbers before sharing any text with an AI (Module 1: keep private
data out of prompts).

### Step 1: Outline

```
Below is the table of contents of a rental agreement. Which sections
are likely to cover: (1) ending the tenancy early, (2) fees and
deductions on leaving, (3) notice periods? Give section numbers only.
```

The AI points to sections 9, 12, 14 and a schedule of fees at the end. The tenant would have
missed the schedule.

### Step 2: Build a source pack

The tenant pastes only those sections, each labelled:

```
Source pack (answer only from these excerpts; if the answer is not in
them, write "not in pack"):

[S9] Section 9, "Term and Termination", pages 11-13
<text>
[S12] Section 12, "Deposit", pages 16-17
<text>
[S14] Section 14, "Notices", page 19
<text>
[SCH2] Schedule 2, "Fees", page 38
<text>

Extract into an evidence log: #, Claim, Quote, Source label + page.
Then answer: what must I do and pay if I leave after 8 months of a
12-month term?
```

### Step 3: Sample result (illustrative)

```
| # | Claim                                      | Quote                                                                  | Source       |
|---|--------------------------------------------|------------------------------------------------------------------------|--------------|
| 1 | Early exit needs landlord consent          | "The Tenant may only end this agreement early with written consent."   | S9, p.12     |
| 2 | Early exit fee is stated in Schedule 2     | "An early termination fee as set out in Schedule 2 shall apply."       | S9, p.12     |
| 3 | Fee is one month's rent                    | "Early termination: an amount equal to one month's rent."              | SCH2, p.38   |
| 4 | Two months' written notice is required     | "Not less than two months' notice in writing."                         | S14, p.19    |

Answer: Leaving after 8 months requires written consent (row 1), two
months' written notice (row 4), and a fee of one month's rent (rows 2-3).
Whether rent is also owed for the remaining months: not in pack.
```

### Step 4: What the tenant learns

The "not in pack" line is the most useful part. It tells the tenant exactly what to ask the
agency, instead of trusting a guess. The tenant also checks the four quotes against the
contract before relying on them. (This is research help, not legal advice; for a real dispute
the tenant would ask a qualified adviser.)

---

## 🔄 Templates

### Outline prompt

```
Do not answer content questions yet. Return the outline of the attached
document (headings with page ranges). Mark sections relevant to these
sub-questions: <list>. State which pages you could and could not read.
```

### Map prompt (run per chunk)

```
Chunk label: <doc>, <section>, pages <a>-<b>.
Extract into the evidence log (claim, quote, source with section and
page, URL or file, publication date, access date). No quote, no row.
Sub-questions: <list>.
```

### Reduce prompt

```
Merge these evidence logs. Remove duplicates, list conflicts, and mark
each sub-question as covered, partly covered, or not found. Add no new
claims.
```

### Source pack prompt

```
Answer only from the source pack below. If the pack does not contain
the answer, write "not in pack". Cite the source label and page for
every claim.
[S1] <source, URL or file, page, publication date>
<excerpt>
...
```

---

## 🌍 Real-World Scenario

**Role:** QA engineer
**Organisation:** Fabrikam Payments (fictional), team testing a new refunds feature

### Context

The QA engineer has to write test cases for partial refunds. The source is a 180-page product
specification (fictional, with all customer and partner names removed) that covers the whole
payments platform. Refund rules are spread across several chapters: a refunds chapter, a
currency chapter, an appendix of error codes and a list of change requests at the back.
Figures in this scenario are illustrative.

### First try: paste everything

```
Here is our payments specification (attached). List every rule about
partial refunds so I can write test cases.
```

**What went wrong.** The AI returned 11 neat rules, all from the refunds chapter. It missed the
rounding rule for partial refunds in other currencies (in the currency chapter), and one rule it
listed had been changed by a change request in the last appendix. It also did not say which
pages it had actually read. Two of the 11 rules had no page reference and could not be found in
the document at all. With a document this long, the tool had either skimmed or dropped content,
and the output gave no sign of which.

### The fix: outline, map, reduce

Step 1, outline:

```
Do not answer content questions yet. Return the outline of the attached
specification: chapter and section headings with page ranges. Mark
every section that may affect partial refunds, including currency
handling, error codes, limits and change requests. State which pages
you could and could not read.
```

The outline marked six areas, including Appendix D, "Approved change requests". The engineer
would not have looked there first.

Step 2, map (run once per chunk of about 10 pages):

```
Chunk label: Spec v3.2, chapter 7 "Refunds", pages 64-73.
Extract into the evidence log: #, Sub-q, Claim (one rule per row),
Quote, Source (chapter, section, page), URL or file, Publication date,
Access date, P/S. No quote, no row.
Sub-question: "What rules govern partial refunds?"
Also note any rule that refers to another section.
```

Step 3, reduce:

```
Merge the logs from all chunks. Remove duplicates. Where a change
request in Appendix D modifies a rule, keep both rows and mark the
older one "superseded by CR-<number>". List cross-references that
point to sections not yet extracted. Add no new claims.
```

Sample merged rows (illustrative):

```
| # | Claim                                         | Quote                                                               | Source               | Note                    |
|---|-----------------------------------------------|---------------------------------------------------------------------|----------------------|-------------------------|
| 4 | Up to 5 partial refunds per payment           | "A payment may be partially refunded no more than five times."       | Ch.7 s7.3 p.66       | superseded by CR-118    |
| 5 | Up to 10 partial refunds per payment          | "Raise the partial refund limit from five to ten per payment."       | App. D, CR-118, p.171| current                 |
| 9 | Refund amounts round half up in minor units   | "Converted refund amounts are rounded half up to the minor unit."    | Ch.9 s9.4 p.88       | applies to all refunds  |
```

### What still went wrong, and the fix

A spot-check of five rows found one wrong page number (p.67, not p.66). The engineer added a
check to the map prompt: "Copy the page number printed at the bottom of the page, not the PDF
page index." The page numbers then matched.

### Outcome

The final log had 17 rules (illustrative), each with a quote and page, two marked superseded.
The engineer wrote test cases straight from the rows, with the row number in each test's
description. In review, the product owner confirmed the change request and asked for one more
case on rounding. When a test failed later, the team could trace it to a specific sentence on a
specific page within seconds.

**Lesson for you.** In a long document the rule you need is often not where its title says.
The outline found the appendix, and the reduce step caught the superseded rule.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---------|---------|-----|
| Asking one question of a huge file | Confident answer, missing details, no pages | Outline, chunk, map, reduce |
| Chunking at fixed lengths | Tables and sentences cut in half | Chunk by headings |
| Unlabelled chunks | Quotes you cannot find again | Label document, section and page on every chunk |
| Reduce step adds facts | New claims appear in the merged result | "Add no new claims"; check the merged rows against the logs |
| Source pack without labels | Answers cannot be traced | Label each excerpt with source and page |
| Treating "not in pack" as failure | Pressure leads to guesses | Accept it; it is a gap to fill with a new search or a question |
| Pasting private data | Names or account numbers in the prompt | Remove private data before sharing (Module 1) |
| Too few spot-checks | Wrong page or version survives | Check more quotes for long documents |

---

## 📝 Exercises

### Exercise 1: Outline and select

Take a long public document (a standard, an annual report, a project's long documentation
page). Use the outline prompt with two of your sub-questions.

**Expected outcome:** a list of relevant sections with page ranges, covering a small part of
the document, and a statement of which pages the tool could read.

### Exercise 2: Map and reduce

Extract from at least three chunks of that document, then run the reduce prompt.

**Expected outcome:** a merged evidence log with section and page in every source cell, at
least one duplicate removed, and a coverage status for each sub-question.

### Exercise 3: Build a source pack

Make a source pack of 3 to 5 labelled excerpts for one sub-question. Ask one question that the
pack answers and one that it does not.

**Expected outcome:** the first answer cites labels and pages; the second answer says "not in
pack". If the AI answers the second from general knowledge, tighten the instruction and retry.

---

## ✅ Key Takeaways

- Context is limited, and long text weakens attention to detail. Do not ask one big question
  of one big document.
- Outline first, chunk by structure, map the same extraction prompt, then reduce on the log.
- Label every chunk and every excerpt with source and page.
- A source pack fixes the evidence; "not in pack" is an honest and useful answer.
- Spot-check more quotes when the source is long.

---
**Next:** [Module 5: Verification](../module-5-verification/README.md)
