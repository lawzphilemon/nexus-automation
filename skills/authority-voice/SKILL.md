---
name: authority-voice
description: Use when outlining, drafting, critiquing, or checking a NEXUS article. Makes the brand speak from what it knows and has done, uses sources as proof instead of narration, and blocks fact-aggregator copy, borrowed experience, and invented experience.
---

# Authority voice

**Rule in one line:** the brand does the explaining; sources prove the hard facts. An article that only rearranges what other pages already say is a fact aggregator, however well it cites them.

Why this rule exists:
- Google's rater guidelines (General Guidelines, 11 September 2025, section 4.6.6) rate copied or paraphrased pages with little added value Lowest "even if the page assigns credit for the content to another source". Google's helpful-content page says: "Attribution or giving credit to other sources doesn't replace the need for original effort." It also asks: "Are you mainly summarizing what others have to say without adding much value?"
- Google's Search Central guide "Optimizing your website for generative AI features on Google Search" (updated 2 December 2026) warns that "a summary of existing content simply restates information already available elsewhere" and says: "Don't just recycle what others on the internet have already said". Its May 2025 blog post asks for "unique, non-commodity content".
- The GEO tactics that added quotations, statistics, and citations (Aggarwal et al., KDD 2024) were tested on a simulated engine with the sources handed in. Later benchmarks (C-SEO Bench 2025) found most of those rewrites gave no significant gain. Citing more sources is not a visibility strategy.
- Experience in E-E-A-T means "first-hand or life experience" (rater guidelines section 3.4). Claiming experience the brand does not have is penalised (section 5.6), so experience must be real and traceable.

## 1. Where the authority comes from

In order of strength:
1. **The brand's own knowledge**: practice, process, numbers from its own operation, what customers ask and get wrong, cases, tests, a clear stance. Source: `clients/<client>/expertise.md`, the project's `00-intake.md`, the row's First-hand material, `facts.md`.
2. **Explanation**: the brand explains why and how in its own words, including common knowledge, without attribution.
3. **External proof**: primary sources for specific numbers, study findings, regulations, standards, and health or financial claims.

An article needs 1 and 2 to exist. 3 backs them up; it never replaces them. When no client context is attached to the run, there is no 1: the article runs in neutral mode — third person, no first-person claims, nothing invented or borrowed — and the delivery says so, because a visible gap beats a well-cited empty article.

## 2. How to treat each kind of claim

Tag every claim in the outline and draft with one type. The type decides how it is written.

| Type | Example | How it is written |
|---|---|---|
| `common` uncontested fact or common knowledge | Kefir is a fermented milk drink | State it plainly in the brand's voice. A link on the relevant phrase is optional. No "according to". |
| `own` brand practice, data, case, stance | We use 50 g of grains per litre and ferment for 24 hours | First person ("we", "kami", "di produksi kami"). Must trace to an intake or expertise ID (section 4). No external source needed or wanted. |
| `number` specific figure, study finding, standard, regulation | Codex lists the kefir starter organisms | State the finding. Name the source in the sentence only when the name adds trust (regulator, standard, named study), otherwise link the phrase. Counts toward the attribution limit when named. |
| `health` health, safety, legal, or financial claim | Probiotics may help some people digest lactose | Primary source required. Name it and state the strength of evidence in plain words, once. Counts toward the limit. |
| `contested` claim experts disagree on | Specific probiotic benefits | Name who claims it and how strong the evidence is. Give the brand's position. Do not list every opinion. |
| `third-party-opinion` an outside person's view | A named doctor's recommendation | Attribute by name with a neutral verb (said, wrote). Use only when that view matters more than ours. |

**In-sentence attribution limit:** at most 3 named attributions per article ("according to X", "X states", "a study in Y found"), counting only `number`, `health`, `contested`, and `third-party-opinion`. With `Atribusi: ymyl` in `facts.md` the limit is 5, and the page carries a reviewer block (section 6). Every other source is a markdown link on the relevant phrase. The limit is an alarm, not a target: if the article needs more, it is leaning on others.

## 3. Never in the copy

- **Borrowed experience:** a third party's practice presented as the answer to a question the brand can answer itself ("a producer quoted in Trubus uses 50-100 g"). If the brand does it, the brand says it. If the brand does not know, ask (intake) or write it as common knowledge without the third party.
- **Research-process notes:** "sources differ", "the sources we read", "we did not find data", "berbeda-beda antar sumber", "sumber yang kami baca", "di beberapa sumber", "kami belum menemukan data". Resolve the difference: take a position, or give a range without discussing the sources.
- **Weasel attribution:** "experts say", "studies show", "menurut berbagai sumber", "para ahli", "disebutkan bahwa", "banyak yang mengatakan". Name the source or state the brand's own position.
- **Sending the reader elsewhere for what the brand knows:** "ask your seller", "check with the manufacturer", when the brand is the seller or manufacturer.
- **Invented experience:** any first-person claim ("we tested", "our customers often", "in our experience", a number from "our data") with no intake or expertise ID behind it. Never "roleplay" an expert. No material means no first-person claim.
- **Hedging stacked on every paragraph.** Safety limits (pregnancy, children, weak immunity, allergies, medication, "not a substitute for medical advice") go in one firm section where they apply, written plainly, not repeated in every paragraph.

## 4. Traceability for first-person claims

Each `own` claim carries an ID in the outline: `E-<n>` for an item in `clients/<client>/expertise.md`, `I-<n>` for an answer in `<project>/00-intake.md`, or `F` for a line in `facts.md` / the row's First-hand material. The draft does not show IDs; the outline and `06b-authority.md` do, so the reviewer can check each one. A first-person claim with no ID is removed at /finaldraft.

## 5. What each article must contain

- **Consensus kept short:** what every top result already says is covered briefly, in the brand's voice, usually in the Direct Answer Block and one section. It is never the bulk of the article.
- **Expertise in most sections:** at least half of the H2 sections carry one `own` item (practice, number, case, customer mistake, test, stance, own photo). A section with none is labelled `consensus` in the outline and kept short.
- **One stance line:** the brand says what it recommends and why ("we recommend X over Y because..."), not only "it depends".
- **Information gain sentence:** one sentence naming what this article has that the top results lack, built from `own` items. "The only page that collects sources A, B and C" is not information gain; it is the definition of an aggregator.

## 6. YMYL topics (health, food safety, finance, insurance, legal)

- Facts that must come from experts still do: regulators, standards, primary studies, policy documents. The brand's experience never replaces them, and personal experience must stay consistent with expert consensus (rater guidelines section 3.4.1).
- Keep `health` claims calibrated: say how strong the evidence is in plain words, once.
- With `Atribusi: ymyl`, the page carries a reviewer line when `facts.md` names a qualified reviewer (`Ditinjau oleh <name, credential>, <date>`), and the sources may also be listed under a short "Sumber" heading at the end. Never invent a reviewer.

## 7. Checks

Run `python "${CLAUDE_PLUGIN_ROOT}/scripts/authority-check.py" <file>` on the draft. It counts named attributions, research-process notes, weasel phrases, and first-person experience markers, plus tone: hedge words (mungkin, bisa jadi, cenderung, biasanya, tergantung) per 1,000 words and stance lines ("kami sarankan"). It prints PASS, WARN or FAIL lines; tone only WARNs, above 5 hedges per 1,000 words or with no stance line. Naming a brand ("menyebut merek Anda") and the brand's own judgement or client reports ("menurut penilaian awal", "menurut laporan klien") are not counted as attributions. A FAIL is fixed before delivery. The script counts words; it does not judge. The reviewer still reads every `own` claim against its ID.
