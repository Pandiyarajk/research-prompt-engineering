# Module 1: Foundations

## Lesson 3: What Never Goes into a Prompt

---

## 🎯 Lesson Overview

**Time Required:** 40 minutes
**Difficulty:** Beginner
**Prerequisites:** Lessons 1.01 and 1.02

Research chains invite you to paste things: documents, logs, emails, spreadsheets. Some of that content must never leave your control. This lesson shows what data to keep out of prompts, how to recognise it, and how to use redaction prompts and placeholders so you can still do useful research without leaking anything.

---

## 📚 Why Prompts Are a Data Risk

When you send a prompt, the text leaves your computer. Depending on the tool, your plan and its settings, the provider may store it, log it, show it to human reviewers, or use it to improve models. Shared chats and team workspaces can expose it to colleagues who should not see it. Browser extensions and copy-paste history add more places it can end up.

You usually cannot take a prompt back. So the safe habit is simple: **decide before you paste**.

```
┌──────────────────────────────────────────────────────────────────┐
│  THE PASTE CHECK (run it every time)                             │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│   Text I want to paste                                           │
│          │                                                       │
│          ▼                                                       │
│   ┌───────────────────────────┐   yes   ┌──────────────────────┐ │
│   │ Contains a secret?        │───────► │ STOP. Remove it.     │ │
│   │ (password, key, token)    │         │ Never paste secrets. │ │
│   └───────────────────────────┘         └──────────────────────┘ │
│          │ no                                                    │
│          ▼                                                       │
│   ┌───────────────────────────┐   yes   ┌──────────────────────┐ │
│   │ Personal or confidential  │───────► │ Redact or use        │ │
│   │ data?                     │         │ placeholders first   │ │
│   └───────────────────────────┘         └──────────────────────┘ │
│          │ no                                                    │
│          ▼                                                       │
│   ┌───────────────────────────┐   no    ┌──────────────────────┐ │
│   │ Tool approved for this    │───────► │ Use an approved tool │ │
│   │ kind of data?             │         │ or do it by hand     │ │
│   └───────────────────────────┘         └──────────────────────┘ │
│          │ yes                                                   │
│          ▼                                                       │
│        Paste                                                     │
└──────────────────────────────────────────────────────────────────┘
```

### The Never List

These never go into a prompt, in any tool, whatever the settings:

| Category | Examples |
|---|---|
| Secrets | Passwords, API keys, access tokens, private keys, connection strings with credentials, recovery codes |
| Authentication data | Session cookies, one-time codes, security question answers |
| Payment data | Full card numbers, bank account details with names |
| Government identifiers | National ID, passport, tax or social security numbers |

A secret in a prompt is a leaked secret. If one slips in, treat it as exposed: rotate or revoke it, and tell whoever owns it.

### The Careful List

These may be allowed in an **approved** tool for an **approved** purpose, but only after you have asked whether you really need them. Most of the time you can redact them and still get the same research value.

| Category | Examples | Usual safe alternative |
|---|---|---|
| Personal data | Names, emails, phone numbers, addresses, dates of birth, photos | Role or placeholder: "Customer A", "Engineer 2" |
| Sensitive personal data | Health, religion, union membership, ethnicity, sexual orientation, criminal records | Remove entirely unless the tool is approved for it |
| Confidential business data | Unreleased plans, contracts, prices, customer lists, financials | Summarise the shape, not the content |
| Internal infrastructure | Hostnames, internal IP addresses, internal URLs, server names, network layouts | `host-a`, `10.x.x.x`, `internal-service` |
| Other people's words | Private messages, meeting notes, performance reviews | Paraphrase without names, or ask permission |
| Customer data | Records, tickets with customer details, logs with user IDs | Synthetic or masked sample |

Laws and policies about personal data differ by country and organisation. This course does not give legal advice. When in doubt, ask your data protection or security contact before pasting.

### Why Redaction Usually Costs Nothing

Research questions are almost always about **patterns**, not **people**. "Why does this error happen?" does not need the user's email address. "Is this contract clause normal?" does not need the other party's name. Removing identity rarely changes the answer.

```
Before:  "jane.doe@example.com got error 500 on db01.example.internal at 10:42"
After:   "User A got error 500 on [DB_HOST] at [TIME]"
```

The AI can explain error 500 just as well from the second line.

---

## 🔑 Key Points

| Rule | Why |
|---|---|
| Decide before you paste | A sent prompt cannot be unsent |
| Never paste secrets | Treat any pasted secret as leaked |
| Redact identity, keep the pattern | Research needs the shape, not the person |
| Use consistent placeholders | "User A" stays "User A" across the chain |
| Check tool approval | Settings, plans and policies differ |
| Keep a private map | The real-to-placeholder list stays on your side only |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak: raw paste

```
Why is this failing? Here's the full log:

2026-11-03 10:42:07 user=jane.doe@example.com ip=192.0.2.40
connecting to db01.example.internal:5432 password=Summer2026!
ERROR: authentication failed for user "app_admin"
```

**What goes wrong:**

- A real password, a real email, an internal IP and an internal hostname have all left your control.
- None of them help the AI explain an authentication failure.
- If the chat is shared or stored, all four are exposed.

### ✅ Strong: redacted with placeholders

```
Why might this log show an authentication failure? Identifying details are
replaced with placeholders; treat them as opaque values.

[TIMESTAMP] user=[USER_A] ip=[CLIENT_IP]
connecting to [DB_HOST]:5432 password=[REDACTED]
ERROR: authentication failed for user "[DB_USER]"

Context: the same service worked yesterday. The password was changed this
morning in our secret store. List likely causes in order of probability and
one check for each.
```

**Why it works:**

- The secret and the identities are gone; the structure of the error is intact.
- Placeholders are clearly marked, so the AI does not invent meaning for them.
- Useful context (password changed this morning) is given in words, not data.

---

## 🛠️ Worked Example 1 (technical): Redacting a Bug Report Before Research

**Situation:** A QA engineer at the fictional Northwind Logistics wants to research why a scheduled export job fails on some nights. The bug report contains customer names, server names and a connection string.

**Step 1: Ask the AI to find sensitive items, without pasting the real file**

A safe pattern is to let a local or approved tool, or your own eyes, do the first pass. If your organisation approves the tool for this data, you can use a redaction prompt on the text. Otherwise do this step by hand with the same checklist.

```
You are a redaction assistant. Do not answer any question about the content.

In the text below, find every item in these categories:
- secrets (passwords, keys, tokens, connection strings)
- personal data (names, emails, phone numbers)
- internal infrastructure (hostnames, IP addresses, internal URLs)
- customer or business names

Return a table: | # | Exact text | Category | Suggested placeholder |
Use placeholders like [CUSTOMER_1], [HOST_1], [SECRET]. Reuse the same
placeholder for the same value. Then return the full text with every item
replaced.

Text:
<bug report pasted here>
```

Sample output (illustrative):

```
| # | Exact text            | Category        | Suggested placeholder |
|---|-----------------------|-----------------|-----------------------|
| 1 | (customer name)       | customer        | [CUSTOMER_1]          |
| 2 | (server name)         | infrastructure  | [HOST_1]              |
| 3 | (connection string)   | secret          | [SECRET]              |
| 4 | (engineer's email)    | personal data   | [PERSON_1]            |
```

The engineer keeps the mapping table **locally** and never pastes it into later steps.

**Step 2: Check the redaction yourself**

Automated redaction misses things: names inside file paths, IDs inside URLs, a second spelling of the same host. Read the redacted text line by line. Search it for "@", "password", "key", "token" and digits that look like an IP address.

**Step 3: Research with the clean text**

```
Using the redacted bug report below, list the possible causes of a
scheduled export job that fails on some nights but not others. Group causes
by: timing, resources, data volume, external dependencies. For each, give
one log line or metric I should check.

<redacted report>
```

**What redaction gave:** the same research value, with no customer, person, host or secret exposed. If the analysis later needs a real value, the engineer maps it back on their own machine.

---

## 🛠️ Worked Example 2 (general): Getting Advice on a Workplace Situation

**Situation:** An employee wants help preparing for a difficult conversation with a colleague about missed deadlines. Their notes contain the colleague's name, a health detail the colleague shared privately, and the project's confidential client.

### ❌ Weak

```
My coworker [real name] keeps missing deadlines on the [real client] project.
She told me she's been dealing with [health condition]. How should I raise it?
```

This shares a third person's sensitive health information and a confidential client name. Neither is needed to get good advice.

### ✅ Strong

```
I need to raise repeated missed deadlines with a peer (not someone I
manage). They have mentioned personal circumstances that may be affecting
their work; I do not want to discuss those details. The project is for an
external client with a fixed delivery date.

Help me plan a 15-minute conversation:
1. An opening that is kind and specific about the work, not the person
2. Two open questions to understand what is blocking them
3. How to agree a next step
4. What to avoid saying, given the personal circumstances

Keep it practical and short.
```

Sample output (abridged):

```
1. Opening: "I wanted to check in about the last two deliveries. I've
   noticed they slipped and I'd like us to find a way to make the next one
   work."
2. Questions: "What's getting in the way at the moment?" and "What would
   help most from my side?"
3. Next step: agree one concrete date and a mid-point check.
4. Avoid: guessing at causes, mentioning anything personal they told you
   in confidence, or bringing others into it before talking to them.
```

**What the rewrite gave:** better advice, because the prompt describes the situation clearly, and no one's private information was shared.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Pasting a whole log or file | Secrets and IDs sent along with the error | Copy only the lines you need, then redact |
| Redacting only the obvious | Names left in paths, URLs or signatures | Search for "@", digits, "password", "key" before sending |
| Inconsistent placeholders | AI thinks [HOST_1] and [SERVER] are two machines | One placeholder per real value, reused everywhere |
| Pasting the mapping table | Redaction undone | Keep the mapping on your side only |
| "It's fine, it's a private chat" | Data stored, shared or reviewed anyway | Assume anything sent can be seen by others |
| Ignoring other people's privacy | Colleagues' or customers' details exposed | Describe roles and situations, not identities |
| Not rotating a leaked secret | Exposure continues | Revoke or rotate immediately, then tell the owner |

---

## 📝 Exercises

### Exercise 1: Classify the items

Sort each item into Never, Careful, or Fine.

1. A screenshot showing a browser with saved password autofill visible
2. The text of a public open-source licence
3. A customer's order history with their address
4. An error message with an internal IP address
5. A paragraph from a published government report
6. An access token in a configuration file

**Expected outcome:** Never: 1, 6. Careful: 3, 4. Fine: 2, 5.

### Exercise 2: Redact a sample

Redact this text so it can be used for research about delivery delays:

```
Order 88213 for Maria Lopez, 14 Elm Street, phone 555-0142, shipped from
warehouse wh-east-02.internal on 3 Nov, arrived 11 Nov. Driver: Tom Reed.
```

**Expected outcome:**

```
Order [ORDER_1] for [CUSTOMER_1], [ADDRESS_1], phone [PHONE_1], shipped from
[WAREHOUSE_1] on [DATE_1], arrived [DATE_1 + 8 days]. Driver: [DRIVER_1].
```

Note that the 8-day gap, the useful fact for delay research, survives redaction.

### Exercise 3: Write your redaction prompt

Write a reusable redaction prompt for your own work. Include: categories to find, placeholder style, output as a table plus clean text, and an instruction not to answer questions about the content.

**Expected outcome:** A prompt similar to Worked Example 1, adjusted to the data types you meet most often, saved somewhere you can reuse it.

---

## ✅ Key Takeaways

- Decide before you paste: a sent prompt cannot be taken back.
- Secrets never go into a prompt; a pasted secret is a leaked secret.
- Personal, confidential and infrastructure data need redaction or an approved tool.
- Research needs patterns, not identities, so redaction rarely costs any quality.
- Use consistent placeholders and keep the mapping on your side only.
- Check your organisation's policy and the tool's settings before using real data.

---
**Next:** [Module 2: Question Framing](../module-2-question-framing/README.md)
