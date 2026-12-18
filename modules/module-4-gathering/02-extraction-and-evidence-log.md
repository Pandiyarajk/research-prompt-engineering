# Module 4: Gathering

## Lesson 2: Extraction and the Evidence Log

---

## 🎯 Lesson Overview

**Time Required:** 45 minutes
**Difficulty:** Intermediate
**Prerequisites:** Modules 1 to 3, Lesson 4.1

Search finds sources. Extraction turns them into evidence you can check. In this lesson you
build an **evidence log**: a table where every finding has a claim, the exact quote behind it,
the source, the URL, the publication date and the access date. The rule is simple and strict:
no quote, no row.

---

## 📚 The Evidence Log

The evidence log is the handoff format between gathering and verification. Later steps
(cross-check, synthesis) read the log, not the chat history.

```
┌──────────────────────────────────────────────────────────────────────┐
│  FROM SOURCE TO EVIDENCE LOG ROW                                     │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│   Source (page, PDF, doc)                                            │
│        │                                                             │
│        ▼                                                             │
│   EXTRACT: find the sentence that supports a claim                   │
│        │                                                             │
│        ▼                                                             │
│   ┌────────┬────────┬────────┬─────┬──────────────┬─────────────┐    │
│   │ Claim  │ Quote  │ Source │ URL │ Publication  │ Access date │    │
│   │ (your  │ (exact │ (title,│     │ date         │ (when you   │    │
│   │ words) │ words) │ author)│     │ (of source)  │ read it)    │    │
│   └────────┴────────┴────────┴─────┴──────────────┴─────────────┘    │
│        │                                                             │
│        ▼                                                             │
│   Verify (Module 5)  ──►  Synthesise (Module 6)                      │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

### The six columns

| Column | What goes in it | Why |
|--------|-----------------|-----|
| **Claim** | The finding in your own short words, one fact per row | What you will reason with |
| **Quote** | The exact words from the source that support the claim | Proof the claim is in the source, not invented |
| **Source** | Title, author or organisation, document type | Lets a reader judge the source |
| **URL** | The direct link (or a file name and page for documents) | Lets anyone re-open it |
| **Publication date** | When the source was published or last updated; "not stated" if absent | Recency matters (Module 5) |
| **Access date** | The day you read it | Web pages change; this pins your version |

You may add helper columns: sub-question number, query that found it, primary or secondary,
notes. The six above are the minimum.

### Why the quote is mandatory

AI models can produce fluent claims that are not in the source. They can blend two sources,
round a number, or turn "may" into "does". The quote column catches this:

- If the AI cannot give a quote, the claim is not logged.
- If the quote does not say what the claim says, the claim is wrong or overstated.
- You can search the source for the quote text to confirm it exists.

### One claim per row

"The library is fast and well maintained" is two claims with two different kinds of evidence.
Split it. One claim per row makes verification and synthesis possible.

### Dates: two different things

The **publication date** belongs to the source. The **access date** belongs to you. A page
published in 2021 and read today tells a different story from one updated last month. When the
source shows no date, write "not stated". Never let the AI guess one.

---

## 🔑 Key Points

| Idea | In one line |
|------|-------------|
| Evidence log | Claim, quote, source, URL, publication date, access date |
| No quote, no row | A claim without a supporting quote is not logged |
| One claim per row | Split compound statements |
| Exact quote | Copied, not paraphrased; short enough to check |
| "Not stated" | For missing dates or authors, never a guess |
| Log is the handoff | Verification and synthesis read the log, not the chat |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### Weak

```
Summarise these three articles about password policy and give me the
key points.
```

**What goes wrong:**

- A summary mixes the three sources. You cannot tell which point came from where.
- Nothing proves each point is in the text. Paraphrase can drift.
- Dates are dropped, so an outdated recommendation looks current.
- The output cannot be cross-checked or reused by the next step.

### Strong

```
Extract findings from the three sources below into an evidence log.

Rules:
- Output a Markdown table with columns:
  #, Sub-question, Claim, Quote, Source, URL, Publication date,
  Access date, Primary/Secondary
- One claim per row, in my own short words.
- Quote: the exact words from the source, copied, at most 2 sentences.
  If you cannot find a supporting quote, do NOT add the row.
- Publication date: as shown on the source, or "not stated". Do not
  guess.
- Access date: <today's date>.
- Only extract claims relevant to sub-questions 2 and 3 (below).
- After the table, list any statement you wanted to include but could
  not support with a quote.

Sub-question 2: What minimum password length do current guidelines
recommend?
Sub-question 3: Do current guidelines recommend forced periodic
password changes?

Sources:
[1] <title>, <URL>
<pasted text>
[2] ...
[3] ...
```

**Why it works:**

- The table is a fixed handoff format.
- "No quote, no row" blocks invented or blended claims.
- Dates are explicit, with "not stated" instead of guesses.
- The "could not support" list shows you what the AI wanted to say but could not prove.
- Relevance is tied to sub-questions, so the log stays focused.

---

## 🛠️ Worked Example 1 (technical): Logging Evidence for an API Timeout Decision

**Situation.** A QA engineer at a fictional company, Fabrikam Payments, must set test
expectations for calls to a public third-party API. The sub-questions: "What rate limits and
timeouts does the provider document?" and "What happens when a limit is exceeded?"

### Step 1: Gather (from Lesson 4.1)

The search loop found three sources: the provider's API reference page, its changelog, and a
community blog post. The provider is a fictional address-validation service, "Proseware
Address API", and the URLs below use example.com.

### Step 2: Extract

```
Extract into an evidence log (columns: #, Sub-q, Claim, Quote, Source,
URL, Publication date, Access date, Primary/Secondary).
No quote, no row. Dates as shown or "not stated".
Access date: <today>.
Sources pasted below.
```

### Step 3: Sample log (illustrative, fictional values)

```
| # | Sub-q | Claim                                         | Quote                                                         | Source                          | URL     | Publication date | Access date | P/S |
|---|-------|-----------------------------------------------|---------------------------------------------------------------|---------------------------------|---------|------------------|-------------|-----|
| 1 | 1     | Limit is 100 requests per minute per key      | "Each API key may make up to 100 requests per minute."        | Proseware API ref, Limits       | docs.example.com/limits | not stated       | <today>     | P   |
| 2 | 2     | Over-limit calls return status 429            | "Requests above the limit receive HTTP 429 Too Many Requests."| Proseware API ref, Errors       | docs.example.com/errors | not stated       | <today>     | P   |
| 3 | 2     | Responses include a retry-after header        | "A Retry-After header indicates when to retry."               | Proseware API ref, Errors       | docs.example.com/errors | not stated       | <today>     | P   |
| 4 | 1     | Limit was raised from 60 to 100 last year     | "Increased the default rate limit from 60 to 100 requests per minute." | Proseware changelog    | docs.example.com/changelog | 2026-03-04 (illustrative)        | <today>     | P   |
| 5 | 1     | Server timeout is 30 seconds                  | "in my tests the server seemed to give up after about 30s"    | Community blog post             | blog.example.com/proseware-limits | 2025-11-20 (illustrative)        | <today>     | S   |

Could not support with a quote:
- "The provider recommends exponential backoff." (Mentioned in the
  blog summary but not found in the provider's pages.)
```

### Step 4: Read the log critically

- Rows 1 to 4 are primary and quoted. Good.
- Row 5 is a blog author's observation ("seemed to", "about"). It is logged honestly as
  secondary. The claim column should be softened: "One user observed about 30 s timeouts."
- The "could not support" list shows a common pattern: a reasonable-sounding recommendation
  the AI would have stated as fact.
- The API reference shows no date. "not stated" plus the access date pins which version was
  read.

### Step 5: Hand off

The engineer saves the log as `evidence-log.md`. Module 5 will cross-check row 5 and look for
an official timeout figure.

---

## 🛠️ Worked Example 2 (general): Comparing Two Phone Plans

**Situation.** A student compares two mobile phone plans from fictional providers, Tailspin
Mobile and Litware Telecom. Sub-questions: "What is the total monthly cost including fees?" and
"What happens after the data allowance is used?"

### Step 1: Extract from the providers' plan pages and terms

```
Extract into an evidence log: #, Sub-q, Claim, Quote, Source, URL,
Publication date, Access date. No quote, no row. Pay special attention
to fees in the terms and conditions, not only the headline price.
After the table, list any headline claims that the terms contradict.
```

### Step 2: Sample log (illustrative)

```
| # | Sub-q | Claim                                    | Quote                                                       | Source                         | URL     | Publication date | Access date | P/S |
|---|-------|------------------------------------------|-------------------------------------------------------------|--------------------------------|---------|------------------|-------------|-----|
| 1 | 1     | Tailspin headline price is 15 per month  | "Just 15 a month"                                           | Tailspin plan page             | tailspin.example.com/plans | not stated       | <today>     | P   |
| 2 | 1     | Tailspin adds a 3 per month service fee  | "A monthly network access fee of 3 applies to all plans."   | Tailspin terms, section 4.2    | tailspin.example.com/terms | <date>           | <today>     | P   |
| 3 | 2     | Tailspin slows data after the allowance  | "Speeds are reduced to 1 Mbps once the allowance is used."  | Tailspin terms, section 6.1    | tailspin.example.com/terms | <date>           | <today>     | P   |
| 4 | 1     | Litware price is 17 per month, all-in    | "17 a month, no extra fees."                                | Litware plan page              | litware.example.com/plans | not stated       | <today>     | P   |
| 5 | 2     | Litware charges per extra GB             | "Additional data is charged at 2 per GB."                   | Litware terms, section 3       | litware.example.com/terms | <date>           | <today>     | P   |

Headline claims contradicted by terms:
- Tailspin "Just 15 a month": terms add a 3 monthly fee (row 2).
```

### Step 3: What the log shows

The cheaper headline is not the cheaper plan. Because each row has a quote and a section
reference, the student can check the two key facts in under a minute and decide based on how
they use data. A summary would likely have said "Tailspin is cheaper".

---

## 🔄 Extraction Prompt Template

```
Extract findings into an evidence log.
Columns: #, Sub-question, Claim, Quote, Source, URL, Publication date,
Access date, Primary/Secondary, Notes.

Rules:
1. One claim per row, in short plain words.
2. Quote = exact words from the source, at most 2 sentences.
   No quote, no row.
3. Publication date as shown on the source; otherwise "not stated".
4. Access date = <date>.
5. Only claims relevant to sub-questions: <list>.
6. Keep hedges: if the source says "may" or "about", the claim does too.
7. After the table: (a) statements you could not support with a quote,
   (b) contradictions between sources.

Sources:
[1] <title>, <URL>
<text>
```

### Checking the log yourself

Spend two minutes per log:

1. Pick three rows at random. Search the source for the quote text. Is it there, word for word?
2. Read each claim next to its quote. Does the claim say more than the quote?
3. Scan the dates. Any guesses? Any old sources for a fast-moving topic?

---

## 🌍 Real-World Scenario

**Role:** personal decision (planning a move)
**People:** a couple, Ana and Lee (fictional), moving flats across town in six weeks

### Context

They have quotes from two fictional removal companies, Blue Yonder Moving and Adventure Works
Removals. The sub-questions are: "What is the full price for our move?", "What happens if the
move is delayed or cancelled?" and "How is damage handled?" Each company sent a quote PDF and
a link to its terms. All figures are illustrative.

### First try

```
Here are two removal quotes and their terms. Which company is better
value? Summarise.
```

**What went wrong.** The summary said Blue Yonder was "cheaper and includes insurance". Lee
asked where "includes insurance" came from. Neither the AI nor Ana could find it. The quote said
"goods in transit cover", and the terms limited it to a fixed amount per item unless they paid
for extended cover. The summary also missed a charge for carrying items up more than two flights
of stairs, which applied to their new flat. A summary blends claims together, so there was no
way to see which sentence came from where.

### The fix: an evidence log

```
Extract into an evidence log with columns:
#, Sub-q, Claim, Quote, Source, URL, Publication date, Access date, P/S.

Rules: one claim per row; exact quote of at most 2 sentences; no
quote, no row; keep hedges ("up to", "may"); dates as shown or "not
stated". Access date: 2026-12-18.
Sub-questions: 1 full price, 2 delay or cancellation, 3 damage.
After the table, list (a) statements you could not support with a
quote and (b) differences between the quote PDF and the terms.

[S1] Blue Yonder quote PDF   [S2] Blue Yonder terms (moving.example.com/terms)
[S3] Adventure Works quote   [S4] Adventure Works terms (aw-removals.example.com/terms)
<pasted text>
```

Sample log (shortened, illustrative):

```
| # | Sub-q | Claim                                      | Quote                                                                    | Source        | URL                            | Publication date | Access date | P/S |
|---|-------|--------------------------------------------|--------------------------------------------------------------------------|---------------|--------------------------------|------------------|-------------|-----|
| 1 | 1     | Blue Yonder quote is 840                   | "Total quoted price: 840"                                                | S1, p.1       | (PDF)                          | 2026-12-10       | 2026-12-18  | P   |
| 2 | 1     | Stairs above 2nd floor cost extra          | "Carrying above the second floor is charged at 40 per floor."             | S2, clause 5.3| moving.example.com/terms       | not stated       | 2026-12-18  | P   |
| 3 | 3     | Damage cover is capped per item            | "Liability is limited to 50 per item unless extended cover is purchased." | S2, clause 9.1| moving.example.com/terms       | not stated       | 2026-12-18  | P   |
| 4 | 2     | Cancelling within 7 days costs half        | "Cancellation within 7 days of the move date incurs a 50% charge."        | S2, clause 11 | moving.example.com/terms       | not stated       | 2026-12-18  | P   |
| 5 | 1     | Adventure Works quote is 910, stairs incl. | "Price includes all floors and stairs."                                   | S3, p.1       | (PDF)                          | 2026-12-12       | 2026-12-18  | P   |
| 6 | 3     | Adventure Works covers full value          | "Goods are covered up to their declared value, to a maximum of 20,000."   | S4, clause 7  | aw-removals.example.com/terms  | 2025-06-01       | 2026-12-18  | P   |

Could not support with a quote:
- "Blue Yonder includes insurance." Only "goods in transit cover" with a
  per-item cap (row 3).
Quote vs terms:
- Blue Yonder quote does not mention the stairs charge (row 2).
```

### What went wrong on the second pass, and the fix

Ana checked three rows at random, as the lesson suggests. Row 6 matched the terms page, but the
page showed a date from the previous year, so she asked the company whether those terms still
applied to new bookings. The answer was yes, and she noted the reply as an extra row (source: a
reply from the company, primary, dated).

### Outcome

With their fourth-floor flat, Blue Yonder's real price was 840 + 2 x 40 = 920, plus extended
cover. Adventure Works at 910 was cheaper and covered more. The couple booked Adventure Works and
kept the log, so that if anything broke, they knew clause 7 and its exact words.

**Lesson for you.** "No quote, no row" turned a vague "includes insurance" into a capped
liability you can see. The log also made the hidden stairs charge obvious.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---------|---------|-----|
| Asking for a summary instead of a log | Blended points, no sources | Ask for the evidence log table |
| Accepting rows without quotes | Invented or overstated claims survive | No quote, no row |
| Paraphrased "quotes" | Quote text not found in the source | Require exact words; spot-check by search |
| Dropping hedges | "may reduce" becomes "reduces" | Rule: keep the source's hedges in the claim |
| Guessed dates | A plausible year with no basis | "not stated" when the source shows none |
| Compound claims | One row, two facts, one quote | Split into one claim per row |
| Logging only what you expected | Log looks one-sided | Extract counter-evidence from counter-query results too |
| Log lives only in the chat | Lost when the session ends | Save it as a file after each extraction |

---

## 📝 Exercises

### Exercise 1: Fix a bad log row

```
| Claim                                       | Quote                     | Source | URL | Pub. date | Access |
|---------------------------------------------|---------------------------|--------|-----|-----------|--------|
| The tool is the fastest and easiest to use  | "It's very fast"          | blog   |     | 2024      |        |
```

List every problem and rewrite it.

**Expected outcome:** compound claim (split), claim overstates the quote ("fastest" vs "very
fast"), "easiest" has no quote, source lacks title and author, URL and access date missing,
publication date may be a guess. The rewrite has one claim matching its quote, with "not
stated" where data is missing.

### Exercise 2: Build a log

Take two sources from your Lesson 4.1 loop. Use the template to extract into a log.

**Expected outcome:** 5 to 15 rows, every row with a quote and both date columns, and a
"could not support" list that is not empty. Spot-check three quotes.

### Exercise 3: Hedges

Ask the AI to extract claims from a short research abstract. Compare each claim's wording with
the abstract.

**Expected outcome:** you find any place where "suggests", "may" or "in this sample" was lost,
and correct the claim.

---

## ✅ Key Takeaways

- The evidence log has six required columns: claim, quote, source, URL, publication date,
  access date.
- No quote, no row. The quote is your defence against invented or overstated claims.
- One claim per row; keep the source's hedges.
- Write "not stated" for missing dates; never accept a guess.
- Save the log as a file. It is the input to verification, not the chat.

---
**Next:** [Long Documents and Context](03-long-documents-and-context.md)
