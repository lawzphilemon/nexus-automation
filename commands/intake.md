---
name: intake
description: Collect the brand's own knowledge for one article before the outline - what the client does, has seen, and recommends - from the client's expertise bank first, then a short question list for the client. Feeds the information gain and the first-person claims of the article
argument-hint: "[project code]"
allowed-tools: Read, Write
---

# NEX-E — Expertise Intake

**Mission:** Find what this brand knows about the topic that the top results do not say, before anything is outlined. The article is built on that; sources only prove the hard facts. Read the `authority-voice` skill first.

**Project:** `<project>` is `nexus-output/<CODE>_<slug>/`, where `<CODE>` (`NXS-YYMMDD-XXXX`) is the project code from /research. Use the code from this conversation or given as an argument; if there is none, show `nexus-output/PROJECTS.md` and ask which project. Read and write this project's files only, never the `nexus-output/` root, so parallel sessions never overwrite each other. After saving, update this project's Status in `PROJECTS.md`. **Client context:** if `<project>/client.txt` names a client, read `clients/<client>/facts.md`, `clients/<client>/expertise.md` (when it exists), and `<project>/context-profile.json` (when the project has one) before writing. With no client attached, write the intake as `none — no client context attached`, list the open questions anyway (they are the brief for whoever supplies the brand's answers), and the article runs in neutral mode.

**Dependency:** Requires NEX-R and NEX-I output (`01-research.md`, `02-improve.md`). Runs before /geo.

## Step 1 — Consensus and gaps

From `01-research.md` and `02-improve.md`, write two short lists:
- **Consensus:** what every or almost every top result already says (at most 8 lines). The article covers these briefly in the brand's voice and never builds on them.
- **Open questions:** what a reader still needs after reading the top results and that only someone who does this work can answer: quantities, timing, failure signs, the mistakes customers make, what to choose and why, what the brand does differently, cases. Also every point where top results contradict each other: the brand will take one position instead of reporting the contradiction.

## Step 2 — Answer from what the brand already said

Search `clients/<client>/expertise.md`, `facts.md`, the row's First-hand material and Offer and allowed claims, and earlier projects' `00-intake.md` for this client. For each open question, record the matching item with its ID (`E-<n>` from `expertise.md`, `F` for `facts.md` or the row, `I-<n>` from an earlier intake with its project code). Never answer from the web, from a competitor, or from memory: a third party's practice is not the brand's practice.

## Step 3 — Ask for what is missing

For the open questions still unanswered, write at most 7 questions for the client, ranked by how much they change the article. Ask in the client's language, one line each, in plain words, each answerable in one or two sentences or a number. Draw on these kinds, in this order of value:
1. What do you do, exactly (quantity, timing, steps, settings)?
2. What mistakes do customers make most often before they come to you?
3. What would you recommend, and over what, and why?
4. A specific case or customer where this played out (numbers if possible, anonymised).
5. "Source X says the opposite of what you do. Who is right, and why?" (only when the research found a contradiction)
6. What have you tested or measured yourselves? Is there a photo, screenshot, or data we can use?
7. Which claims need a qualified reviewer, and who is that person? (YMYL topics only)

**One batch, once, upfront.** This is the only time the pipeline asks: every question goes in this one batch, before anything is outlined, directed to the client or to whoever handed the article to NEXUS when the client is not reachable. No later stage interrupts the requester again — a gap found after this is recorded for the next revision, never asked mid-run. The point of the human's answers is exactly this: they are what makes the article original and worth its E-E-A-T. Keep the batch short (the 7-question cap) so it never becomes a burden on the person who handed the work over.

**Interactive run:** ask the questions in one message and wait. Record each answer verbatim with the date and who answered.
**Queue run** (nobody to ask): follow `queue.md` (the `Bahan wajib` rule).

## Step 4 — Save

Write `<project>/00-intake.md`:

```text
Intake: [complete / partial / none] — [one line]
Consensus (cover briefly): ...
Answered: [question] -> [answer, verbatim or close] -> [E-n / F / I-n]
Asked, waiting: [question] (asked [date], to [who])
Not asked: [question] -> [why]
Stance: [the brand's recommendation in one sentence, with its ID, or "none yet"]
```

Number the answers `I-1`, `I-2`, ... so the outline can cite them.

When the client answered something that will be true for other articles too (a practice, a number, a common customer mistake, a stance), add it to `clients/<client>/expertise.md` as a new `E-<n>` line with the date and who said it, and say so in the delivery message. Never add anything the client did not say. If `expertise.md` does not exist, create it from `${CLAUDE_PLUGIN_ROOT}/templates/client/expertise.md`.

End: "Run /geo to continue with NEX-G."

## Rules

- Questions are short and specific. "Tell us about your experience" is not a question.
- Never put an unanswered question, a placeholder, or a guess in the article. No answer means no first-person claim on that point.
- Do not ask what `facts.md` or `expertise.md` already answers.
- The client's answer wins over a third-party source on the client's own practice. A conflict with a safety rule, a regulation, or expert consensus on a health or financial claim is not resolved by the answer: note it in `00-intake.md` and leave the claim out until the user decides.
