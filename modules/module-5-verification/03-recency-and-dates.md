# Module 5: Verification

## Lesson 3: Recency and Dates

---

## 🎯 Lesson Overview

**Time Required:** 40 minutes
**Difficulty:** Intermediate
**Prerequisites:** Modules 1 to 4, Module 5 Lessons 1 and 2

Many facts are true only for a time or a version: a price, a default setting, a law, a "latest release".
AI models add a special risk because their built-in knowledge stops at a training cutoff. This lesson
shows how to spot time-sensitive facts, check their dates, write "as of" statements, and handle facts that
change from version to version.

---

## 📚 Why Dates Matter More With AI

An AI model learns from text up to a **training cutoff**. After that date it knows nothing new unless a
tool gives it fresh text (web search, files, a source pack). The model does not always know where its
knowledge stops, and it rarely says "this may be out of date" unless asked.

```
┌──────────────────────────────────────────────────────────────────────┐
│  THREE CLOCKS IN EVERY FINDING                                       │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ┌──────────────┐   ┌──────────────┐   ┌──────────────┐              │
│  │ FACT DATE    │   │ PUBLICATION  │   │ ACCESS DATE  │              │
│  │ When was it  │   │ DATE         │   │ When did you │              │
│  │ true?        │   │ When was it  │   │ read it?     │              │
│  │              │   │ written or   │   │              │              │
│  │ "as of"      │   │ updated?     │   │ Evidence log │              │
│  └──────────────┘   └──────────────┘   └──────────────┘              │
│                                                                      │
│  Plus a fourth for AI answers with no source:                        │
│  ┌──────────────────────────────────────────────────┐                │
│  │ TRAINING CUTOFF  The fact is "as of" some date    │                │
│  │ before the cutoff, and you do not know which.     │                │
│  └──────────────────────────────────────────────────┘                │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

The evidence log from Module 4 already has **publication date** and **access date**. This lesson adds the
**fact date**, written as an "as of" statement.

### Stale training data: what it looks like

| Symptom | Example |
|---|---|
| "Latest version" that is not the latest | The AI names a version two releases old |
| Old defaults or limits | A setting described as it worked before a change |
| Past deadlines stated as future | "The rule takes effect next year" when it already has |
| Missing new options | A newer, better approach is never mentioned |
| Old prices or plans | A plan that was renamed or retired |

None of these look wrong. They read like normal confident answers.

---

## 🔑 Time-Sensitive Fact Types

Some facts barely change. Others go stale in weeks. Rate each claim:

| Freshness class | Changes | Examples | Check rule |
|---|---|---|---|
| **Stable** | Rarely or never | Definitions, physical constants, historic events | Publication date is enough |
| **Slow** | Over years | Laws, standards, best practice, research consensus | Source within about 2 years, or confirm still current |
| **Fast** | Over months | Prices, product features, version numbers, defaults, rankings | Source must be recent; confirm on the official page |
| **Live** | Over days | Status, availability, news, "who leads X" | Check at the time of use; always "as of" |

### The "as of" statement

Every Slow, Fast or Live fact in your answer gets an "as of" stamp:

```
As of <date or version>, <fact> (source: <name>, accessed <date>).
```

Examples:

- "As of version 2.3 (released Sep-2026), the default timeout is none."
- "As of the housing authority page updated Mar-2026, tenant notice is one rental period."
- "As of Dec-2026, the official site lists three plans."

### Versioned facts

Software facts belong to a version, not to a date. "The default is X" is incomplete. "In v2.0 and later,
the default is X; before v2.0 it was Y" is complete. Record the version in the "as of" column.

---

## 🔑 The Recency Columns

| Column | Values | Example |
|---|---|---|
| **Freshness class** | Stable / Slow / Fast / Live | Fast |
| **As of** | Date or version the fact was true | "v2.3, Sep-2026" |
| **Freshness status** | Current / Probably current / Possibly stale / Stale | Current |

Freshness status rules:

| Status | Use when |
|---|---|
| **Current** | A primary source confirms it, checked recently enough for its class |
| **Probably current** | Recent secondary source, no sign of change |
| **Possibly stale** | Source is old for its class, or no date shown, or AI memory only |
| **Stale** | A newer source shows the fact changed |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak Prompt

```
What's the latest version of this tool and what are its new features?
```

**What goes wrong:**

- Without a search tool, the AI answers from training data. "Latest" means "latest it saw".
- It gives no date, so you cannot tell how old the answer is.
- Features from several versions get mixed together.
- It will not warn you unless you ask.

### ✅ Strong Prompt

```
Today's date is <date>. Your training data may be older than this.

For each claim in the evidence log below:
1. Classify freshness: Stable, Slow, Fast or Live.
   (Stable: definitions, history. Slow: laws, standards, best practice.
   Fast: versions, prices, defaults, features. Live: status, news.)
2. Find the fact date: when was the claim true? Use the date or version
   stated in the source. If the source gives no date, write "not shown".
3. Compare with the publication date and today's date. Give a status:
   Current / Probably current / Possibly stale / Stale.
4. For Fast and Live claims, say what official page would confirm it today.
5. For versioned facts, state which versions the claim applies to.

Rules:
- If a claim comes from your own knowledge and not a source, mark it
  "AI memory, as of unknown" and status "Possibly stale".
- Do not update a fact from memory. If you think it changed, say
  "may have changed" and name the source to check.

Output: Row | Class | As of | Pub. date | Status | Check here | Note

Evidence log:
[paste rows with claim, quote, source, URL, publication date, access date]
```

**Why it works:**

- Giving today's date lets the model reason about age. Without it, the model may assume it is still at
  its cutoff.
- It separates fact date from publication date (a 2026 article can describe a 2022 rule).
- It forbids "updating" from memory, which only swaps one stale fact for another.
- It sends you to the official page for the facts that change fast.

---

## 🛠️ Worked Example 1 (technical): Which language runtime version should our CI use?

**Scoped question:** "For our CI pipeline, which version of the (fictional) Lumen runtime should we pin:
the newest, or the long-term support (LTS) one? We need at least 12 months of security fixes."

Evidence log rows (fictional, illustrative URLs):

| # | Claim | Source | Pub. date |
|---|---|---|---|
| 1 | The current LTS is Lumen 18 | Tutorial blog | Feb-2025 |
| 2 | Lumen 20 is LTS, supported until Apr-2028 | Official release schedule page | Updated Nov-2026 |
| 3 | Lumen 18 reaches end of life in Apr-2026 | Official release schedule page | Updated Nov-2026 |
| 4 | "Always use the latest Lumen version in CI" | Answer from the AI, no source | n/a |
| 5 | Lumen 21 is the current release | Project news page | Oct-2026 |

### Step 1: Run the recency prompt (today: Dec-18-2026)

**Sample output:**

| # | Class | As of | Pub. date | Status | Check here | Note |
|---|---|---|---|---|---|---|
| 1 | Fast | Feb-2025 | Feb-2025 | Stale | Official schedule | Row 2 shows a newer LTS |
| 2 | Fast | Nov-2026 | Nov-2026 | Current | Official schedule | Primary source |
| 3 | Fast | Nov-2026 | Nov-2026 | Current | Official schedule | Date is in the past: v18 is already end of life |
| 4 | Slow | AI memory, unknown | n/a | Possibly stale | Project's own guidance | Advice, not a fact; no source |
| 5 | Fast | Oct-2026 | Oct-2026 | Probably current | Official schedule | Check for a newer release |

### Step 2: Watch for past deadlines

Row 3 is a classic stale-data trap. In Feb-2025, "end of life in Apr-2026" is future news. In Dec-2026
it means "already unsupported". Ask:

```
List every date in the log that is in the past relative to today
(Dec-18-2026) but is written as a future event. Rewrite each in past tense.
```

**Sample output:**

```
Row 3: "Lumen 18 reaches end of life in Apr-2026" ->
"Lumen 18 reached end of life in Apr-2026 and no longer gets security fixes."
```

### Step 3: Confirm the fast facts at the source

Open the official release schedule yourself. Check two things: the LTS line for Lumen 20 and its end
date, and whether a newer release than 21 exists. Write your access date.

### Step 4: Write the "as of" answer

```
As of the official release schedule (accessed Dec-18-2026), Lumen 20 is the
LTS line with support until Apr-2028. Lumen 21 is newer but not LTS. Lumen 18
reached end of life in Apr-2026. Pin CI to Lumen 20; re-check the schedule
when Lumen 22 is announced.
```

Note the last sentence: a Fast fact gets a **re-check trigger**, so the reader knows when the answer
expires.

---

## 🛠️ Worked Example 2 (general): Rules for carry-on liquids on a flight

**Scoped question:** "For a trip next month from the fictional Port Ellis airport, what are the current
rules for liquids in hand luggage?"

Evidence log rows (fictional):

| # | Claim | Source | Pub. date |
|---|---|---|---|
| 1 | Liquids must be in containers of 100 ml or less, in one clear bag | Travel blog | 2022 |
| 2 | New scanners at Port Ellis allow larger containers | Local news | Jun-2025 |
| 3 | The larger-container rule was paused at all airports in the region | Regional aviation authority | Aug-2026 |
| 4 | Port Ellis security page: 100 ml limit applies | Airport website | Updated Nov-2026 |

### Step 1: Classify and date

| # | Class | As of | Status | Note |
|---|---|---|---|---|
| 1 | Slow (usually) | 2022 | Possibly stale | Old; a change happened since |
| 2 | Fast | Jun-2025 | Stale | Overtaken by row 3 |
| 3 | Fast | Aug-2026 | Current | Authority, primary |
| 4 | Fast | Nov-2026 | Current | Airport's own page, most recent |

### Step 2: Notice the round trip

The rule changed and then changed back. Row 1 is "correct" today, but for the wrong reason: it predates
both changes. Ask:

```
Build a short timeline of this rule from the sources, oldest first, with
the date of each change and the source for it.
```

**Sample output:**

```
2022: 100 ml limit in one clear bag (row 1)
Jun-2025: Port Ellis allows larger containers with new scanners (row 2)
Aug-2026: Regional authority pauses the larger-container rule (row 3)
Nov-2026: Port Ellis page confirms the 100 ml limit applies (row 4)
```

### Step 3: Write it with a re-check

```
As of the Port Ellis security page (updated Nov-2026, accessed Dec-18-2026),
liquids in hand luggage must be 100 ml or less per container, in one clear
bag. This rule changed twice in 2025 and 2026, so check the airport page
again in the week before you fly.
```

**What you learned:** a timeline makes changes visible. Without it, row 1 would have been cited as the
answer and the reader would not know the rule is unsettled.

---

## 🌍 Real-World Scenario

**Role:** a parent booking a family trip abroad and choosing travel insurance.

**Context:** The family flies in four months. The parent asks an AI with web search about two things:
the entry rules for the destination (a fictional country, "Veldoria") and what a fictional insurer,
"Fabrikam Travel Cover", pays for a cancelled trip. Both are facts that change. All rules, prices and
amounts below are illustrative.

### The first try

```
What do I need to enter Veldoria, and does Fabrikam Travel Cover pay out if
we cancel because a child gets sick?
```

**Sample output (shortened):**

```
Visitors from your country can enter Veldoria without a visa for up to 90
days. Your passport must be valid for the length of your stay.
Fabrikam Travel Cover's standard plan reimburses cancellation up to 5,000
per trip, including illness of a family member.
```

**What went wrong:** nothing in the answer has a date. When the parent asks "where is each fact from,
and when was it published?", the entry rule comes from a travel blog post written three years ago. The
Veldoria foreign ministry page, updated this year, now requires an online travel authorisation before
departure and a passport valid six months beyond arrival. The insurance figure came from a comparison
site with an old version of the policy wording.

### The fix: ask for dates on every fact

```
Today is <today's date>. We travel on <travel date>.
For each fact below, give: the fact, the source, the URL, the
publication or "last updated" date shown on the page, and whether the
source is the official body (government or the insurer itself) or a
third party.
Facts:
  F1. Visa or travel authorisation rules for our citizenship
  F2. Passport validity rule
  F3. Cancellation cover limit on the insurer's standard plan
  F4. Whether illness of a family member is covered
Rules:
  - Prefer the official page. If you only found a third-party page, say
    "official page not found".
  - If no date is shown, write "no date".
  - Flag anything older than 12 months as STALE.
  - Flag any rule that the official page says will change before our
    travel date as CHANGING.
```

**Sample output (shortened):**

| Fact | Value | Source | Date | Official? | Flag |
|---|---|---|---|---|---|
| F1 | Online travel authorisation required | Veldoria foreign ministry | Updated this year | Yes | CHANGING (fee rises next month) |
| F2 | Valid 6 months beyond arrival | Veldoria foreign ministry | Updated this year | Yes | |
| F3 | Up to 3,000 per person | Insurer's policy wording PDF | Version dated last quarter | Yes | |
| F4 | Covered if a doctor certifies it | Insurer's policy wording PDF | Same | Yes | |
| (old) F1 | No visa needed | Travel blog | 3 years old | No | STALE |

### The human check

The parent opens both official pages. One child's passport expires five months after arrival, which
fails F2. Without the dated check, they would have learned this at the airport.

### Outcome

- Passport renewal booked the same week; travel authorisation applied for before the fee change.
- Insurance chosen from the current policy wording (per person, not per trip) and the PDF saved with
  its version date.
- A calendar reminder set for two weeks before departure: "re-check F1 and F2 on the official page".

**What this shows:** for rules and prices, the date is part of the fact. A stale answer can be
fluent, specific and wrong.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Not telling the AI today's date | "Upcoming" events that already happened | Put today's date at the top of the prompt |
| Trusting "latest" from memory | An old version called the newest | Check Fast facts on the official page |
| Mixing fact date and publication date | A new article repeats an old rule | Record "as of" separately |
| Versionless software facts | "The default is X" with no version | Always write the version range |
| Updating from AI memory | One stale fact replaced by another | Forbid it; name the source to check |
| No re-check trigger | Answer silently expires | Add "re-check when..." to Fast facts |
| Treating no date as recent | Undated page assumed current | "Not shown" means Possibly stale |

---

## 📝 Exercises

### Exercise 1: Classify your log

Add Freshness class, As of and Freshness status to ten rows of your evidence log, using the strong prompt.

**Expected outcome:** at least one row moves to Possibly stale or Stale. Note which official page would
confirm it.

### Exercise 2: The memory test

Ask an AI without web search: "What is the latest version of <a fast-moving open-source tool you use>?"
Then check the project's own release page.

**Expected outcome:** a short note with the AI's answer, the real current version and the gap. This shows
the training cutoff in practice.

### Exercise 3: Write three "as of" statements

Pick one Fast, one Slow and one Live fact from your research. Write each as an "as of" statement with a
source, access date and, for the Fast one, a re-check trigger.

**Expected outcome:** three sentences a reader could verify and know when to re-check.

---

## ✅ Key Takeaways

- Every finding has a fact date, a publication date and an access date. AI memory adds an unknown one.
- Tell the AI today's date and forbid it from "updating" facts from memory.
- Classify facts as Stable, Slow, Fast or Live, and check Fast and Live facts on the official page.
- Software facts belong to versions. Write the version range.
- Watch for past deadlines written as future events.
- Write Fast facts as "as of" statements with a re-check trigger.

---
**Next:** [Lesson 4: Hallucination and Citation Checks](04-hallucination-and-citation-checks.md)
