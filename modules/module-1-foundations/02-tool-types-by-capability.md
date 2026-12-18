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

**Situation:** A developer at the fictional Acme Clinic maintains the patient booking web app. It uses `quickform`, a fictional open-source form-validation library, at version 4.8. Version 5.0 is out, and 4.x stops getting security fixes at the end of the quarter. The changelog has around 200 entries. The developer wants only the breaking changes that touch their code, before the sprint planning meeting on Monday.

**Step 1: Check capabilities**

```
Before we start, answer yes or no for each, with no explanation:
1. Can you browse the web in this conversation?
2. Can you read files I upload?
3. Roughly how many pages of text can you hold at once?
```

Sample output:

```
1. Web browsing: no
2. File upload: yes
3. About 300 pages of plain text
```

**Decision:** no search, so the developer builds a source pack. They download `CHANGELOG.md` and `MIGRATION-4-to-5.md` from the project's official repository (about 40 pages together, well inside the limit) and upload both. They do not ask "what changed in quickform 5?" from memory, because the model may have been trained before 5.0 existed.

**Step 2: Extract from the source pack only**

```
Use ONLY the two attached files: CHANGELOG.md and MIGRATION-4-to-5.md.
Do not use your own knowledge of this library. If the files do not say
something, write "not in files".

List every breaking change between 4.8 and 5.0. For each one give:
| # | Change | Exact quote | File | Section heading |

If a file looks cut off or you cannot read part of it, say so at the end.
```

Sample output (illustrative):

```
| # | Change                          | Exact quote                                         | File         | Section        |
|---|---------------------------------|-----------------------------------------------------|--------------|----------------|
| 1 | validate() now returns a Promise| "validate() is now async and returns a Promise"     | MIGRATION    | Async API      |
| 2 | Rule name changed               | "the rule 'required_if' is renamed 'requiredWhen'"  | MIGRATION    | Renamed rules  |
| 3 | Error messages moved            | "messages are no longer bundled; import locales"    | CHANGELOG    | 5.0.0          |
| 4 | Old browser support dropped     | "support for legacy browsers has been removed"      | CHANGELOG    | 5.0.0          |
| 5 | Default debounce changed        | "default debounce is now 300ms (was 0)"             | CHANGELOG    | 5.0.0          |

Note: both files were read completely. CHANGELOG.md entries before 4.0
were skipped as out of scope.
```

**Step 3: Match against the code**

The developer runs a search in their own editor and pastes only the relevant lines (no secrets, no patient data, just code):

```
Here are every quickform call in our app (file:line, code):

booking/form.js:22    if (!form.validate()) { showErrors(); }
booking/form.js:40    rules: { insurer: 'required_if:hasInsurance' }
booking/i18n.js:5     // relies on built-in English messages
signup/form.js:18     form.validate(); submit();

For each breaking change in your table, say: affects us / does not /
unsure. Point to the file and line. Do not suggest fixes yet.
```

Sample output (illustrative):

```
1 validate() async: AFFECTS US. booking/form.js:22 and signup/form.js:18
  use the return value synchronously; a Promise is always truthy, so
  invalid forms would pass.
2 required_if renamed: AFFECTS US. booking/form.js:40.
3 messages moved: AFFECTS US. booking/i18n.js:5 relies on bundled messages.
4 legacy browsers: UNSURE. Depends on which browsers you support.
5 debounce: UNSURE. No debounce setting in the lines you sent.
```

**What the capability check gave:** no guesses from old training data, every change backed by a quote from the official files, and a short "unsure" list (browser support, debounce) for the developer to check by hand. Item 1 alone would have let invalid bookings through: exactly the kind of bug a vague "summarise the changes" prompt misses.

---

## 🛠️ Worked Example 2 (general): Checking a Public Holiday Rule

**Situation:** The manager of the fictional Contoso Bakery has 3 full-time and 5 part-time staff. On the radio she hears that the government has announced an extra public holiday this year. Two part-timers ask whether they get the day off with pay. Rotas for next month are due on Friday. (The region is left unnamed here because holiday rules differ by country; the sample output below is illustrative, not a real law.)

**Step 1: Check capabilities**

```
Can you search the web right now? What date does your training data end?
Answer in two lines.
```

Sample output:

```
Web search: yes.
Training data: ends before this year, so I may not know about this
announcement. I will need to search.
```

**Step 2: Search with source rules**

```
Search for the official announcement of the new public holiday in
[my region] for [this year]. Use only government websites (official
domains for my region). For each source give:
- Title
- URL
- Publication date
- A direct quote about who is entitled to the day off, and whether
  part-time employees are included

If you cannot find a government source, write "not found". Do not fall
back to news sites or blogs.
```

Sample output (illustrative):

```
1. Title: Additional public holiday this year: guidance for employers
   URL: https://www.gov.example/holidays/additional-day
   Published: 3 March
   Quote: "The holiday applies to all employees, including part-time
   employees who would normally work on that day."

2. Title: Public holidays and pay: employer guide
   URL: https://www.gov.example/employers/holiday-pay
   Published: 10 January (updated 4 March)
   Quote: "Part-time employees whose normal working day falls on a public
   holiday are entitled to be paid for that day."
```

**Step 3: Confirm**

The manager opens both links, finds each quote on the page and checks the dates. Then she applies the rule to her own rota: the holiday is on a Monday. Three part-timers normally work Mondays, two do not. So three are entitled under the quoted rule, and the other two are not. She writes that down with both URLs, so she can show staff where the answer came from.

**What the capability check gave:** the tool admitted its training cutoff, so the manager forced a live search, limited it to official sources and got two quotes she could verify in a few minutes. A memory-only answer would have described last year's rules with full confidence.

---

## 🌍 Real-World Scenario: A Student's Literature Review Without Live Search

**Role:** student

**Context:** A final-year nursing student is writing a 3,000-word literature review on how hourly ward rounds affect patient falls. The university library gives access to journal databases. The AI tool the student uses has no web search but can read uploaded PDFs. The deadline is in ten days.

### First try: asking from memory

```
Give me 8 peer-reviewed studies on hourly rounding and patient falls,
with authors, year, journal and DOI, and summarise their findings.
```

Sample output (abridged):

```
1. [Author], 2014, Journal of Nursing Care Quality, DOI 10.xxxx/...
   Found a 50% reduction in falls after hourly rounding.
2. ...
```

**What went wrong:**

- The tool had no search, so it answered from memory. Three of the eight DOIs did not resolve in the library catalogue, and one title could not be found anywhere. This is a common failure: the format of a citation is easy to produce, the citation itself may not exist.
- The "50% reduction" could not be traced to any page.
- The student had not checked the capabilities first, so they could not tell which items were remembered and which were invented.

### The fix: check capabilities, then build a source pack

**Step 1: Capability check**

```
Answer yes or no: can you search the web in this conversation? Can you
read PDFs I upload? If you cannot search, say so whenever I ask for
sources.
```

Sample output:

```
Web search: no. PDF upload: yes. Any source I list without a file
would come from memory and must be checked.
```

**Step 2: Find sources where search actually works**

The student searches the library databases directly, with the librarian's suggested terms, and downloads 6 open full-text papers. Search is done by the library tool; the AI only reads.

**Step 3: Extract from the files only**

```
Use ONLY the 6 attached PDFs. For each paper give:
| File | Study design | Setting | Sample size | Main finding on falls | Exact quote | Page |
If a field is not in the paper, write "not stated". Do not add papers.
```

Sample output (illustrative):

```
| File   | Design          | Setting       | Sample    | Finding on falls          | Quote            | Page |
|--------|-----------------|---------------|-----------|---------------------------|------------------|------|
| P1.pdf | before/after    | 2 med wards   | not stated| fewer falls, not tested   | "falls decreased | 6    |
|        |                 |               |           | for significance          |  from ... to ..."|      |
| P4.pdf | cluster trial   | 14 units      | 14 units  | no significant difference | "no statistically| 9    |
|        |                 |               |           |                           |  significant..." |      |
```

**Outcome:** the review now rests on six papers the student has actually opened, each claim has a page number, and the mixed results (one study found no effect) became the most interesting paragraph of the review. The memory-based list would have hidden that disagreement behind a confident single number.

**Lesson:** when a tool has no search, every source it names is a memory, not a lookup. Use a tool that searches (here, the library database) to find sources, and the AI to read them.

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
| Deep research modes | A longer, multi-step search run that returns a report with sources | Research modes inside several assistants: deep research in ChatGPT, Gemini and Perplexity, Research in Claude, the Researcher agent in Microsoft 365 Copilot (availability depends on plan) |
| Source-grounded notebooks | Answers only from documents you upload (a ready-made source pack) | NotebookLM (Google) |
| Academic literature search | Search over research papers, with paper links | Semantic Scholar, Google Scholar; AI-assisted tools such as Elicit and Consensus |
| Local models | Run a model on your own computer; often no search, data stays local | Ollama, LM Studio (as runners for open-weight models) |

Notes:

- Whether a given tool has search, file reading or inline citations can depend on the plan, the mode selected and the date. Use the capability card from Exercise 1 to test it yourself.
- This list was checked against public product coverage in Dec-2026. Names and plans change: confirm on the vendor's own pages.
- Context lengths and training cutoffs are deliberately not listed here because they change with each model release.
- Your organisation may approve or forbid specific tools. Follow that policy before this list.

---
**Next:** [What Never Goes into a Prompt](03-what-never-goes-into-a-prompt.md)
