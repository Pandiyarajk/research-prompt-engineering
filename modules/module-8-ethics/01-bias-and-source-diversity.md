# Module 8: Ethics and Responsible Research

## Lesson 1: Bias and Source Diversity

---

## 🎯 Lesson Overview

**Time Required:** 45 minutes
**Difficulty:** Intermediate
**Prerequisites:** Modules 1 to 6

In Module 5 you rated each source for each claim. A log full of High ratings can still give a one-sided
answer, because every source came from the same kind of place, or the same side of a debate. This lesson
shows where selection bias comes from, how to check a source set for missing voices, and how to prompt
the AI for the strongest evidence against your current answer.

---

## 📚 Where Selection Bias Comes From

**Selection bias** means the evidence you look at is not a fair sample of the evidence that exists. You
did not choose to be unfair. The bias came in through the way sources reached you.

In an AI research chain it can enter at four points:

```
┌──────────────────────────────────────────────────────────────────────┐
│  FOUR PLACES SELECTION BIAS ENTERS A RESEARCH CHAIN                  │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  1. THE QUESTION   "Why is X better than Y?" only invites            │
│                    evidence for X.                                   │
│                                                                      │
│  2. THE SEARCH     Results are ranked. Popular, recent, well-linked  │
│                    and English-language pages tend to rise. Quiet    │
│                    or paywalled sources sink.                        │
│                                                                      │
│  3. THE AI ANSWER  The model reflects what was common in its         │
│                    training data and what its search step returned.  │
│                    Common is not the same as correct or complete.    │
│                                                                      │
│  4. THE SOURCE     You or a colleague picked the excerpts. A pack    │
│     PACK           built to support a decision tends to support it.  │
│                                                                      │
│   Check all four  ──►  Diversity check + opposing-evidence step      │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

### 1. The question

A loaded question decides the answer before the research starts. "What are the benefits of moving to
microservices?" will return benefits. "What happened to teams of our size that moved to microservices,
good and bad?" can return both. Module 2 taught you to scope a question. Here you also check its tilt.

### 2. Search results

Search engines and the search step inside AI tools rank results. You do not see how. Pages that are
popular, linked from many places, recently updated or written for search engines often rank higher. That
means:

- Vendor and marketing pages can outrank independent tests.
- Large organisations can outrank small ones with first-hand experience.
- Content in one language can crowd out content in others.
- A view that was widely repeated can look like consensus when it is one source copied many times
  (you met this in Lesson 5.2).

### 3. AI answers

An AI answer without search reflects patterns in its training data. An AI answer with search reflects
the pages its search step picked. In both cases the answer leans toward what is common. Ask a model
"what do experts say about X" and you will usually get the most repeated view, stated smoothly, with
the minority view shortened or missing.

### 4. The source pack

A source pack (Module 4) is a fixed set of excerpts. It is a good tool because it controls what the AI
reads. It is also a risk, because whoever built it chose what to leave out. A pack built by the team that
proposed a change will rarely contain the strongest case against it.

---

## 🔑 Key Points: The Diversity Check

Before you synthesise, look at the whole source set, not one row at a time. Ask five questions:

| Question | What to look for | Warning sign |
|---|---|---|
| **Type** | Mix of primary, secondary, official, independent | Every source is vendor or every source is a blog |
| **Stance** | Sources for, against and neutral on the main claim | Nothing against, or "against" only from weak sources |
| **Who is affected** | Voices of the people the decision touches | Only managers, only engineers, only sellers |
| **Where and when** | Regions, languages, time periods that matter to the question | All from one country or one year when the question is wider |
| **Independence** | Different origins, not copies of one press release | Five rows that trace back to one source |

Record the result in one short note under your evidence log, for example:

```
Diversity check (Dec-2026):
- Type: 3 primary, 4 secondary. OK.
- Stance: 6 for, 1 against (Low credibility). GAP: need strong opposing source.
- Affected people: no source from end users. GAP.
- Region: all sources from one country; question is about that country only. OK.
- Independence: rows 2, 4, 5 copy one vendor announcement. Count as 1.
```

A gap does not always mean the answer is wrong. It means you cannot yet say it is fair. Either fill the
gap or state it in the final answer (Lesson 3).

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak Prompt

```
Is my research balanced?

[pastes final summary]
```

**What goes wrong:**

- The AI sees only the summary, not the sources, so it cannot tell what was left out.
- It usually answers "the summary appears balanced and well-sourced", because nothing in the text
  contradicts itself.
- "Balanced" has no criteria, so the answer cannot be checked.
- It does not ask for any new evidence, so the gap stays a gap.

### ✅ Strong Prompt

```
You are checking a research source set for selection bias. Do not judge
whether the conclusion is right. Judge whether the evidence behind it is a
fair sample.

Scoped question: [paste]
Current conclusion (draft): [paste one or two sentences]
Evidence log: [paste rows: #, claim, source, source type, credibility]

Do these four things:
1. For each row, label its stance on the conclusion: FOR, AGAINST, NEUTRAL.
2. Group rows that share one origin (same study, same press release,
   same author). Count each group as one source.
3. List the groups of people affected by this question. For each, say
   whether any row speaks from their position. Write "MISSING" if none.
4. Describe the strongest opposing evidence that a fair critic would look
   for. Give search queries to find it. Do not invent sources or results.

Output:
- Table: Row | Stance | Origin group
- Count: independent FOR / AGAINST / NEUTRAL
- Missing voices: list
- Opposing evidence to look for: up to 5 items, each with a search query
```

**Why it works:**

- It separates "is the evidence fair" from "is the conclusion right".
- Grouping by origin stops copies from counting as extra support.
- It asks about people affected, which the AI rarely raises unless asked.
- It asks for queries, not answers, so the AI cannot invent an opposing source to look balanced.
- Every output can be checked against the log.

---

## 🛠️ Worked Example 1 (technical): Should we adopt a code-generation assistant for the whole QA team?

**Scoped question:** "For a fictional QA team of 12 at 'Contoso Payments', does adding an AI code
assistant to test automation work reduce the time to write new tests without lowering test quality?
Evidence from the last 2 years."

The evidence log after Module 5 (sources fictional, URLs illustrative):

| # | Claim | Source | Type | Credibility |
|---|---|---|---|---|
| 1 | Users completed coding tasks faster in a controlled study | Vendor-funded study | Peer-reviewed, vendor funded | Medium |
| 2 | "Teams ship tests twice as fast" | Vendor product page | Vendor marketing | Low |
| 3 | Same speed-up as row 1, reported in a news article | Tech news site | News | Medium |
| 4 | Same speed-up as row 1, in a conference talk | Vendor engineer's talk | Expert talk | Medium |
| 5 | Our pilot: 3 engineers wrote tests faster over 2 weeks | Internal pilot notes | Primary, small | Medium |
| 6 | Generated tests had weaker assertions in a code review sample | Independent blog, named author | Expert blog | Medium |

### Step 1: Run the diversity prompt

```
[strong prompt above, with the question, draft conclusion "Adopt for the
whole team" and the 6 rows]
```

**Sample output (shortened):**

| Row | Stance | Origin group |
|---|---|---|
| 1 | FOR | A (vendor study) |
| 2 | FOR | B (vendor marketing) |
| 3 | FOR | A |
| 4 | FOR | A |
| 5 | FOR | C (internal pilot) |
| 6 | AGAINST | D (independent blog) |

```
Independent count: FOR 3 (A, B, C), AGAINST 1 (D), NEUTRAL 0.
Two of the three FOR groups are from the vendor.

Missing voices:
- Reviewers who maintain generated tests later: MISSING
- Junior engineers, who may learn less: MISSING
- Security or compliance staff (generated code and licences): MISSING

Opposing evidence to look for:
1. Independent studies of AI-generated test quality
   query: "AI generated unit tests assertion quality study"
2. Maintenance cost of generated code over months
   query: "AI generated code maintenance defects longitudinal"
3. Effect on learning for junior developers
   query: "AI coding assistant novice programmers learning outcomes"
```

### Step 2: Human check on the grouping

Open rows 3 and 4. Both cite the row 1 study. The AI was right: three rows, one origin. The log looked
like four supporting sources. It has two independent ones, plus a vendor page.

### Step 3: Ask for the strongest case against

```
Act as a fair critic of the draft conclusion "Adopt for the whole team".
Using ONLY rows in the log and general reasoning (no new facts), give the
three strongest arguments against it. For each, say what evidence would
make the argument stronger or weaker.
```

**Sample output (shortened):**

```
1. Speed was measured, quality was not. Rows 1 and 5 measure time to
   write; only row 6 looks at quality, and it is negative.
   Would change my view: an independent quality comparison.
2. The pilot is small and short (3 people, 2 weeks). Novelty effects
   are possible.
   Would change my view: a longer pilot with a control group.
3. Most support traces to the vendor.
   Would change my view: one independent replication.
```

### Step 4: Fill or state the gap

You run the three queries. You find one independent study on test quality (add it as row 7, rate it in
Module 5 style). You find nothing on junior learning in your time budget.

**Revised conclusion:** "Run a 6-week pilot with 6 engineers, measuring both writing time and review
findings, before a team-wide decision." The diversity note records "junior learning: no evidence found".

**What changed:** the evidence did not get worse. You found out it was narrower than it looked.

---

## 🛠️ Worked Example 2 (general): Choosing a neighbourhood to move to

**Scoped question:** "For a family with two school-age children and one parent commuting by train, which
of two neighbourhoods in our city, 'Riverside' or 'Hillcrest' (fictional), suits us better? Last 3 years."

The source set the parent gathered:

| # | Source | Type | Stance on "Riverside is better" |
|---|---|---|---|
| 1 | Estate agent's Riverside guide | Marketing | FOR |
| 2 | Property listing site's area page | Marketing | FOR |
| 3 | A Riverside resident's blog | Personal blog | FOR |
| 4 | City council school catchment map | Official | NEUTRAL |
| 5 | Train timetable | Official | NEUTRAL |

### Step 1: Spot the tilt in the question

The parent's first prompt was:

```
Why is Riverside a great place for families?
```

That prompt only asks for reasons in favour. The rewrite:

```
Compare Riverside and Hillcrest for a family with two school-age children
and a parent commuting by train. For each area, list advantages AND
disadvantages, and say which kind of source each point would need
(official data, resident experience, independent review).
```

### Step 2: Run the diversity check

The AI reports: three of five sources are FOR Riverside and none are about Hillcrest at all. Two are
written to sell homes. Missing voices: Hillcrest residents, parents at the local schools, people who
moved away from Riverside.

### Step 3: Ask whose voice is missing, then go and find it

```
Who would know the downsides of living in Riverside that an estate agent
would not mention? List the kinds of people or sources, and one public
place each could be found (no names of real people).
```

**Sample output:**

```
- Current residents: local community forums, neighbourhood groups
- Parents: school newsletters, published school inspection reports
- Commuters: public transport reliability reports for that line
- People who moved away: forum threads comparing the two areas
- Local authority: planning applications (future building work)
```

The parent reads a community forum and a published school report for each area. The forum shows
frequent complaints about evening train cancellations on Riverside's line (one forum, so rated Medium).

**Outcome:** Riverside still wins on schools, but the commute concern is now on the list, with a plan to
test the train at rush hour before deciding. The answer is fairer, and it is still the parent's choice.

---

## 🌍 Real-World Scenario

**Role:** an HR policy advisor at a fictional logistics company, "Northwind Logistics".

**Context:** The leadership team asks: "Should we move warehouse staff to a four-day week?" The advisor
has two days to prepare a briefing. All figures below are illustrative.

### The first try

The advisor asks an AI tool with web search:

```
What does the research say about the four-day work week?
```

**Sample output (shortened):**

```
Research shows the four-day week improves wellbeing, reduces burnout and
maintains productivity. Several large trials reported that most
participating companies chose to continue after the trial.
```

**What went wrong:** the answer sounded complete. When the advisor opened the sources, every one
described office or knowledge work. None covered shift-based, physical work like warehouses. The
companies that joined the trials had volunteered, so they were likely to be ones that expected it to
work. And no source spoke for warehouse staff themselves, or for customers who need deliveries six
days a week.

### The fix: a diversity check, then targeted gathering

```
Scoped question: Should Northwind move warehouse staff (shift work,
physical tasks, 6-day customer delivery schedule) to a four-day week?

Here are the 7 sources I have, with type and setting.
[paste rows]

1. For each source, give its work setting (office, shift, mixed, unclear)
   and how participants were selected (volunteered, assigned, unclear).
2. Which settings and groups in my question are not covered by any source?
3. What would a sceptical operations manager ask that none of these
   sources answers?
4. Give search queries for each gap. Do not invent sources.
```

**Sample output (shortened):**

```
1. Settings: 6 office, 1 mixed, 0 shift. Selection: 5 volunteered,
   2 unclear.
2. Not covered: shift-based physical work; staff who prefer overtime pay;
   customers; small sites with few staff to rotate.
3. "Who covers the sixth delivery day, and at what cost?"
   "Does a 10-hour shift raise injury risk in physical work?"
4. queries: "compressed work week warehouse shift study",
   "10 hour shifts fatigue injury physical work research",
   "four day week manufacturing trial results"
```

The advisor finds two sources on longer shifts in physical work (both raise fatigue concerns) and one
trial report from a manufacturing setting with mixed results. She also asks the site managers to run a
short staff survey, because the people affected had no voice in the source set.

### Outcome

- The briefing says: "Evidence is strong for office settings and thin for shift-based physical work.
  Participants in most trials volunteered."
- It recommends a voluntary pilot at one site, with injury and overtime data tracked, instead of a
  company-wide change.
- The staff survey adds a view no published source had: many workers valued overtime pay more than a
  shorter week.

**What this shows:** the first answer was not false. It was true for a different group of people. The
diversity check found that before leadership decided on it.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Loaded question | Every source agrees with the framing | Rewrite as "advantages and disadvantages" or "what happened, good and bad" |
| Counting copies as support | Five rows, one origin | Group by origin before counting |
| Treating the top results as the field | Only popular or vendor pages in the log | Run queries aimed at critics, users and independent tests |
| "Opposing" only from weak sources | The against side is one anonymous post | Look for the strongest opposing source, not the easiest |
| Asking the AI to supply the other side from memory | Plausible but unsourced counterarguments | Ask for search queries, then gather and verify |
| False balance | One fringe source given equal weight to many strong ones | Report the weight of evidence, not a 50/50 split |
| Forgetting the people affected | No source from users, staff or customers | Add "who is affected" to every diversity check |

---

## 📝 Exercises

### Exercise 1: Check your own source set

Take the evidence log from your Module 6 work. Run the strong prompt. Then do the grouping by origin
yourself for at least three rows.

**Expected outcome:** a diversity note with five lines (type, stance, affected people, region and time,
independence), and at least one gap named. If you found no gap, write down why you are sure.

### Exercise 2: Untilt three questions

Rewrite these so they do not assume the answer:

- "Why should we migrate to the new test framework?"
- "How bad is remote work for team culture?"
- "What makes electric cars cheaper to run?"

**Expected outcome:** for example, "What did teams like ours gain and lose when they migrated to the new
test framework, and what did it cost?" Each rewrite allows both a yes and a no.

### Exercise 3: Find the strongest opposing source

For one conclusion you have written, find the single strongest piece of evidence against it. Rate it with
the Module 5 checklist.

**Expected outcome:** one new log row with stance AGAINST and a credibility rating. Then one sentence:
does it change your conclusion, narrow it, or leave it standing? Any of the three is a valid result.

---

## ✅ Key Takeaways

- Selection bias enters through the question, the search ranking, the AI's answer and the source pack.
- Check the whole source set: type, stance, people affected, region and time, independence.
- Count copies of one origin as one source.
- Ask the AI for the strongest case against your draft and for queries to find it, not for invented
  sources.
- Fairness is not 50/50. Report the real weight of the evidence and name the gaps you could not fill.

---
**Next:** [Lesson 2: Copyright and Attribution](02-copyright-and-attribution.md)
