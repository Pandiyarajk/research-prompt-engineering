# Module 1: Foundations

## Lesson 2: Tool Types by Capability

---

## 🎯 Lesson Overview

**Time Required:** 40 minutes
**Difficulty:** Beginner
**Prerequisites:** Lesson 1.01

AI tools change names, prices and features every few months. Their capabilities change much more slowly. This lesson teaches you to describe any tool by four capabilities: web search, file reading, context length and citations. Once you know what a tool can do, you know which steps of the research chain it can handle and where you must step in.

---

## 📚 The Four Capabilities

Before you start a research chain, ask four questions about the tool in front of you.

```
┌──────────────────────────────────────────────────────────────────┐
│  FOUR QUESTIONS TO ASK ABOUT ANY AI TOOL                         │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1. SEARCH       Can it look things up on the live web?          │
│                  No  -> answers come from training data only     │
│                  Yes -> answers can include recent pages         │
│                                                                  │
│  2. FILES        Can it read documents I give it?                │
│                  (PDF, spreadsheet, text, web page I paste)      │
│                                                                  │
│  3. CONTEXT      How much text can it hold in one conversation?  │
│                  Short -> must split long documents              │
│                  Long  -> can compare several documents at once  │
│                                                                  │
│  4. CITATIONS    Does it show where each claim came from?        │
│                  None / links at the end / inline per claim      │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### 1. Web Search (or Not)

A model **without search** answers from what it learned during training. Training stops at a cutoff date. Anything after that date is unknown to it, and it may not say so. It can still be very useful for explaining concepts, drafting sub-questions and planning, because those steps do not need fresh facts.

A model **with search** sends queries to a search engine, reads some results and writes an answer. This helps with recent facts, but brings new risks:

- It may read only the first few results, which are not always the best sources.
- It may mix search results with its own memory without telling you which is which.
- The pages it reads may be wrong, outdated or written to sell something.

**Rule of thumb:** search makes recent facts possible, not guaranteed. You still verify (Module 5).

### 2. File Reading

Many tools let you upload or paste documents. This lets you build a **source pack**: a fixed set of excerpts you give the AI instead of live search. A source pack is powerful because:

- You choose the sources, so you control quality.
- The AI can be told to answer only from the pack.
- Anyone can repeat the research with the same pack and get comparable results.

Watch for limits: some tools read only the text layer of a PDF and miss tables or scanned pages. Some read only the first part of a long file. Always test with a question whose answer you know is near the end of the document.

### 3. Context Length

Context length is how much text the model can hold at once: your prompts, its answers and any documents. When a conversation grows beyond that limit, older content is dropped or compressed, often without warning.

Signs you have hit the limit:

- The AI forgets instructions you gave early on.
- It contradicts something it said ten messages ago.
- It "summarises" a document but misses the later sections.

Ways to work within the limit (taught fully in Module 4):

- Split long documents and extract from each part into an evidence log.
- Start a fresh conversation per chain step and paste only the handoff.
- Keep handoffs short and structured.

### 4. Citations

Tools show sources in three broad ways:

| Citation style | What you see | How much to trust it |
|---|---|---|
| None | Plain answer | Treat every fact as unverified |
| Links at the end | A list of pages | You cannot tell which claim came from which page |
| Inline per claim | A marker next to each sentence | Best, but still check that the page says what the claim says |

A citation is a pointer, not a proof. AI tools sometimes cite a real page that does not contain the claim, or produce a link that does not exist. Module 5 teaches you how to catch this.

### Matching Capabilities to Chain Steps

```
┌───────────────┬──────────┬──────────┬──────────┬──────────────┐
│ Chain step    │ Search?  │ Files?   │ Long ctx?│ Citations?   │
├───────────────┼──────────┼──────────┼──────────┼──────────────┤
│ Scope         │ no       │ no       │ no       │ no           │
│ Decompose     │ no       │ no       │ no       │ no           │
│ Plan          │ helpful  │ no       │ no       │ no           │
│ Gather        │ yes, or  │ yes, or  │ helpful  │ yes          │
│               │ ...      │ source   │          │              │
│               │          │ pack     │          │              │
│ Extract       │ no       │ yes      │ helpful  │ yes          │
│ Verify        │ yes      │ helpful  │ helpful  │ yes          │
│ Synthesise    │ no       │ helpful  │ helpful  │ keep them    │
│ Review        │ no       │ helpful  │ no       │ keep them    │
└───────────────┴──────────┴──────────┴──────────┴──────────────┘
```

The first two steps need only a good reasoning model. Gathering and verifying need either search or a source pack. This is why a basic chat tool without search can still do half of a research chain well.

---

## 🔑 Key Points

| Capability | Question to ask | If missing |
|---|---|---|
| Web search | Can it fetch live pages? | Use a source pack, or search yourself and paste excerpts |
| File reading | Can it read my PDFs and pages? | Paste text in parts |
| Context length | How much can it hold? | One chain step per conversation, short handoffs |
| Citations | Does it link each claim? | Ask for quote plus source per claim, then check |
| Training cutoff | When does its knowledge stop? | Ask it, then treat later facts as unknown |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak: assuming the tool knows current facts

```
What is the latest version of the Python language and what changed in it?
```

**What goes wrong:**

- A tool without search answers from its training data and may name an older version as "latest".
- A tool with search may pick a blog post instead of the official release notes.
- No date is attached, so you cannot tell how fresh the answer is.

### ✅ Strong: capability-aware prompt

```
Before answering, tell me:
(a) whether you can search the web in this conversation, and
(b) the date your training data ends, if you know it.

If you can search: find the latest stable Python release using only the
official python.org site. Give the version, the release date, and a direct
link to the release notes. Quote the line that states the version.

If you cannot search: say so, give the latest version you know of with the
words "as of my training data", and tell me exactly where I should check.
```

**Why it works:**

- It makes the tool state its own capabilities first.
- It names a primary source and asks for a quote, so the claim is checkable.
- It gives a safe path when search is not available instead of a silent guess.

---

## 🛠️ Worked Example 1 (technical): Reviewing a Library's Breaking Changes

**Situation:** A developer at the fictional Acme Clinic must upgrade an open-source library by one major version. The changelog is long. They want a list of breaking changes that affect their code.

**Step 1: Check capabilities**

```
Can you browse the web in this conversation? Can you read files I upload?
Answer yes or no for each.
```

Sample output:

```
Web browsing: no
File upload: yes
```

**Decision:** no search, so the developer builds a source pack. They download the official changelog and the migration guide and upload both.

**Step 2: Extract from the source pack only**

```
Use ONLY the two attached files: CHANGELOG.md and MIGRATION.md.
Do not use your own knowledge of this library.

List every breaking change between version 4.x and 5.0.
For each one give:
| # | Change | Exact quote | File | Section heading |

If a file looks cut off or you cannot read part of it, say so.
```

Sample output (abridged, illustrative):

```
| # | Change                         | Exact quote                          | File         | Section      |
|---|--------------------------------|--------------------------------------|--------------|--------------|
| 1 | Config loader renamed          | "loadConfig() is now readConfig()"   | MIGRATION.md | Renamed APIs |
| 2 | Node minimum raised            | "requires a newer runtime ..."       | CHANGELOG.md | 5.0.0        |
| 3 | Default timeout changed        | "default timeout is now 10s"         | CHANGELOG.md | 5.0.0        |

Note: CHANGELOG.md appears to end at 4.2.0 history; older entries were not
needed for this question.
```

**Step 3: Match against the code**

```
Here are the import lines and config calls from our project (pasted below).
For each breaking change in the table, say: affects us / does not / unsure,
and point to the line.
```

**What the capability check gave:** no guesses from old training data, every change backed by a quote from the official files, and a clear "unsure" category for the developer to look at by hand.

---

## 🛠️ Worked Example 2 (general): Checking a Public Holiday Rule

**Situation:** A small team manager wants to know whether a newly announced public holiday applies to part-time staff in their region this year.

**Step 1: Check capabilities**

```
Can you search the web right now? What date does your training data end?
```

Sample output:

```
I can search the web. My training data ends before the current year,
so I should search for anything announced recently.
```

**Step 2: Search with source rules**

```
Search for the official announcement of the new public holiday in
[region] for [year]. Use only government websites. For each source give:
- Title
- URL
- Publication date
- A direct quote about who is entitled to the day off

If you cannot find a government source, say "not found" instead of using
news sites.
```

Sample output (illustrative):

```
1. Title: Public holidays [year] - official notice
   URL: [government site]
   Published: [date]
   Quote: "The holiday applies to all employees, including part-time
   employees who would normally work on that day."
```

**Step 3: Confirm**

The manager opens the link, finds the quote on the page and checks the date. The rule is confirmed in one primary source. For a payroll decision they also cross-check a second official page (Module 5).

**What the capability check gave:** the tool admitted its training cutoff, so the manager forced a live search, limited it to official sources and got a quote they could verify in under a minute.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Assuming search is on | Old version numbers, old prices | Ask the tool what it can do first |
| Trusting "links at the end" | Claim not found on any linked page | Ask for a quote and source per claim |
| Uploading a huge file and asking for a summary | Later sections missing | Split the file, extract part by part |
| One endless conversation | Early instructions forgotten | New conversation per step, paste the handoff |
| Picking a tool by brand | Wrong tool for the step | Pick by the four capabilities |
| Treating a citation as proof | Fake or mismatched references | Open the link and find the quote |

---

## 📝 Exercises

### Exercise 1: Capability card

Pick any AI tool you can use. Fill in this card by testing, not by reading marketing pages.

```
Tool: ______
Web search: yes / no (how I tested: ______)
File reading: types tested ______, any limits seen ______
Context: did it remember an instruction from 20 messages ago? ______
Citations: none / end list / inline
Training cutoff it states: ______
```

**Expected outcome:** A filled card based on your own tests. For example, you test search by asking for something that happened this week and checking the date it gives.

### Exercise 2: Choose the setup

For each task, choose "search", "source pack" or "no external data", with one reason.

1. Draft sub-questions for a vague research topic.
2. Summarise the risks in a 60-page contract your team received.
3. Find this month's release date of a public software update.

**Expected outcome:** 1 no external data (reasoning only). 2 source pack (you hold the document; also check Lesson 1.03 before uploading anything confidential). 3 search, limited to the official site.

### Exercise 3: The far-end test

Upload or paste a long document. Ask a question whose answer is only in the last section.

**Expected outcome:** Either the tool answers correctly with a quote, or it fails. If it fails, you have found its practical context or reading limit and should split the document.

---

## ✅ Key Takeaways

- Describe tools by capability: search, file reading, context length, citations.
- A tool without search can still scope, decompose and plan well.
- A source pack gives you control over sources when search is missing or unreliable.
- Long conversations and long files can silently exceed the context; split them.
- A citation is a pointer, not a proof: open it and find the quote.

---

## 📎 Appendix: Named Tools, as of Dec-2026

Tools change quickly. This list names a few well-known public examples per category so you know where to start. It is not a ranking or an endorsement. Features, limits and availability differ by plan and change often, so check each vendor's own documentation before relying on a capability.

| Category | What it typically offers | Well-known public examples |
|---|---|---|
| General chat assistants | Reasoning, drafting; many plans add web search and file upload | ChatGPT (OpenAI), Claude (Anthropic), Gemini (Google), Microsoft Copilot |
| Search-first answer engines | Live search with sources shown next to the answer | Perplexity |
| Deep research modes | A longer, multi-step search run that returns a report with sources | Research modes offered inside some general assistants, for example ChatGPT and Gemini |
| Source-grounded notebooks | Answers only from documents you upload (a ready-made source pack) | NotebookLM (Google) |
| Academic literature search | Search over research papers, with paper links | Semantic Scholar, Google Scholar; AI-assisted tools such as Elicit and Consensus |
| Local models | Run a model on your own computer; often no search, data stays local | Ollama, LM Studio (as runners for open-weight models) |

Notes:

- Whether a given tool has search, file reading or inline citations can depend on the plan, the mode selected and the date. Use the capability card from Exercise 1 to test it yourself.
- Context lengths and training cutoffs are deliberately not listed here because they change with each model release.
- Your organisation may approve or forbid specific tools. Follow that policy before this list.

---
**Next:** [What Never Goes into a Prompt](03-what-never-goes-into-a-prompt.md)
