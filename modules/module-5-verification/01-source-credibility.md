# Module 5: Verification

## Lesson 1: Source Credibility

---

## 🎯 Lesson Overview

**Time Required:** 40 minutes
**Difficulty:** Intermediate
**Prerequisites:** Modules 1 to 4

Your evidence log from Module 4 treats every row the same. A line from the official documentation and a
line from an anonymous forum post look equally solid in a table. This lesson teaches you to rate each
source with a short checklist, record why, and get the AI to help without letting it decide for you.

---

## 📚 What Makes a Source Credible?

Credibility is not "is this true". It is "how much should I trust this source **for this claim**".
The same source can be strong for one claim and weak for another. A vendor's own documentation is the
best source for what its product's settings are called. It is a weak source for whether its product is
faster than a competitor's.

We use five questions. You can remember them as **WHO-HOW-WHEN-WHY-WHERE**:

```
┌──────────────────────────────────────────────────────────────────────┐
│  THE FIVE CREDIBILITY QUESTIONS                                      │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  WHO    Who wrote it? Named author, organisation, or anonymous?      │
│         Do they have direct knowledge of this topic?                 │
│                                                                      │
│  HOW    How do they know? First-hand (they built it, measured it,    │
│         ran the study) or second-hand (they read it somewhere)?      │
│                                                                      │
│  WHEN   When was it published or last updated? Does the claim        │
│         depend on time? (Lesson 3 goes deeper)                       │
│                                                                      │
│  WHY    Why was it written? To inform, to sell, to persuade,         │
│         to get clicks? Does the author gain if you believe it?       │
│                                                                      │
│  WHERE  Where was it published? Reviewed journal, official docs,     │
│         standards body, news outlet, personal blog, forum, AI        │
│         generated page?                                              │
│                                                                      │
│   All five answered  ──►  Rating: High / Medium / Low + reason       │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

### Primary and secondary sources (a reminder from Module 3)

A **primary source** is the origin of the claim: the specification, the release notes, the dataset, the
law, the study itself. A **secondary source** reports on a primary source: a news article about a study,
a blog post that explains the release notes.

Secondary sources are useful for finding primary ones. For the evidence log, try to trace each claim back
to its primary source. If you cannot, mark that in the credibility reason.

### Source types and their usual strengths

| Source type | Usually strong for | Usually weak for |
|---|---|---|
| Official documentation | Feature names, settings, supported versions | Comparisons, real-world performance |
| Release notes, changelogs | What changed and when | Why it changed, how well it works |
| Standards and specifications | What is required or allowed | How products actually behave |
| Peer-reviewed research | Measured effects, methods | Very recent developments |
| Government and regulator pages | Rules, deadlines, official figures | Interpretation for your case |
| Reputable news outlets | Events, dates, who said what | Technical detail |
| Expert blogs with named authors | Practical experience, workarounds | Broad claims, statistics |
| Forums and Q&A sites | Symptoms, workarounds, edge cases | Anything presented as general truth |
| Vendor marketing pages | What the vendor claims | Independent proof of those claims |
| Unknown or AI-generated pages | Leads to follow | Anything you plan to cite |

This table is a starting point, not a rule. A forum answer from the project's maintainer, with a link to
the commit, can be stronger than a news article.

---

## 🔑 The Credibility Columns

Add two columns to your evidence log:

| Column | Values | Example |
|---|---|---|
| **Credibility** | High / Medium / Low | Medium |
| **Credibility reason** | One line: source type plus the deciding factor | "Named expert blog, first-hand test, but 2 years old" |

Rules for the rating:

| Rating | Use when |
|---|---|
| **High** | Primary source, or a reputable secondary source with clear method, and no strong motive to mislead |
| **Medium** | Credible author but second-hand, or older, or some motive, or method not shown |
| **Low** | Anonymous, no method, strong commercial motive, cannot trace to a primary source, or AI-generated |

A Low rating does not mean "delete". It means "do not rely on this alone". Lesson 2 shows how to
cross-check Low and Medium rows.

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak Prompt

```
Are these sources reliable?

[pastes 8 URLs]
```

**What goes wrong:**

- The AI answers "yes, these are generally reputable sources" for most of them. It has no criteria, so
  it falls back on the brand of the website.
- It rates the source in general, not for the specific claim you took from it.
- It may not open the URLs at all and guess from the domain name.
- You get no reasons you can check, so you cannot disagree with it.

### ✅ Strong Prompt

```
You are helping me rate sources in an evidence log. Do not decide whether the
claims are true. Rate how much each source should be trusted FOR THE CLAIM
listed next to it.

For each row, answer the five questions in one short phrase each:
- WHO wrote it (named author / organisation / anonymous)
- HOW they know (first-hand or second-hand; name the primary source if cited)
- WHEN it was published or last updated (write "not shown" if missing)
- WHY it was written (inform / sell / persuade / unclear)
- WHERE it was published (source type from this list: official docs,
  release notes, standard, peer-reviewed, government, news, expert blog,
  forum, vendor marketing, unknown)

Then give a rating:
- High: primary source or strong secondary with a clear method, no strong motive
- Medium: credible but second-hand, older, some motive, or method not shown
- Low: anonymous, no method, strong motive, untraceable, or AI-generated

Rules:
- Only use what is visible in the source text I provide. If you did not
  read the page, say "NOT READ" and do not rate it.
- If a secondary source names a primary source, list it so I can trace it.

Output a table: Row | WHO | HOW | WHEN | WHY | WHERE | Rating | Reason (max 12 words)

Evidence log rows:
[paste rows: claim, quote, source, URL]

Source texts:
[paste the text of each source, or attach the source pack]
```

**Why it works:**

- It separates "trust this source" from "this claim is true". Truth is checked in Lesson 2.
- It rates per claim, not per website.
- It gives the AI the rating rules, so its answer is repeatable and you can check it against them.
- "NOT READ" stops the AI from rating a page it never saw.
- It asks for primary sources to trace, which is often more useful than the rating itself.

---

## 🛠️ Worked Example 1 (technical): Is a test runner's retry feature safe for flaky tests?

**Scoped question (from Module 2):** "For our team of 6 QA engineers, does turning on automatic test
retries in our open-source test runner hide real bugs, and what settings do maintainers recommend?
Limit: the current major version, sources from the last 2 years."

The evidence log from Module 4 has these rows (shortened, sources fictional, URLs illustrative):

| # | Claim | Source | URL |
|---|---|---|---|
| 1 | Retries are configured per project with a `retries` setting | Runner official docs, "Test retries" page | docs.example-runner.org/retries |
| 2 | Tests that pass on retry are reported as "flaky", not "passed" | Runner release notes v3.4 | example-runner.org/releases/3.4 |
| 3 | Retries hide 40% of real bugs | Blog post "Why retries are evil" | someblog.example.com/retries-evil |
| 4 | Set retries to 2 in CI and 0 locally | Forum answer, 120 upvotes | forum.example.com/q/88123 |
| 5 | Our product removes flaky tests automatically | Vendor page for a paid add-on | addon.example.com/features |

### Step 1: Rate the sources

```
[the strong prompt above, with the 5 rows and the text of each page]
```

**Sample output (shortened):**

| Row | WHO | HOW | WHEN | WHY | WHERE | Rating | Reason |
|---|---|---|---|---|---|---|---|
| 1 | Project maintainers | First-hand | Updated Oct-2026 | Inform | Official docs | High | Primary source for config names |
| 2 | Project maintainers | First-hand | Jan-2025 | Inform | Release notes | High | Primary; note date, check later versions |
| 3 | Named author | Second-hand, no data shown | Not shown | Persuade | Expert blog | Low | Statistic with no method or source |
| 4 | Anonymous user | First-hand practice | Mar-2026 | Inform | Forum | Medium | Practical advice, not maintainer guidance |
| 5 | Vendor | First-hand claim | Not shown | Sell | Vendor marketing | Low | Commercial claim, no independent proof |

### Step 2: Challenge one rating

The AI rated row 4 as Medium. Upvotes are not a credibility signal by themselves. Ask:

```
For row 4, the forum answer: does the page show that the author is a
maintainer or links to official guidance? Quote the line if so. If not,
should the rating stay Medium or drop to Low for the claim
"maintainers recommend 2 retries in CI"?
```

**Sample output:**

```
The answer does not link to official guidance and the author is not marked
as a maintainer. For the claim "maintainers recommend 2 retries in CI" the
rating should be Low: the source does not speak for maintainers. For the
narrower claim "some teams use 2 retries in CI and 0 locally", Medium is
reasonable.
```

**Lesson:** the rating changed because the claim was too broad for the source. Rewrite the claim in the
log to match what the source can support.

### Step 3: Trace a secondary source

Row 3 quotes a statistic without a method. Ask:

```
Row 3 claims "retries hide 40% of real bugs". Does the page cite a study,
dataset or primary source for this number? Quote the citation exactly. If
none, say "no source given".
```

**Sample output:**

```
No source given. The number appears once, in the second paragraph, with no
link or reference.
```

Mark row 3 as Low with reason "unsourced statistic" and add a note to look for a real study in Lesson 2.
Do not delete it yet: it might lead to a primary source.

### Step 4: Human check

Open rows 1 and 2 yourself. Confirm the quote is on the page and the date matches. This takes two minutes
and catches the case where the AI read a cached or different page.

**Updated log (new columns only):**

| # | Credibility | Credibility reason |
|---|---|---|
| 1 | High | Official docs, primary for config |
| 2 | High | Release notes, primary; check newer versions |
| 3 | Low | Unsourced statistic, persuasive tone |
| 4 | Medium | Forum practice, not maintainer advice (claim narrowed) |
| 5 | Low | Vendor marketing, no independent proof |

---

## 🛠️ Worked Example 2 (general): Choosing a standing desk for back pain

**Scoped question:** "For one office worker with mild lower back pain, does using a standing desk part of
the day help, and how many hours of standing do reputable health sources suggest? Sources in English,
last 5 years."

Evidence log rows (fictional sources, illustrative URLs):

| # | Claim | Source |
|---|---|---|
| 1 | Alternating sitting and standing reduced self-reported back discomfort in a small trial | Peer-reviewed journal article |
| 2 | Standing desks "cure" back pain | Desk manufacturer's product page |
| 3 | Experts suggest starting with 30 minutes of standing per hour of sitting | Health news article quoting a physiotherapist |
| 4 | Standing all day causes varicose veins | Social media post |
| 5 | Public health guidance encourages breaking up long periods of sitting | National health service web page |

### Step 1: Rate with the five questions

Use the same strong prompt. **Sample output:**

| Row | WHO | HOW | WHEN | WHY | WHERE | Rating | Reason |
|---|---|---|---|---|---|---|---|
| 1 | Named researchers | First-hand study | 2023 | Inform | Peer-reviewed | High | Primary study; note small sample |
| 2 | Manufacturer | Claim, no data | Not shown | Sell | Vendor marketing | Low | Strong motive, absolute claim |
| 3 | Journalist quoting expert | Second-hand | 2025 | Inform | News | Medium | Expert named, no study cited |
| 4 | Anonymous account | Unclear | 2024 | Persuade | Forum/social | Low | No author, no source |
| 5 | Public health body | Summarises evidence | Updated 2025 | Inform | Government | High | Official guidance |

### Step 2: Check the "High" is high for this claim

Row 1 is a real study, but a small one. Ask:

```
Row 1 is rated High. Is it High for the claim "standing desks help back
pain in general", or only for "alternating reduced self-reported discomfort
in this trial"? Use the study's own words about its limits.
```

**Sample output:**

```
High for the narrow claim only. The authors state the sample was small and
the follow-up was short, and they call for larger trials. For the general
claim, rate Medium at most.
```

### Step 3: Trace row 3 to a primary source

```
Row 3 quotes a physiotherapist. Does the article link to any guideline or
study for "30 minutes per hour"? If not, what search would find the
primary source?
```

The AI suggests a search for public guidance on sitting and standing time. You add that to the plan for
Lesson 2 instead of trusting the number now.

**What you learned:** the strongest source (row 1) only supports a narrow claim, and the most specific
advice (row 3) has no primary source yet. Both facts matter more than the label.

---

## 🌍 Real-World Scenario

**Role:** a backend developer at a fictional online bookshop, "Tailspin Books".

**Context:** On a Monday morning a chat message goes round the team: "Critical security hole in our
JSON parsing library, patch now!" It links to a news site summary. The developer has one hour before
the release freeze and must decide: patch today, or schedule it for next sprint. All names, versions
and scores below are illustrative.

### The first try

```
Is there a critical vulnerability in our JSON parsing library? Should we patch?
```

**Sample output (shortened):**

```
Yes. A critical vulnerability (severity 9.8) allows remote code execution in
all versions before 4.2. Security researchers recommend upgrading
immediately. Source: the project's security advisory.
```

**What went wrong:** the answer sounds sure, but the developer cannot tell which page it read. When she
opens the news summary, it says "up to 9.8" and "all versions". The project's own advisory, found by
hand, lists only versions 3.0 to 3.9 and says the flaw needs a non-default setting turned on. The AI
merged a news headline with a guess and labelled it "the project's advisory".

### The fix: rate each source for each claim

She pastes the text of three pages and asks for a rating per claim.

```
You are checking a security claim before a patch decision.
Claims to check:
  C1. Our library version (3.7) is affected.
  C2. The flaw is exploitable in the default configuration.
  C3. Severity is critical.
Sources (full text pasted below, each with its URL):
  S1. The project's own security advisory
  S2. The public vulnerability database entry
  S3. A news site summary
For each claim and each source, answer WHO wrote it, HOW they know,
WHEN it was published, WHY it was written, WHERE it appears. Then give a
rating (High / Medium / Low) for that claim only, with one reason.
If a source does not address a claim, write "SILENT". Quote the exact
words you rely on. Do not use any page I did not paste.
```

**Sample output (shortened):**

| Claim | Source | Rating | Reason | Quote |
|---|---|---|---|---|
| C1 | S1 advisory | High | Maintainers, first-hand | "Affected versions: 3.0 through 3.9" |
| C1 | S3 news | Low | Second-hand, overstated | "all versions of the library" |
| C2 | S1 advisory | High | Maintainers describe trigger | "only when the polymorphic type option is enabled" |
| C2 | S2 database | SILENT | Does not mention configuration | (none) |
| C3 | S2 database | High | Official score with vector | "Base score 8.1" |
| C3 | S3 news | Low | Rounded up for the headline | "up to 9.8" |

### Checking her own code

The rating tells her which source to trust, not whether her service is exposed. One more prompt, with
the relevant config file pasted (no secrets in it):

```
Here is our parser configuration. Using only the S1 quote for C2, is the
trigger option enabled? Answer "enabled", "disabled" or "cannot tell",
and quote the config line.
```

```
disabled. Line 14: polymorphicTypes: false
```

### Outcome

- Version 3.7 is affected (High, primary source), but the trigger option is off in her service.
- She logs the patch as "this sprint, not today", with the advisory URL, publication date and access
  date in the evidence log, and a note: "re-check if anyone turns on polymorphic types".
- The team's chat message is corrected with a link to the primary advisory instead of the news story.

**What this shows:** a news summary is a lead, not a source for severity or scope. Rating per claim
turned a panic into a scheduled fix with a written reason.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Rating the website, not the claim | Everything from a famous site is High | Rate each row for its own claim |
| Trusting the domain name | ".org" or ".gov" accepted without reading | Answer the five questions from the page text |
| Letting the AI rate unread pages | Confident ratings for URLs it never opened | Require "NOT READ" and paste the text |
| Deleting Low sources | Leads to primary sources are lost | Keep them, mark Low, trace or cross-check |
| Upvotes or popularity as proof | A popular answer rated High | Popularity is not method; ask HOW they know |
| No reason recorded | You cannot defend the rating later | One short reason per row, always |
| Ignoring motive | Vendor claims treated as neutral facts | Ask WHY it was written |

---

## 📝 Exercises

### Exercise 1: Rate five rows

Take five rows from your own Module 4 evidence log. Run the strong prompt with the source text pasted.
Then rate the same rows yourself without looking at the AI's answer.

**Expected outcome:** a table with both ratings. Where you disagree, write one line on who was right and
why. Most learners find the AI is generous with Medium.

### Exercise 2: Narrow the claim

Find one row where the source is strong but the claim is broader than the source supports. Rewrite the
claim so the rating can stay High.

**Expected outcome:** for example, "Library X is fast" becomes "Library X's own benchmark reports
faster startup than its previous version". The new claim is smaller and true to the source.

### Exercise 3: Trace one secondary source

Pick a Medium or Low row that reports someone else's finding. Use the AI to find what it cites, then find
the primary source yourself.

**Expected outcome:** either a new High row pointing to the primary source, or a note "primary source
not found", which lowers your confidence in that claim for Module 6.

---

## ✅ Key Takeaways

- Credibility is per claim, not per website.
- Use the five questions: WHO, HOW, WHEN, WHY, WHERE. Record a rating and a one-line reason.
- Tell the AI the rating rules and make it say "NOT READ" for pages it did not see.
- A strong source for a broad claim is often a strong source for a narrower one. Narrow the claim.
- Low does not mean delete. It means cross-check or trace to a primary source.
- Always open the High rows yourself before you rely on them.

---
**Next:** [Lesson 2: Cross-Checking and Contradictions](02-cross-checking-and-contradictions.md)
