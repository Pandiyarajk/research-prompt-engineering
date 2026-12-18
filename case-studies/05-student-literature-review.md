# Case Study 5: A Short Literature Review With Citation Checks

**Role:** Student
**Time:** 50 minutes
**Chain steps highlighted:** Gather, Citation checks, Synthesis (not summary)
**Evidence type:** live search with citations, then a source pack of the papers actually read

> Everything here is fictional. The papers, authors, journals and effect sizes are invented for
> teaching. Do not cite them. Real research on this topic exists; find it yourself.

---

## The situation

Tomás is a part-time master's student. His module asks for a 1,500-word literature brief:

> "What does research say about spaced practice for adult learners at work?"

He has a tool with **web search that shows citations**. His tutor has one warning: "AI tools can
invent references that look perfect. Every citation in your brief must be one you opened." This
case shows exactly that failure, and how a citation check caught it.

---

## Step 1: Scope

```
You are a research assistant helping a master's student.
Rewrite this question as a scoped question: "What does research say about spaced practice
for adult learners at work?"

Context:
- Audience: my course tutor (education research background)
- Purpose: a graded 1,500-word literature brief
- Boundaries: peer-reviewed studies and reviews, 2010 to 2026; adults 18+ in workplace or
  professional training; English language; depth = 8 to 12 sources
- Out of scope: children and school pupils, animal studies, app marketing
- Evidence: live search for discovery; only sources I open and read count as evidence

Output: 1. scoped question  2. assumptions. Do not answer yet.
```

**Sample output**

```
1. What do peer-reviewed studies and reviews published 2010-2026 report about the effect of
   spaced practice (vs massed practice) on retention and job performance for adults in
   workplace or professional training, and where do they disagree?
2. Assumptions:
   - "Spaced practice" means the same material studied in sessions separated in time.
   - Retention and on-the-job transfer are different outcomes and will be reported separately.
```

The second assumption is valuable: it stops the brief from treating "remembered on a test" and
"used at work" as the same thing.

---

## Step 2: Decompose

| ID | Sub-question | Good answer looks like |
|----|--------------|------------------------|
| Q1 | Does spacing improve retention for working adults compared with massed practice? | Direction and size from several studies |
| Q2 | Does it improve transfer to job performance? | Studies that measured work outcomes |
| Q3 | What spacing intervals were tested, and does the interval matter? | Intervals with results |
| Q4 | For which kinds of content (facts, procedures, skills)? | Content type per study |
| Q5 | What are the limits and disagreements in the evidence? | Named limits with sources |

- **Success criteria:** each sub-question has at least two peer-reviewed sources I have opened.
- **Stop condition:** 12 sources read, or two search rounds with no new relevant source.

---

## Step 3: Plan

```
Create a research plan. Sub-questions: [PASTE].
Tool: web search with citations. I can open papers through my university library.
Primary = the original study or a systematic review. Secondary = textbooks, blog posts,
news. Plan to find one recent systematic review first, then original studies it cites,
then newer studies it could not include.
Give queries per sub-question and flag sources that sell training products.
```

**Sample output (excerpt)**

| Sub-question | Sources | P/S | Queries |
|---|---|---|---|
| All | One systematic review, 2020 or later | P | `"spaced practice" adults workplace systematic review` |
| Q2 | Field studies in organisations | P | `spacing effect "job performance" training field study` |
| Q5 | Critiques, null results | P | `spacing effect "no significant" adults transfer` |

Note: results from learning-app companies are vendor content; use only as leads.

---

## Step 4: Gather

Tomás runs the queries, then asks the AI to list what it found.

```
List the sources you found for Q1-Q5. For each: authors, year, title, journal, DOI or URL,
and one line on what it studied. If you are not certain a source exists, say "unverified".
```

**Sample output (excerpt)**

```
1. Okafor & Lind (2021), "Spacing in corporate training: a systematic review", Journal of
   Workplace Learning Research, doi.org/10.5555/jwlr.2021.014. 34 studies, adults.
2. Brandt, Mehra & Cole (2019), "Spaced e-learning and sales performance", Training Science
   Quarterly. Field study, 410 staff.
3. Halvorsen (2023), "Interval length and long-term retention in nurses", Nursing Education
   Studies, doi.org/10.5555/nes.2023.207.
4. Varga & Tan (2018), "Distributed practice in software onboarding", Applied Learning Review.
```

The tool showed links for 1, 3 and 4, but not for 2.

---

## Step 5: Extract to the evidence log

Tomás opens each paper, then pastes the abstract and the results section into the extraction
prompt. He never extracts from the AI's own summary.

```
Read the attached abstracts and results sections and fill an evidence log.
Sub-questions: Q1-Q5. Access date: 2026-11-30.
Columns: # | Sub-q | Claim | Quote (exact words) | Source | URL | Publication date | Access date | P/S
Rules: quote exactly from the text I attach; one claim per row; no facts from memory.
```

**Evidence log (excerpt)**

| # | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S |
|---|-------|-------|-------|--------|-----|------------------|-------------|-----|
| 1 | Q1 | Spacing improved retention in most workplace studies reviewed | "29 of 34 studies reported better delayed retention with spaced schedules" | Okafor & Lind, systematic review | doi.org/10.5555/jwlr.2021.014 | 2021-04 | 2026-11-30 | P |
| 2 | Q2 | Few studies measured job performance | "only 6 studies measured on-the-job outcomes, with mixed results" | Okafor & Lind | doi.org/10.5555/jwlr.2021.014 | 2021-04 | 2026-11-30 | P |
| 3 | Q3 | Longer gaps helped retention at 3 months, not at 1 week | "advantage of 7-day over 1-day intervals appeared only at the 90-day test" | Halvorsen, nurses | doi.org/10.5555/nes.2023.207 | 2023-09 | 2026-11-30 | P |
| 4 | Q4 | Spacing helped procedure learning less than fact learning | "effects were smaller for procedural tasks (d = 0.21) than declarative (d = 0.48)" | Varga & Tan | example.org/alr/2018/varga-tan | 2018-06 | 2026-11-30 | P |
| 5 | Q5 | Most studies were short and in one organisation | "follow-up rarely exceeded three months; most samples came from a single employer" | Okafor & Lind | doi.org/10.5555/jwlr.2021.014 | 2021-04 | 2026-11-30 | P |

---

## Step 6: Verify (citation check)

```
Run a citation check on every source in my list. For each:
1. Does the DOI or URL resolve to a page with the same title, authors and year?
2. Is the journal real and is the paper listed in its issue?
3. Does the quote in my evidence log appear in the text I attached?
4. Is the source cited by, or citing, another source in my list?
Mark each: Verified / Partly verified (say which part failed) / Not found.
```

**Sample output (excerpt)**

```
Okafor & Lind 2021: Verified. Title, authors and DOI match; quote found in Results.
Halvorsen 2023: Verified.
Varga & Tan 2018: Partly verified. Paper exists, but the year on the publisher page is 2019
(online first 2018). Use 2019 as the publication year.
Brandt, Mehra & Cole 2019: Not found. No DOI was given. No journal titled "Training Science
Quarterly" appears in the library catalogue. Okafor & Lind's reference list does not contain it.
```

### What went wrong, and how verification caught it

Source 2, "Brandt, Mehra & Cole (2019)", was a perfect fit for Q2: a field study with 410 staff
and sales performance as the outcome. It was also **invented**. The tool produced a plausible
title, authors and journal name because the question asked for exactly that kind of study, and
had no link to show.

Three signals gave it away: no link in the original output, no DOI, and the journal could not be
found in the library catalogue. The systematic review (row 1) also said only six studies measured
job outcomes, and this one was not among them. Tomás removed it. His first draft had a whole
paragraph built on it, claiming "strong evidence for job performance gains". After the check, the
honest finding is the opposite: evidence for job performance is **thin and mixed** (row 2).

The year error for Varga & Tan was small but would have lost marks: always take the date from the
publisher page ([Lesson 5.4](../modules/module-5-verification/04-hallucination-and-citation-checks.md)).

---

## Step 7: Synthesise

The weak version asks for a summary:

```
Summarise each of these papers.
```

That produces one paragraph per paper, which tutors call an "annotated list", not a review. The
strong version asks for synthesis
([Lesson 6.1](../modules/module-6-synthesis/01-summarise-vs-synthesise.md)):

```
Using only the verified evidence log, write a literature brief organised by THEME, not by paper.
Themes: retention, job transfer, interval length, content type, limits of the evidence.
For each theme: what the studies agree on, where they disagree, and why they might disagree
(sample, setting, measure). Cite (Author, year) after every claim, using only verified sources.
End with a short "gaps in the research" paragraph and a confidence label per theme.
```

**Sample output (excerpt)**

```
Retention. Across workplace studies, spaced schedules produce better delayed retention than
massed ones (Okafor & Lind, 2021), and the advantage of longer gaps may only show at longer test
delays (Halvorsen, 2023). Confidence: High.

Job transfer. Evidence is thin: only six studies measured work outcomes, with mixed results
(Okafor & Lind, 2021). Confidence: Low.
```

## Step 8: Review

```
Act as my tutor. Check this brief against the marking guide: synthesis by theme, critical
comparison, all citations verified and correctly formatted, limits discussed, word count.
List the three changes that would raise the mark most.
```

The review suggested adding why studies disagree on procedures vs facts, and moving the limits
section earlier. Tomás made both changes.

---

## Final deliverable (abstract of the brief)

> **Spaced practice for adult learners at work: a short literature brief**
>
> Spaced practice reliably improves delayed retention in workplace training (Okafor & Lind, 2021;
> Halvorsen, 2023). The benefit appears smaller for procedural skills than for facts (Varga & Tan,
> 2019), and longer intervals may help only when retention is tested months later (Halvorsen, 2023).
> Whether spacing improves job performance is not yet established: few studies measured it, and
> results were mixed (Okafor & Lind, 2021). Most studies were short and set in a single
> organisation, which limits how far the findings generalise.
>
> **Confidence:** retention High; interval effects Medium; job transfer Low.
> **Gap:** long-term field studies across several employers.

*(All sources above are fictional, for teaching only.)*

---

## Lessons from this case

| Moment | Lesson |
|--------|--------|
| Retention vs transfer split in Scope | Separate outcomes early ([2.1](../modules/module-2-question-framing/01-scoping-the-question.md)) |
| Systematic review first | Source strategy: start from a review ([3.3](../modules/module-3-research-planning/03-source-strategy.md)) |
| Invented field study | Every citation opened and checked ([5.4](../modules/module-5-verification/04-hallucination-and-citation-checks.md)) |
| Wrong year | Dates from the publisher page ([5.3](../modules/module-5-verification/03-recency-and-dates.md)) |
| Annotated list vs review | Synthesise by theme ([6.1](../modules/module-6-synthesis/01-summarise-vs-synthesise.md)) |

---

## Try it yourself

**Variant:** keep the topic, change the audience to a **training manager** who wants three
practical recommendations, not a graded brief.

**Expected outcome:**
- Scope adds "practical, one page"; boundaries may admit good practitioner sources (marked secondary).
- Recommendations carry confidence labels, and the job-transfer finding is stated honestly as weak.
- Every citation still passes the four-point citation check.

---
**Previous case:** [Market sizing](04-analyst-market-sizing.md) | **Next case:** [Big purchase](06-personal-big-purchase.md)
