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
community blog post.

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
| 1 | 1     | Limit is 100 requests per minute per key      | "Each API key may make up to 100 requests per minute."        | Provider API reference, Limits  | <url-1> | not stated       | <today>     | P   |
| 2 | 2     | Over-limit calls return status 429            | "Requests above the limit receive HTTP 429 Too Many Requests."| Provider API reference, Errors  | <url-1> | not stated       | <today>     | P   |
| 3 | 2     | Responses include a retry-after header        | "A Retry-After header indicates when to retry."               | Provider API reference, Errors  | <url-1> | not stated       | <today>     | P   |
| 4 | 1     | Limit was raised from 60 to 100 last year     | "Increased the default rate limit from 60 to 100 requests per minute." | Provider changelog     | <url-2> | <date>           | <today>     | P   |
| 5 | 1     | Server timeout is 30 seconds                  | "in my tests the server seemed to give up after about 30s"    | Community blog post             | <url-3> | <date>           | <today>     | S   |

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
| 1 | 1     | Tailspin headline price is 15 per month  | "Just 15 a month"                                           | Tailspin plan page             | <url-a> | not stated       | <today>     | P   |
| 2 | 1     | Tailspin adds a 3 per month service fee  | "A monthly network access fee of 3 applies to all plans."   | Tailspin terms, section 4.2    | <url-b> | <date>           | <today>     | P   |
| 3 | 2     | Tailspin slows data after the allowance  | "Speeds are reduced to 1 Mbps once the allowance is used."  | Tailspin terms, section 6.1    | <url-b> | <date>           | <today>     | P   |
| 4 | 1     | Litware price is 17 per month, all-in    | "17 a month, no extra fees."                                | Litware plan page              | <url-c> | not stated       | <today>     | P   |
| 5 | 2     | Litware charges per extra GB             | "Additional data is charged at 2 per GB."                   | Litware terms, section 3       | <url-d> | <date>           | <today>     | P   |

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
