# Module 3: Research Planning

## Lesson 3: Source Strategy: Primary vs Secondary

---

## 🎯 Lesson Overview

**Time Required:** 40 minutes
**Difficulty:** Intermediate
**Prerequisites:** Module 1, Module 2, Lessons 3.1 and 3.2

Every sub-question in your research plan has a "Source types" column. This lesson explains how
to fill it. You learn the difference between primary and secondary sources, when each is the
right choice, and how to prompt the AI so it prefers sources that can actually answer the
question.

---

## 📚 Primary and Secondary Sources

A **primary source** is the origin of a fact: the thing itself, or the first record of it. A
**secondary source** reports on, explains or summarises primary sources.

```
┌──────────────────────────────────────────────────────────────────────┐
│  HOW FAR IS THIS SOURCE FROM THE FACT?                               │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│   THE FACT                                                           │
│      │                                                               │
│      ▼                                                               │
│   PRIMARY      official docs, specs, release notes, laws, datasets,  │
│                the study itself, source code, your own test run,     │
│                a company's filing, a first-hand interview            │
│      │                                                               │
│      ▼                                                               │
│   SECONDARY    news reports, review articles, blog explainers,       │
│                textbooks, comparison sites, forum summaries          │
│      │                                                               │
│      ▼                                                               │
│   TERTIARY     encyclopedias, listicles, AI answers without citations│
│                                                                      │
│   Each step down: easier to read, more chance of drift or error      │
└──────────────────────────────────────────────────────────────────────┘
```

An AI answer with no citation sits at the bottom of this ladder. It may be right, but it is
not evidence. The research chain uses AI to find, read and organise sources, not to replace
them.

### Primary is not always better

Primary sources are closest to the fact, but they have limits:

| Primary sources are good at | Primary sources are weak at |
|-----------------------------|-----------------------------|
| Exact values, versions, dates, rules | Context: what the number means in practice |
| What an organisation officially states | Comparison across many organisations |
| Raw data you can recompute | Plain-language explanation |
| Being the final word on "what does X say" | Being neutral about the organisation's own product |

Secondary sources are good for orientation, comparison and finding the primary sources in the
first place. A good review article is often the best map to the studies it cites.

### Matching sources to sub-questions

The kind of sub-question tells you the kind of source:

| Sub-question asks | Best source type | Example |
|-------------------|------------------|---------|
| What does X officially say or do? | Primary: official docs, the rule itself | "What timeout does this API document?" |
| What is the exact number? | Primary: dataset, filing, measurement | "What was the published error rate?" |
| What happened when? | Primary: changelog, announcement, record | "When was version 3 released?" |
| How do experts interpret X? | Secondary: review, expert analysis | "What do practitioners see as the trade-offs?" |
| How do many options compare? | Secondary to find, primary to confirm | "Which runners support parallel tests?" |
| What is it like in practice? | Secondary: user reports, surveys (with care) | "What do users report about setup time?" |

### Independence

A source strategy also asks: are my sources independent? Five news articles that all quote the
same press release are one source, not five. In the plan, note when a secondary source is
likely to depend on a single primary one. Module 5 uses this for cross-checking.

---

## 🔑 Key Points

| Idea | In one line |
|------|-------------|
| Primary source | The origin or first record of a fact |
| Secondary source | Reports on, explains or compares primary sources |
| Match type to question | Facts and rules need primary; interpretation and comparison can use secondary |
| Secondary as a map | Use secondary sources to find the primary ones they cite |
| Independence | Several reports of one press release count as one source |
| AI output is not a source | It points to sources; the source is what you log |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### Weak

```
Find sources on how long laptop batteries last.
```

**What goes wrong:**

- No sub-question, so no way to say which source type fits.
- The AI returns a mix of retailer pages, blog posts and forum threads with equal weight.
- No distinction between the maker's rated figure (primary, but promotional) and independent
  measurement.

### Strong

```
For each sub-question in this plan, fill the "Source types" column.

Sub-questions:
1. What battery life does the manufacturer state for laptop model <X>,
   and under what test conditions?
2. What battery life did independent reviewers measure, and with which
   test method?
3. How much does battery capacity usually drop after 2 years of use?

For each sub-question give:
- Primary sources that could answer it (kind, not brand)
- Secondary sources that could help find or explain it
- Which of the two should be the deciding evidence, and why
- One independence risk (sources that may all copy one origin)
```

**Why it works:**

- The source choice is made per sub-question, not for the topic as a whole.
- It separates the maker's stated figure (primary for "what they claim", not for "what is
  true") from independent measurement.
- Asking for the deciding evidence forces a judgement the AI would otherwise skip.
- The independence check prepares Module 5's cross-check.

---

## 🛠️ Worked Example 1 (technical): Does This Browser Support a Web Feature?

**Situation.** A front-end tester at a fictional retailer, Contoso Outdoor, must decide whether
a new web platform feature can be used without a fallback for their supported browsers. The
designers want the CSS `:has()` selector to highlight a product card when its checkbox is
ticked, which removes about 40 lines of script (illustrative figure).

### Step 1: Map sub-questions to sources

```
Scoped question: "Can we use the CSS :has() selector without a fallback,
given that we support the current and previous major version of the
four most-used desktop browsers?"

Sub-questions:
1. What does the specification define for :has(), and what is its
   status?
2. Which browser versions ship it, enabled by default?
3. Are there known bugs that affect our use case?
4. How do other teams handle it in production?

For each, list primary and secondary sources by kind, say which is
deciding, and give one independence risk. Table format.
```

### Step 2: Sample output (illustrative)

```
| # | Primary sources                         | Secondary sources                    | Deciding            | Independence risk                            |
|---|-----------------------------------------|--------------------------------------|---------------------|----------------------------------------------|
| 1 | The specification text and its status   | Explainer articles                   | Primary             | Explainers may describe an older draft       |
| 2 | Each browser's release notes; own test  | Compatibility tables, blog posts     | Primary + own test  | Compatibility tables may lag behind releases |
| 3 | Browser bug trackers (public issues)    | Developer forum threads              | Primary             | Forum threads often cite one bug report      |
| 4 | (none public)                           | Engineering blogs, conference talks  | Secondary           | Blogs show success stories, not failures     |
```

### Step 3: Act on the strategy

- For sub-question 2, the tester adds a primary source of their own: a one-page test that uses
  the feature, run in each supported browser version. Own measurement beats any table.
- For sub-question 4, only secondary sources exist. The plan marks the expected confidence as
  Medium at best, which is honest and useful for the final memo.

### Step 4: Prompt for source discipline during gathering

```
When you search for sub-question 2, prefer each browser's own release
notes. You may use compatibility tables to find candidate versions, but
every version claim in your output must cite a release note or say
"not confirmed in a primary source".
```

**What the strategy did.** It turned "check a compatibility table" into "use the table as a
map, confirm in release notes and own test". The final answer can say exactly which version
claims are confirmed.

---

## 🛠️ Worked Example 2 (general): Is This Health Headline True?

**Situation.** A parent reads a headline: "Study finds screen time halves children's sleep."
They want to know what the study actually found before changing house rules.

### Step 1: Map sources

```
I read a news article with the headline "Study finds screen time halves
children's sleep". Help me plan sources.

Sub-questions:
1. What study is the article about (authors, journal, year)?
2. What did the study measure, in whom, and what did it find?
3. Do other independent studies agree?
4. What do official public health guidelines say?

For each: primary sources, secondary sources, which is deciding, and
one independence risk.
```

### Step 2: Sample output (shortened, illustrative)

```
1. Primary: the study itself (journal page, abstract, full text).
   Secondary: the news article (used only to find the study).
   Deciding: primary.
   Risk: several outlets may rewrite one press release.

2. Primary: the study's methods and results sections.
   Deciding: primary. Note sample size, age range, how sleep was
   measured (self-report vs device), and whether "halves" appears.

3. Primary: other studies; Secondary: systematic reviews that pool
   studies. Deciding: a recent systematic review if one exists.
   Risk: reviews may include the same original study.

4. Primary: published guidance from a national public health body.
   Deciding: primary.
```

### Step 3: What the parent finds

The study exists. Its sample is small, it measured self-reported sleep, and the word "halves"
appears nowhere in it. The press release used a stronger phrase than the paper. The national
guidance gives a recommendation on screens before bed that is more modest than the headline.

The parent now has a primary basis for a decision, and a clear record of where the headline
drifted from the source. (The specific details here are illustrative; the pattern is common.)

---

## 🔄 Source Strategy Prompt Template

```
For each sub-question in my research plan:
1. Classify what it asks: official fact, exact number, event/date,
   interpretation, comparison, lived experience.
2. List primary sources by kind that can answer it.
3. List secondary sources by kind that can help find or explain them.
4. Name the deciding source type and why.
5. Name one independence risk.
6. If no primary source is likely to exist, say so and state the best
   confidence we can expect.
Return the plan table with the "Source types" column filled.
Describe sources by kind, never by brand.
```

---

## 🌍 Real-World Scenario

**Role:** personal decision (comparing home contents insurance)
**People:** a renter, Sam (fictional), moving into a flat with a laptop, a bike and a camera

### Context

Sam has two quotes for contents insurance from fictional insurers, Fourth Coffee Insurance and
Alpine Ski House Cover. The prices are close. Sam's real question is: "Which policy actually
pays out if my bike is stolen from the shared hallway, or my laptop is damaged at a café?"
Figures in this scenario are illustrative.

### First try

```
Compare Fourth Coffee Insurance and Alpine Ski House Cover contents
insurance. Which is better for a renter?
```

**What went wrong.** The AI built its answer from a comparison website and customer review
scores. It said both "cover theft" and that one had "better customer service". It did not look
at the policy wording at all. Comparison tables summarise the headline cover, and theft from a
shared hallway or damage away from home is exactly where policies differ. Review scores are
secondary sources about service, not about what is covered.

### The fix: a source strategy

```
Scoped question: "For a renter with a laptop, a bike and a camera,
which of these two contents policies pays out for (a) theft of a bike
from a shared hallway, (b) accidental damage to a laptop away from
home, and what excess and limits apply?"

For each sub-question, list primary and secondary sources by kind, say
which is deciding, and give one independence risk. If no primary
source is likely, say so. Table format.
```

Sample output (illustrative):

```
| # | Sub-question                    | Primary                                 | Secondary                       | Deciding | Independence risk                         |
|---|---------------------------------|-----------------------------------------|---------------------------------|----------|-------------------------------------------|
| 1 | Bike theft from shared hallway? | Policy wording: theft, exclusions       | Comparison tables, reviews      | Primary  | Tables copy the insurer's summary         |
| 2 | Laptop damage away from home?   | Policy wording: "away from home" add-on | Insurer FAQ pages, blog posts   | Primary  | FAQ is marketing, may omit conditions     |
| 3 | Excess and item limits?         | Policy schedule and key facts document  | Quote summary email             | Primary  | Quote may show defaults, not my options   |
| 4 | How are claims handled?         | Regulator or ombudsman complaint data   | Customer reviews                | Mixed    | Reviews skew to angry or delighted people |
```

### What Sam found

Reading the policy wording (primary) changed the picture. One policy excluded theft from
"communal areas" unless there was forced entry. The other covered it, but only with the bike
locked to a fixed object, and only up to a set limit per bicycle. Laptop damage away from home
was an optional add-on in both, with different single-item limits. None of this appeared in the
comparison table Sam had first looked at.

For sub-question 4, Sam accepted that the best available evidence was mixed. The plan labelled
the expected confidence Medium, which stopped Sam from treating review scores as proof.

### The prompt Sam used while gathering

```
Answer sub-questions 1 to 3 only from the policy wording, key facts
document and schedule I paste below. For every claim, give the section
and page. If the wording does not cover the case, write "not stated in
the policy" instead of guessing. Do not use comparison sites or
reviews for these three.
```

### Outcome

Sam chose the slightly more expensive policy, added the away-from-home cover, and bought a
better lock so the bike condition was met. Every reason fits in a short note with page
references, which Sam saved in case of a claim.

**Lesson for you.** For "what is covered" questions, the contract is the only deciding source.
Everything else is a map to it. (This is research method, not financial advice.)

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---------|---------|-----|
| Treating the AI's answer as a source | Claims with no URL or document behind them | Log only claims tied to a real source (Module 4) |
| Citing the news story, not the study | Numbers drift from the original | Use secondary sources to find primary ones, then cite the primary |
| Treating a vendor's own page as neutral | Product claims accepted as fact | It is primary for "what they claim", not for "how it performs" |
| Counting copies as confirmations | "Five sources agree" that all quote one release | Trace each back to its origin; count origins |
| Primary only, no context | Correct numbers, wrong interpretation | Add a secondary source for meaning and comparison |
| No plan for missing primaries | Overconfident conclusion | Mark expected confidence lower when only secondary sources exist |

---

## 📝 Exercises

### Exercise 1: Classify sources

Classify each as primary or secondary for the sub-question "What changed in version 5 of an
open source library?":

1. The project's changelog
2. A tutorial titled "What's new in version 5"
3. The diff between version 4 and 5 in the project's repository
4. A forum thread where users discuss upgrade problems
5. The project's migration guide

**Expected outcome:** 1, 3 and 5 are primary (the project's own records). 2 is secondary. 4 is
primary for "what problems users hit" but secondary for "what changed". The point: the
classification depends on the sub-question.

### Exercise 2: Fill the column

Use the template prompt on your own plan from Lesson 3.1.

**Expected outcome:** every row has a deciding source type, and at least one row is marked
"no primary source likely, expected confidence Medium or Low".

### Exercise 3: Trace a claim

Pick a news story that cites a study or report. Find the primary source and compare one key
number or phrase.

**Expected outcome:** a short note: the claim as reported, the claim in the original, and
whether they match.

---

## ✅ Key Takeaways

- Primary sources are the origin of a fact; secondary sources report on them.
- Choose the source type per sub-question: facts and rules need primary sources,
  interpretation and comparison can rely on secondary ones.
- Use secondary sources as a map to primary ones, then cite the primary.
- Check independence: many reports of one origin count once.
- AI output is a pointer to sources, never the source itself.

---
**Next:** [Module 4: Gathering](../module-4-gathering/README.md)
