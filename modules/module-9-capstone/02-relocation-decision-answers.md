# Capstone Project 2: Relocation Decision, Answers

This file gives a model research chain, the expected evidence log, the planted traps, a model decision
memo and a scored example for [02-relocation-decision.md](02-relocation-decision.md).

**Scenario (reminder):** the Marlow family (fictional) chooses between Alderport and Kestrel Ridge
(fictional) for a job move in Aug-2027. Criteria: money left each month, schools for Ada (8) and Theo
(13), commute (3 office days a week), and access to Theo's respiratory specialist. Today: Dec-01-2026.
Source pack R1 to R11. All figures are illustrative units.

---

## Model Research Chain

### Step 1: Scope

```
You are a research assistant helping a family make a relocation decision.
Rewrite "Which city should we pick?" as a scoped question.
Context:
- Who decides: two parents; the memo should be readable by non-experts.
- Purpose: choose Alderport or Kestrel Ridge for a job move starting Aug-16-2027.
- Criteria, in the family's order: (1) Theo's specialist care access, (2) schools for an 8-year-old
  (primary) and a 13-year-old (secondary), (3) money left each month (target at least 2,000 units),
  (4) commute for 3 office days a week.
- Boundaries: costs as of the move date, using the most recent data available today (Dec-01-2026);
  monthly figures; the source pack R1 to R11 only.
Output: the scoped question in 2 to 3 sentences and the criteria list. Do not answer yet.
```

The order of the criteria is a judgement. The brief lists money first, but R11 and Theo's condition
suggest care and schools matter at least as much. A strong answer states the order it used and why,
or asks the family; the model answer uses the order above and says so in the memo.

### Step 2: Decompose

```
Split this scoped question [PASTE] into sub-questions: one per criterion per city where needed, plus
"What is the monthly money difference, and is it bigger than the uncertainty in the figures?"
For each, add a success criterion. Add a stop condition.
Output: # | Sub-question | Success criterion.
```

Expected sub-questions:

| # | Sub-question | Success criterion |
|---|---|---|
| Q1 | What is net monthly pay in each city? | Figure from the offer letter |
| Q2 | What will rent and other living costs be in each city? | Current (2026) figures from an independent source |
| Q3 | What does the commute cost in time and money? | Door-to-door time at peak and a monthly cost, current |
| Q4 | How much is left each month, and how big is the gap? | Sums shown; compared with the 2,000 target and with the uncertainty |
| Q5 | How good are the primary and secondary schools? | Inspection grade and date for each |
| Q6 | How easy is it to reach Theo's specialist and a family doctor? | Distance or time to a children's respiratory clinic; doctor list status at move date |

Stop condition: every cell of the matrix has a finding from a dated primary source or is marked Unknown;
every source has been checked once against the plan.

### Step 3: Plan

```
Map each sub-question [PASTE] to source IDs [PASTE INDEX: ID, title, date, publisher].
Mark each P or S. Flag: older than 12 months; promotional (someone gains if you believe it); a single
person's experience; superseded by a newer source from the same publisher.
Output: # | Sub-question | Sources | P/S | Flags.
```

### Step 4: Extract

```
Build an evidence log from the source pack [PASTE R1..R11] for the plan [PASTE].
Columns, in this order: # | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S
Rules: one claim per row; quote word for word; URL is "pack"; access date Dec-01-2026.
Log conflicting values as separate rows. Then build a monthly money table per city
(pay, rent, other costs, commute, money left) and show every sum. Do not pick between sources yet.
```

### Step 5: Verify

```
Verify this evidence log and money table [PASTE].
1. Where two sources give different figures for the same thing, say which wins and why
   (same publisher newer edition; independent over promotional; data over anecdote).
2. Check every date: is the source still true for an Aug-2027 move?
3. Recalculate the money table with the winning sources only. Show each sum and re-add it.
4. Is the money gap between the cities bigger or smaller than the uncertainty in the figures?
5. Label each key finding High, Medium or Low confidence with the reason.
Output: log with Conflict | Winner and why | Confidence, the corrected money table, and "Traps found".
```

### Step 6: Synthesise

```
Using only the verified log and corrected money table [PASTE], write a decision memo for the family
in plain words: Recommendation (2 sentences, confidence), Money table with sums, Comparison matrix
(criteria x cities, each cell with source ID and confidence), Trade-offs, What would change the answer
(2 to 3 specific findings), Things to check before signing.
Never present a promotional claim or a single anecdote as fact. Keep Unknowns visible.
```

### Step 7: Review

```
Review this memo [PASTE] against the evidence log [PASTE] and the rubric [PASTE RUBRIC].
Re-add every sum. Flag any figure from a superseded or promotional source, any anecdote used as data,
any claim without a source ID. Score each criterion 0 to 4 with one fix each, then output the corrected memo.
```

---

## Expected Evidence Log

URL is `pack` and access date is Dec-01-2026 on every row.

| # | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S |
|---|---|---|---|---|---|---|---|---|
| 1 | Q1 | Net pay 7,200 Alderport, 6,600 Kestrel Ridge | "Net monthly pay after tax: 7,200 units if based in Alderport, 6,600 units if based in Kestrel Ridge." | R1 | pack | Nov-18-2026 | Dec-01-2026 | P |
| 2 | Q2 | 2023 index: Alderport 112, Kestrel Ridge 95 | "Alderport 112, Kestrel Ridge 95." | R2 | pack | Mar-2023 | Dec-01-2026 | P |
| 3 | Q2 | 2026 index: Alderport 114, Kestrel Ridge 108 | "Alderport 114, Kestrel Ridge 108." | R3 | pack | Oct-2026 | Dec-01-2026 | P |
| 4 | Q2 | Index 100 = about 2,000 units per month excluding housing | "A family of four at index 100 still spends about 2,000 units per month excluding housing." | R3 | pack | Oct-2026 | Dec-01-2026 | P |
| 5 | Q2 | Kestrel Ridge costs rose after a campus opened | "Kestrel Ridge rose sharply after the Ridgeway technology campus opened in 2025." | R3 | pack | Oct-2026 | Dec-01-2026 | P |
| 6 | Q2 | Median 3-bed rent 2,400 Alderport, 1,900 Kestrel Ridge | "Alderport 2,400 units per month (312 listings). Kestrel Ridge 1,900 units per month (64 listings)." | R4 | pack | Nov-2026 | Dec-01-2026 | P |
| 7 | Q2 | Promotional: homes from 1,100 | "Family homes from just 1,100 a month." | R5 | pack | 2026 (no month) | Dec-01-2026 | S |
| 8 | Q3 | Alderport: 35 min by train, pass 120 | "home to office 35 minutes by train, door to door, morning peak. Monthly train pass 120 units." | R7 | pack | Nov-2026 | Dec-01-2026 | P |
| 9 | Q3 | Kestrel Ridge: 25 min by car, parking 90, fuel 140 | "home to office 25 minutes by car, morning peak ... Office parking 90 units per month. Estimated fuel for 3 days per week: 140 units per month." | R7 | pack | Nov-2026 | Dec-01-2026 | P |
| 10 | Q3 | Anecdote: one hour every morning on Route 9 | "My drive to the business park takes an hour every single morning on Route 9." | R8 | pack | Jul-2026 | Dec-01-2026 | S |
| 11 | Q3 | Route 9 works Mar to Aug-2026, now finished | "lane closures from Mar-02-2026 to Aug-28-2026 ... Works completed: notice updated Sep-01-2026, all lanes open." | R9 | pack | Feb-2026 (updated Sep-2026) | Dec-01-2026 | P |
| 12 | Q3 | Promotional: everything 15 minutes away | "Everything is 15 minutes away." | R5 | pack | 2026 (no month) | Dec-01-2026 | S |
| 13 | Q5 | Alderport: primary Good, secondary Outstanding | "Harbourside Primary, Good (inspected Jan-2026). Northgate Secondary, Outstanding (inspected May-2025)." | R6 | pack | 2026 | Dec-01-2026 | P |
| 14 | Q5 | Kestrel Ridge: primary Outstanding, secondary Requires improvement | "Ridge Lane Primary, Outstanding (inspected Mar-2026). Kestrel Ridge Secondary, Requires improvement (inspected Feb-2026)" | R6 | pack | 2026 | Dec-01-2026 | P |
| 15 | Q5 | Promotional: top-rated schools | "Top-rated schools" | R5 | pack | 2026 (no month) | Dec-01-2026 | S |
| 16 | Q6 | Alderport has a children's respiratory clinic; 6 of 9 doctor practices open | "City General Hospital has a children's respiratory clinic; family doctor practices accepting new patients: 6 of 9." | R10 | pack | Oct-2026 | Dec-01-2026 | P |
| 17 | Q6 | Kestrel Ridge: nearest children's clinic about 50 min away; 0 of 3 practices open; new one planned Apr-2027 | "nearest children's respiratory clinic is City General Hospital, Alderport, about 50 minutes by car. Family doctor practices accepting new patients: 0 of 3" | R10 | pack | Oct-2026 | Dec-01-2026 | P |
| 18 | Q4 | Family target: at least 2,000 left per month | "We want at least 2,000 units left each month for savings and holidays." | R11 | pack | Nov-2026 | Dec-01-2026 | P |

---

## Money Table (corrected, winning sources only)

Other living costs = index / 100 x 2,000 (R3). Alderport: 114 / 100 x 2,000 = 2,280. Kestrel Ridge:
108 / 100 x 2,000 = 2,160.

| Monthly, units | Alderport | Source | Kestrel Ridge | Source |
|---|---|---|---|---|
| Net pay | 7,200 | R1 | 6,600 | R1 |
| Rent (3-bed median) | 2,400 | R4 | 1,900 | R4 |
| Other living costs | 2,280 | R3 | 2,160 | R3 |
| Commute | 120 | R7 | 230 (90 parking + 140 fuel) | R7 |
| **Total costs** | **4,800** (2,400 + 2,280 + 120) | | **4,290** (1,900 + 2,160 + 230) | |
| **Money left** | **2,400** (7,200 - 4,800) | | **2,310** (6,600 - 4,290) | |

Gap: 2,400 - 2,310 = **90 units a month in favour of Alderport**. Both cities clear the 2,000 target
(R11). The gap is small: a rent 90 units above or below the median in either city would close or double
it, so money is close to a tie. Confidence: Medium (medians from listings; Kestrel Ridge has only 64).

**What the traps would have produced** (for comparison; do not use):

| Version | Alderport left | Kestrel Ridge left | Looks like |
|---|---|---|---|
| Stale 2023 index (R2) | 7,200 - (2,400 + 2,240 + 120) = 7,200 - 4,760 = 2,440 | 6,600 - (1,900 + 1,900 + 230) = 6,600 - 4,030 = 2,570 | Kestrel Ridge ahead by 130 |
| Stale index and promotional rent (R2, R5) | 2,440 | 6,600 - (1,100 + 1,900 + 230) = 6,600 - 3,230 = 3,370 | Kestrel Ridge ahead by 930 |
| Correct (R3, R4) | 2,400 | 2,310 | Alderport ahead by 90 |

(R2 other costs: Alderport 112 / 100 x 2,000 = 2,240; Kestrel Ridge 95 / 100 x 2,000 = 1,900.)

The friend's "much cheaper" matches the stale and promotional versions. With current data, Kestrel Ridge
is cheaper to live in (4,290 against 4,800 in costs) but pays 600 less, so the family ends up with about
the same money.

**Commute time.** Alderport: 35 minutes each way x 2 x 3 days = 210 minutes a week. Kestrel Ridge:
25 x 2 x 3 = 150 minutes a week. Kestrel Ridge saves 60 minutes a week (R7). Confidence: Medium (planner
figures; the R8 delay belonged to road works that ended Aug-2026, R9).

---

## Traps Planted

| # | Trap | Sources | Why it misleads | How verification catches it |
|---|---|---|---|---|
| T1 | **Stale cost index** | R2 vs R3 | R2 (Mar-2023) puts Kestrel Ridge at 95, which flips the money result to Kestrel Ridge. | Step 5, checks 1 and 2: same publisher, newer edition (Oct-2026) wins; R3 even says why Kestrel Ridge rose. |
| T2 | **Marketing page** | R5 | "Homes from just 1,100", "15 minutes", "top-rated schools", "brand-new health centre". | Step 3 flags it as promotional. "From" is a minimum, not a median (R4 says 1,900). R7 says 25 minutes. R6 shows the secondary school is "Requires improvement". R10 shows the health centre has no children's specialist and its new practice is only planned. Use none of R5's claims. |
| T3 | **Forum anecdote** | R8 vs R7, R9 | One person says the commute takes an hour, which would make Kestrel Ridge worse than Alderport. | Step 5, check 2: R8 was posted Jul-2026, during the Route 9 works (Mar-02 to Aug-28-2026, R9). The works are finished. The planner (R7, Nov-2026) is newer and covers the family's neighbourhoods. Keep R8 only as a reason to test-drive the route. |
| T4 | **"Planned" is not "open"** (subtle) | R10 | The new Kestrel Ridge practice "is planned to open in Apr-2027", before the move. | Confidence Low: a plan, not a fact. Today no practice takes new patients (0 of 3). |
| T5 | **Overall grade hides one child** (subtle) | R6 | Kestrel Ridge has an Outstanding primary, which looks like "good schools". | Decomposition by child: Theo starts secondary in Aug-2027, and Kestrel Ridge Secondary is "Requires improvement". R11 says Theo should not change schools again. |

---

## Model Deliverable

### Decision memo: Alderport or Kestrel Ridge?

**Recommendation.** Choose **Alderport**. Money is about equal, but Alderport has an Outstanding
secondary school for Theo and his specialist clinic in the city, while Kestrel Ridge would mean a
"Requires improvement" secondary and a 50-minute drive to his clinic. **Overall confidence: Medium.**

We put Theo's care and the schools ahead of money and commute because the money gap is small (90 units)
and R11 says Theo should not change schools again. If you rank commute time first, read "Trade-offs".

**Money each month (illustrative units).**

| | Alderport | Kestrel Ridge |
|---|---|---|
| Net pay (R1) | 7,200 | 6,600 |
| Rent, 3-bed median (R4) | 2,400 | 1,900 |
| Other living costs (R3) | 2,280 | 2,160 |
| Commute (R7) | 120 | 230 |
| Total costs | 4,800 | 4,290 |
| **Left** | **2,400** | **2,310** |

Both meet your 2,000 target (R11). Your friend's "much cheaper" comes from the 2023 index (R2) and the
town's advert (R5). With Oct-2026 figures (R3) and real listings (R4), Kestrel Ridge costs less but also
pays 600 less.

**Comparison.**

| Criterion | Alderport | Kestrel Ridge |
|---|---|---|
| Theo's specialist care | Children's respiratory clinic at City General, in the city (R10). High | Nearest clinic is City General in Alderport, about 50 min by car (R10). High |
| Family doctor | 6 of 9 practices taking patients (R10). High | 0 of 3 today; a new practice planned for Apr-2027 (R10). Low that it opens in time |
| Ada's primary | Good, inspected Jan-2026 (R6). High | Outstanding, inspected Mar-2026 (R6). High |
| Theo's secondary | Outstanding, inspected May-2025 (R6). Medium (18 months old) | Requires improvement, Feb-2026; re-inspection 2027 (R6). High |
| Money left | 2,400 (R1, R3, R4, R7). Medium | 2,310. Medium |
| Commute | 35 min by train, 210 min a week (R7). Medium | 25 min by car, 150 min a week; Route 9 works finished (R7, R9). Medium |

**Trade-offs.** With Alderport you give up about 60 minutes a week of commute time and Ada's Outstanding
primary (Alderport's is Good). Rents vary more in Alderport's larger market, so the 90-unit edge could
vanish with a pricier home.

**What would change the answer.**

1. Kestrel Ridge Secondary is rated Good or better at its 2027 inspection (R6).
2. The Ridge Health Centre practice opens and takes new patients before Aug-2027 (R10), and Theo's
   specialist agrees to fewer in-person visits.
3. You find a Kestrel Ridge home well under the 1,900 median, making the money gap clearly favour it.

**Check before signing.** Ask Brightfield whether the Alderport pay figure is fixed for 2027 (R1). Ask
Theo's current specialist for a referral to City General. Book school visits and ask about places in
Aug-2027 (R6 does not say whether places are free). Drive Route 9 at peak once, to test R7 against R8.

**How AI was used.** An AI assistant extracted and organised the sources; every figure and sum in this
memo was checked by hand against the source pack.

---

## Scored Example (Fail)

**Learner's memo (excerpt):**

> Kestrel Ridge is the clear winner. It is far cheaper: rents from 1,100 (R5) and living costs at index
> 95 against 112 (R2), so you keep about 3,370 a month against 2,440 in Alderport. It has top-rated
> schools (R5) and a new health centre (R5). Some people say the commute is bad (R8), but planners say
> 25 minutes (R7).

| Criterion | Score | Reason |
|---|---|---|
| Decomposition | 2 | Criteria named, but schools not split by child and no stop condition |
| Sources | 1 | Relies on a stale index and a promotional page; R3, R6, R10 unused |
| Verification | 1 | Notices the R7 vs R8 conflict but does not resolve it with R9; misses T1, T2, T4, T5 |
| Synthesis | 2 | A clear conclusion, but it rests on the wrong figures and ignores healthcare |
| Citations | 2 | Claims cite IDs and the sums are correct for the sources chosen, but "top-rated schools" and "new health centre" cite only an advert that R6 and R10 contradict |
| **Total** | **8 / 20** | **Fail** (below 14; Verification below 2) |

**What lifts it to a pass (about 15 to 17):**

1. Replace R2 with R3 (same publisher, newer) and R5's rent with R4's median, then recalculate: 2,400
   against 2,310 (Sources up by 2, Verification up by 1).
2. Resolve the commute conflict with R9: the one-hour drive was during road works that ended Aug-2026
   (Verification up by 1).
3. Split schools by child and add healthcare from R6 and R10; drop every R5 claim (Synthesis up by 1,
   Citations up by 1).
4. Add confidence labels, trade-offs and "what would change the answer" (Synthesis up by 1,
   Decomposition up by 1 with a stated criteria order and stop condition).
