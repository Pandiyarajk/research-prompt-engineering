# Module 3: Research Planning

## Lesson 2: Search Query Design

---

## 🎯 Lesson Overview

**Time Required:** 40 minutes
**Difficulty:** Intermediate
**Prerequisites:** Module 1, Module 2, Lesson 3.1

A research plan lists queries for each sub-question. This lesson is about making those queries
good. One query per sub-question finds what one phrasing happens to match. A small, deliberate
**query set** finds more, finds better sources, and finds the evidence that disagrees with you.

---

## 📚 From One Query to a Query Set

Whether the AI searches the web for you or you search by hand, the query decides what can be
found. A query that repeats the question word for word often returns opinion pieces that use
the same words. Sources that use different vocabulary, such as standards, official docs or
academic papers, are missed.

```
┌──────────────────────────────────────────────────────────────────────┐
│  A QUERY SET FOR ONE SUB-QUESTION                                    │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│   Sub-question 3: "How do browser test tools handle flaky tests?"    │
│                                                                      │
│   ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌────────────┐     │
│   │   CORE     │  │  SYNONYM   │  │  NARROW    │  │  COUNTER   │     │
│   │ the plain  │  │ the words  │  │ one source │  │ looks for  │     │
│   │ question   │  │ experts    │  │ type, date │  │ problems,  │     │
│   │ terms      │  │ actually   │  │ or format  │  │ criticism, │     │
│   │            │  │ use        │  │            │  │ failures   │     │
│   └─────┬──────┘  └─────┬──────┘  └─────┬──────┘  └─────┬──────┘     │
│         └───────────────┴───────┬───────┴───────────────┘            │
│                                 ▼                                    │
│                 Merged, de-duplicated results                        │
│                 (logged with the query that found them)              │
└──────────────────────────────────────────────────────────────────────┘
```

### The four query types

| Type | Purpose | Example for "flaky browser tests" |
|------|---------|-----------------------------------|
| **Core** | The plain terms of the sub-question | `flaky browser tests causes` |
| **Synonym** | The vocabulary specialists use | `non-deterministic end-to-end test failures retry` |
| **Narrow** | Target one source type, site kind, date range or file type | `flaky tests official documentation auto-wait` or a filter for the last 2 years |
| **Counter** | Find evidence against the expected answer | `auto-retry hides real bugs criticism` |

The counter query matters most and is skipped most. Without it, the research chain collects
only confirming evidence, and the verification step in Module 5 has nothing to weigh.

### Properties of a good query

1. **Specific nouns over adjectives.** "best", "top", "amazing" pull in marketing pages.
   Nouns like "release notes", "benchmark method", "guideline", "survey" pull in evidence.
2. **One idea per query.** A query that joins three concepts returns pages about none of them.
3. **Includes the boundary.** If the scoped question says "last 2 years" or "in the EU", the
   query or the search filter says so too.
4. **Uses the source's own words.** Standards say "requirement", forums say "issue", papers say
   "evaluation". Match the vocabulary of the source you want.
5. **Testable.** You can tell after one look at the results whether it worked.

### Operators: use them by capability, not by habit

Many search features support quoted phrases, exclusion, site or domain filters, file type
filters and date ranges. Syntax differs between tools, so describe the intent in your prompt
and let the AI translate:

```
For each query, also give a version using exact-phrase matching and a
date filter for the last 24 months, in whatever syntax the search
feature supports. If it supports none, say so.
```

---

## 🔑 Key Points

| Idea | In one line |
|------|-------------|
| Query set, not query | 2 to 4 queries per sub-question, of different types |
| Counter query | Always include one query that looks for the opposite answer |
| Vocabulary shift | Ask the AI which terms experts, standards and official docs use |
| Boundaries in the query | Time, region and scope from the scoped question go into filters |
| Log the query | Every finding records which query found it, so gaps are traceable |
| Revise on evidence | Change a query because results were poor, and write down why |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### Weak

```
Give me some search queries about whether remote work is good for
productivity.
```

**What goes wrong:**

- The topic has no scope, so the queries have none.
- The AI returns 10 rewordings of the same idea ("remote work productivity", "is remote work
  productive", "remote work productivity study").
- No counter queries: the results lean whichever way the first phrasing leans.
- No link to sub-questions, so you cannot tell which query serves which part of the plan.

### Strong

```
Here is sub-question 2 from my research plan:
"What peer-reviewed or government studies published since 2020 measured
the productivity of fully remote vs office-based knowledge workers, and
how did they measure productivity?"

Design a query set for it:
- 1 core query
- 1 synonym query using the terms researchers use (list the terms)
- 1 narrow query that targets peer-reviewed or official statistics
  sources, with a date filter from 2020
- 1 counter query that looks for studies finding the opposite of what
  the core query is likely to return

For each query give: the query text, the type, what result would show
it worked, and what result would show it failed.
Do not run the queries yet.
```

**Why it works:**

- It is tied to one sub-question with boundaries already set.
- Asking for researchers' vocabulary pulls in terms like "work from home", "telework",
  "output per hour", which plain wording misses.
- The narrow query targets the source types the plan requires.
- "Worked" and "failed" criteria make each query testable after one look.

---

## 🛠️ Worked Example 1 (technical): Investigating a Dependency Vulnerability

**Situation.** A QA engineer sees a security scanner warning about a widely used open source
logging library in their project. The plan's sub-question is: "Is the version we use affected,
and what is the fixed version?"

### Step 1: Ask for the query set

```
Sub-question: "Is version 2.3.1 of the open source logging library
<library-name> affected by the vulnerability reported by our scanner as
<advisory-id>, and which version fixes it?"

Design a query set: core, synonym, narrow, counter. The narrow query
must target primary sources: the project's own advisory or changelog and
the public vulnerability database entry. For each, state what a
successful result looks like. Do not run them.
```

### Step 2: Sample output (illustrative)

```
1. Core:    <library-name> <advisory-id> affected versions
   Success: a page listing the affected version range.

2. Synonym: <library-name> security advisory fixed in
   Terms used by maintainers: "security advisory", "fixed in",
   "patched versions", "affected versions".
   Success: the project's advisory page or release notes.

3. Narrow:  <advisory-id> in the public vulnerability database, plus
   the project changelog filtered to releases after the advisory date.
   Success: an official record with a version range and the
   changelog entry for the fix.

4. Counter: <library-name> <advisory-id> false positive OR not affected
   Success: maintainer statements or issue threads explaining when the
   scanner reports this wrongly (for example, the vulnerable module is
   not loaded by default).
```

### Step 3: Run and review

The engineer runs the queries. The narrow query finds the official record and the changelog.
The counter query finds an issue thread where the maintainers explain that the flaw is only
reachable when an optional feature is turned on. That changes the follow-up: the next
sub-question becomes "Do we enable that feature?" which is answered from the project's own
config, a primary source.

### Step 4: Revise and record

```
Query log for sub-question 4:
| Query | Type | Result | Kept? | Note |
|-------|------|--------|-------|------|
| core  | core | mixed blog posts | partly | 2 useful links |
| syn   | synonym | project advisory | yes | primary |
| narrow | narrow | database entry + changelog | yes | primary |
| counter | counter | maintainer issue thread | yes | changes next step |
```

**What the query set did.** The core query alone returned blog posts that repeated the alarm.
The counter query found the condition that made the risk real or not. That is the difference
between "upgrade everything tonight" and "check one setting, then plan the upgrade".

---

## 🛠️ Worked Example 2 (general): Should I Buy a Used Electric Car?

**Situation.** Someone is considering a used electric car that is 5 years old. Their
sub-question: "How much battery capacity does this model typically lose in 5 years, and how is
that measured?"

### Step 1: Ask for the query set and the vocabulary

```
Sub-question: "How much usable battery capacity does a 5-year-old
<model name> typically keep, and how is that measured?"

First list the terms that owners, testers and manufacturers use for
battery wear. Then design a query set: core, synonym, narrow, counter.
The narrow query should target the manufacturer's warranty terms and
independent test data. Do not run them yet.
```

### Step 2: Sample output (illustrative)

```
Terms: "battery degradation", "state of health (SOH)", "capacity
retention", "usable capacity", "battery warranty threshold".

1. Core:    <model name> battery after 5 years
2. Synonym: <model name> state of health capacity retention
3. Narrow:  <model name> battery warranty percentage capacity
            (manufacturer site) AND independent fleet data, last 3 years
4. Counter: <model name> battery replacement failure early degradation
```

### Step 3: What the person learns from the set

- The synonym query finds owner-reported state of health readings, which are more useful than
  general opinion.
- The narrow query finds the warranty terms: a stated capacity threshold over a stated period.
  That is a primary source and sets a floor on what the maker commits to.
- The counter query finds threads about a specific model year with more complaints. That is
  a lead to verify, not a conclusion.

### Step 4: Next step

The person adds a sub-question to the plan: "Did model year X have a known battery issue, and
was it fixed by a recall or update?" The query set changed the plan. That is normal: queries
and plans refine each other.

---

## 🔄 Query Revision: Reading Poor Results

When a query fails, change one thing and note why.

| What you see | Likely cause | Change |
|--------------|--------------|--------|
| All results are marketing or listicles | Adjectives in the query ("best") | Swap to evidence nouns ("benchmark", "study", "release notes") |
| Results are off topic | Ambiguous term | Add a disambiguating word or exact phrase |
| Results are old | No date boundary | Add a date filter or year |
| Results all agree | Only confirming phrasing | Add or sharpen the counter query |
| Very few results | Too narrow or wrong vocabulary | Use the synonym list; remove one constraint |
| Results are in the wrong region | No region boundary | Add country, regulator name or local terms |

A prompt for revision:

```
Query: "<query>"
Here are the titles and one-line snippets of the top results:
<paste>
Tell me why this query underperformed for sub-question <n>, and propose
one revised query that changes only one thing. Say what you changed.
```

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---------|---------|-----|
| One query per sub-question | Narrow, same-flavour results | Use a set of 2 to 4 typed queries |
| No counter query | Every source agrees, confidence is false | Always add one query for the opposite answer |
| Pasting the full question as the query | Long query, opinion pages | Extract 3 to 6 key nouns |
| Ignoring expert vocabulary | Missing papers, standards, docs | Ask the AI for the terms specialists use |
| Changing many things at once | You cannot tell what fixed it | Change one element per revision |
| Not logging which query found what | Cannot trace gaps later | Save the queries with the research plan and note in the evidence log which sub-question each row answers |
| Brand-specific syntax in the plan | Plan breaks when the tool changes | Describe intent (date filter, exact phrase); let the tool translate |

---

## 📝 Exercises

### Exercise 1: Build a query set

Pick one sub-question from your Lesson 3.1 plan. Ask the AI for a core, synonym, narrow and
counter query, each with a success criterion.

**Expected outcome:** four queries that are clearly different from each other, a list of at
least three specialist terms, and a counter query that would surface disagreement.

### Exercise 2: Diagnose a bad query

The query `best way to reduce flaky tests 2024 top tips amazing` returned only listicles.
Write down three things wrong with it and propose a revised query set.

**Expected outcome:** you note the adjectives, the missing specialist vocabulary and the lack
of a source target. Your set includes a narrow query aimed at official documentation or
engineering write-ups and a counter query about the downsides of retries.

### Exercise 3: Run and log

Run your query set from Exercise 1 (with web search, or by hand). Keep the query log table from
Worked Example 1.

**Expected outcome:** a filled log showing which query type produced the most useful source.
Often it is not the core query.

---

## ✅ Key Takeaways

- Each sub-question gets a **query set** of 2 to 4 typed queries: core, synonym, narrow,
  counter.
- The counter query is how you avoid collecting only confirming evidence.
- Ask the AI for the vocabulary specialists use; it often unlocks the best sources.
- Put the scoped question's boundaries (time, region) into filters.
- Revise one thing at a time, and log which query found each source.

---
**Next:** [Source Strategy: Primary vs Secondary](03-source-strategy.md)
