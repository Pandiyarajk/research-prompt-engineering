# Module 8: Ethics and Responsible Research

## Lesson 2: Copyright and Attribution

---

## 🎯 Lesson Overview

**Time Required:** 40 minutes
**Difficulty:** Intermediate
**Prerequisites:** Modules 1 to 6, Lesson 8.1

Research means using other people's words and ideas. This lesson shows how to tell quoting, paraphrasing
and copying apart, how to credit each source, and how to credit the help an AI gave you. It also shows how
to use the AI to check your own draft for text that is too close to a source.

> **This lesson is general guidance on good practice. It is not legal advice.** Copyright and fair use
> rules differ between countries and change over time, and this course does not describe any specific
> law. Your employer, client, publisher or school may have stricter rules. When in doubt, ask them or a
> qualified adviser.

---

## 📚 Quote, Paraphrase, Copy

There are three ways to use someone else's text. Two are normal research practice. One is not.

```
┌──────────────────────────────────────────────────────────────────────┐
│  THREE WAYS TO USE A SOURCE                                          │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  QUOTE       Their exact words, in quote marks, short, with a        │
│              citation.                                               │
│              "Affected versions: 3.0 through 3.9" (Project advisory) │
│                                                                      │
│  PARAPHRASE  Their idea in your own words and structure, with a      │
│              citation.                                               │
│              The advisory lists versions 3.0 to 3.9 as affected.     │
│              (Project advisory)                                      │
│                                                                      │
│  COPY        Their words (or a light reword of them) presented as    │
│              yours, or long passages reused without permission.     │
│              Not acceptable, with or without an AI in the loop.      │
│                                                                      │
│   Rule of thumb: exact words need quote marks; ideas need a          │
│   citation; both need the source named.                              │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

### Quoting

Quote when the exact words matter: a definition, a requirement, a figure, a claim you will challenge, or
a phrase that is famous in its own right. Keep quotes short, usually a sentence or two. A quote that runs
for paragraphs is no longer supporting your work; it is replacing it.

Your evidence log already has a **Quote** column (Module 4). That column is for checking. It does not
mean every quote belongs in your final answer.

### Paraphrasing

Paraphrase when the idea matters more than the wording. A real paraphrase changes the words **and** the
structure, and it still needs a citation, because the idea is still someone else's.

A "paraphrase" that swaps a few words for synonyms and keeps the sentence shape is called
**patchwriting**. It reads as copying. AI rewriting tools make patchwriting very easy, which is why this
lesson has a check for it.

### Copying

Copying is using someone else's text as if it were yours, or reusing large parts of a work without
permission even when you name it. Naming the source does not make a long copy acceptable. Putting the
text through an AI rewrite does not make it your own work either.

### Summaries made by an AI are not free of the source

When an AI summarises a source for you, the ideas still come from that source. Cite the source, not the
AI. If the summary repeats phrases from the source, treat those phrases as quotes.

---

## 🔑 Key Points: What to Credit and How

| You used | Credit it like this | Example |
|---|---|---|
| Exact words | Quote marks plus citation | "Retries are disabled by default" (Runner docs, accessed Dec-2026) |
| An idea or finding | Citation after the sentence | Short trials may overstate gains (Fictional Study, 2025). |
| A figure, chart or table | Caption with source; recreate rather than paste where you can | Figure 1: data from Fictional Survey 2025 |
| A source you found through another | Cite the one you read; say "as cited in" if you did not read the original | (Original Report, as cited in Tech News, 2026) |
| AI help with wording, structure or search | An AI help note (see below) | "An AI assistant suggested the outline and search queries." |
| AI output quoted as AI output | Quote it and label it as AI output, with the date | AI assistant output, Dec-2026, prompt in appendix |

### Citation basics

Your field or organisation may have a citation style. Use it. If there is none, a usable citation has:
author or organisation, title, where it was published, date, URL, and the date you accessed it. Your
evidence log already holds all of these.

### The AI help note

Readers deserve to know what the AI did (Lesson 3 goes further). For attribution, a short note is enough:

```
AI help: An AI assistant was used to suggest search queries, summarise
sources 3 to 7, and improve the wording of section 2. All sources were
read by the author; all quotes were checked against the original.
```

Do not list the AI as an author or as a source of facts. It is a tool you used, like a search engine or a
spell checker, and facts come from the sources it helped you find.

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak Prompt

```
Rewrite this article in different words so I can use it in my report.

[pastes a 1,500-word article]
```

**What goes wrong:**

- The request is to disguise a source, not to use it. The result is copying with extra steps.
- The output usually keeps the article's structure and order of ideas, which is patchwriting.
- No citation is asked for, so the source vanishes from the report.
- The AI may also add claims that were not in the article, now with no source at all.

### ✅ Strong Prompt

```
I am writing a report section on [topic]. Below is one source I want to use.

Do these steps:
1. List the 3 to 5 key points of the source in your own words, one line
   each, and mark which paragraph each comes from.
2. Pick at most 2 short passages (one sentence each) that are worth
   quoting exactly because the wording matters. Copy them exactly and
   say why each is worth quoting.
3. Do not write my report section. Do not add any point that is not in
   the source.

Source: [title, author or organisation, date, URL]
Text: [paste]
```

Then, after you write the section yourself:

```
Here is my draft section and the source it uses. Find any sentence in my
draft that is close to the source's wording or sentence structure without
quote marks. For each, show my sentence, the source sentence, and say
QUOTE (make it a marked quote), REWRITE (paraphrase properly) or OK.
Also list any idea in my draft that comes from the source but has no
citation.
```

**Why it works:**

- The AI helps you understand the source, then you write. The words in the report are yours.
- Quotes are short, exact and chosen for a reason.
- The second prompt checks your draft for patchwriting and missing citations.
- The source stays visible from start to finish.

---

## 🛠️ Worked Example 1 (technical): A test strategy page that borrows from public docs

**Context:** A QA engineer at the fictional "Fabrikam Software" writes an internal wiki page on how the
team uses an open-source contract-testing tool. She has read the tool's official docs, a well-known blog
post and an AI-generated summary of both.

### Step 1: Spot what came from where

Her first draft contains this paragraph:

```
Contract testing verifies that two services can communicate by checking
each against a shared contract, rather than by running them together. This
means that teams can deploy independently with confidence, as each side is
tested in isolation against the agreed contract.
```

She asks:

```
Here is a paragraph from my draft and the two sources I read. For each
sentence, tell me which source it is closest to, and whether the wording
is near-identical, a light reword, or clearly different. Quote the source
sentence next to mine.

My paragraph: [paste]
Source A (official docs, intro page): [paste]
Source B (blog post): [paste]
```

**Sample output (shortened):**

| My sentence | Closest source | Source sentence | Verdict |
|---|---|---|---|
| 1 | A | "Contract testing verifies that two services can communicate by checking each against a shared contract..." | Near-identical |
| 2 | B | "teams can deploy independently with confidence, since each side is tested in isolation" | Light reword |

### Step 2: Fix each sentence

Sentence 1 is a definition, and the docs' wording is precise. She keeps it as a quote:

```
The tool's documentation defines contract testing as checking "each
[service] against a shared contract, rather than by running them
together" (Tool docs, Introduction, accessed Dec-2026).
```

Sentence 2 is an idea, not a definition. She rewrites it from her own team's experience and cites the
blog for the general point:

```
For us the main gain is release timing: the payments and orders teams no
longer wait for a joint test environment before each deploy. Others report
the same benefit (Blog author, "Why contract tests", 2025).
```

### Step 3: Code samples and licences

The page also includes a 40-line configuration example from the docs. Code examples in documentation
often come under a licence that says how they may be reused. She does not guess what it allows. She
checks the licence named on the docs site, keeps a short excerpt with a link, and asks the team's usual
contact for open-source questions if she is unsure. That is the right person to decide, not the AI.

### Step 4: Credit the AI help

At the bottom of the page:

```
Sources: Tool documentation (Introduction, Configuration), accessed
Dec-2026; Blog author, "Why contract tests", 2025.
AI help: an AI assistant summarised both sources and checked this page
for wording too close to them. The examples and team practice are ours.
```

**What changed:** one copied definition became a cited quote, one patchwritten sentence became the
team's own point, and the reader can see where every idea came from.

---

## 🛠️ Worked Example 2 (general): A student essay on urban green spaces

**Context:** A student writes a 1,500-word essay on how city parks affect wellbeing. Their course allows
AI help for research and editing if it is declared. (This is the policy in this fictional example only.
Policies differ; Lesson 3 covers that.)

### Step 1: Build a quote budget

```
I have these 6 sources on green spaces and wellbeing (pasted below).
For each, give me the main finding in one line of your own words, and at
most one sentence worth quoting exactly, with the reason. Mark any finding
that is from a study the source only reports on, so I can find the
original.
```

The student ends up with four quotes in the whole essay, each one sentence. Everything else is their own
paraphrase, with citations.

### Step 2: Check for a source that is only "as cited in"

The AI marks that source 4, a magazine article, reports a study it does not link. The student either
finds and reads the original study, or cites it honestly:

```
(Original Study, 2023, as cited in Magazine, 2024)
```

### Step 3: Check the draft before submitting

The student runs the draft-check prompt from the strong version above. It flags two sentences that
follow a source's structure closely. The student rewrites both from their notes, without looking at the
source, then adds the citation.

### Step 4: Declare the AI help as the course asks

```
AI use: I used an AI assistant to summarise sources and to check my
draft for wording too close to the sources. The argument, structure and
final wording are mine.
```

**Outcome:** the essay is the student's work, every borrowed idea is credited, and the AI use is
declared in the form the course asked for.

---

## 🌍 Real-World Scenario

**Role:** a marketing content writer at a fictional garden supplies retailer, "Woodgrove Garden Co".

**Context:** The writer must publish a blog post, "How to start composting at home", by Friday. She uses
an AI tool with web search to research it.

### The first try

```
Write a 900-word blog post on how to start composting at home. Use the
best sources online.
```

**What went wrong:** the post read well. Before publishing, an editor pasted two paragraphs into a search
engine. One paragraph matched a public gardening charity's guide almost word for word. Another listed
"the 30:1 carbon to nitrogen ratio" as a fact, with no source in the post at all, so the editor could not
tell where it came from or whether it was stated correctly. The post also had no credit for any source
and no note on AI use, which the company's content guide required.

### The fix: research first, write second, check third

**Prompt 1: gather and attribute**

```
Find 4 to 6 reliable public sources on home composting (for example
public bodies, universities, gardening charities). For each, give:
title, organisation, date, URL, and 3 key points in your own words.
Mark any number or ratio with the exact sentence it comes from, in quote
marks. Do not write the blog post.
```

**Prompt 2: the writer drafts the post herself**, from the key points and her own composting experience.

**Prompt 3: check closeness and missing credit**

```
Here is my draft and the sources from Prompt 1. List any sentence close to
a source's wording without quote marks, and any fact or number without a
citation. Do not rewrite the post.
```

**Sample output (shortened):**

```
- Para 3, sentence 2 is close to Source 2, sentence 5. Suggest: QUOTE or
  REWRITE.
- Para 4: "aim for roughly 30 parts brown to 1 part green" has no
  citation. Source 1 states a carbon to nitrogen ratio, which is not the
  same as parts by volume. Check before publishing.
```

The second flag mattered. The writer had mixed up a chemical ratio with a volume ratio. She rewrote the
tip in plain terms and linked to the source that explained it.

### Outcome

- The post links to three public sources in a "Further reading" list, and quotes one short safety tip
  with credit.
- A one-line note says an AI assistant helped with research and checking.
- The editor's search finds no matching paragraphs.

**What this shows:** asking an AI to write from "the best sources online" mixes the sources into
unattributed text. Separating research, writing and checking kept the credit visible and caught a
factual slip along the way.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| AI rewrite as a disguise | Draft keeps the source's structure and order | Take notes, close the source, write; then run the closeness check |
| Citing the AI as the source of a fact | "Source: AI assistant" next to a figure | Cite the document the fact comes from; note AI help separately |
| Long quotes | Half a page in quote marks | Quote one or two sentences; paraphrase the rest |
| Citing what you did not read | A study cited from a news story's summary | Read the original, or write "as cited in" |
| Pasting figures and code without checking reuse terms | Images or long code blocks copied in | Link, recreate, or keep a short excerpt; check the terms or ask |
| Assuming "public" means free to reuse | Copying a whole public web page | Publicly visible is not the same as free to copy |
| Treating this lesson as legal advice | Decisions on edge cases made from a course | Ask your organisation, publisher or a qualified adviser |

---

## 📝 Exercises

### Exercise 1: Sort the sentences

Take one page of your own past writing that used sources. Label each sentence QUOTE, PARAPHRASE, OWN or
UNCLEAR.

**Expected outcome:** every QUOTE has quote marks and a citation, every PARAPHRASE has a citation, and
each UNCLEAR sentence is either rewritten or credited.

### Exercise 2: Run the closeness check

Run the draft-check prompt on a draft of at least 500 words with at least three sources.

**Expected outcome:** a list of flagged sentences with a decision for each (QUOTE, REWRITE or OK), and
at least one missing citation found or a note that there were none. Then check two flags yourself
against the source: was the AI right?

### Exercise 3: Write your AI help note

Write the AI help note for your latest piece of research, in two or three sentences.

**Expected outcome:** it says which steps the AI helped with, what you checked yourself, and whose words
and conclusions the final text contains. It does not list the AI as an author or a source.

---

## ✅ Key Takeaways

- Quote exact words briefly, in quote marks, with a citation. Paraphrase ideas in your own words and
  structure, also with a citation.
- An AI rewrite of someone else's text is not your work, and a citation does not make a long copy
  acceptable.
- Cite the source a fact came from, not the AI that found it. Credit AI help in a separate note.
- Use the AI to check your draft for wording that is too close and for missing citations.
- This is general guidance, not legal advice. Follow your organisation's, publisher's or school's
  rules, and ask them when unsure.

---
**Next:** [Lesson 3: Honest Disclosure and Accountability](03-honest-disclosure-and-accountability.md)
