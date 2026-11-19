# RealityCheck annotation guidelines (v1)

You label a claim using **only the passages in its bundle**. Do not use what you know or can look up. If the passages do
not settle the claim, the answer is NEE even if you know the truth.

Each claim gets a sheet row with `pid = CLAIM` (fill `label`, `edge_cases`) and one row per passage
(fill `tier`, `relation`, `decisive`). Use `notes` for anything unusual. Budget about 4 minutes per claim.
These rules are the same ones the S2 verifier applies (`rc/structured.py`, `rc/quantity.py`, `rc/sources.py`).
If you change a rule here, the code must change too.

## Step 1: Read the claim literally and split it into parts

Each separate factual assertion is a part. Judge what the words assert. An implication that is clearly stated
("X causes Y") is a part. An unstated implication is not. Opinion and hype ("amazing", "game-changer") are not parts.

- A **comparison** is one part with two entities: "X lasts twice as long as Y".
- **Several entities or metrics** make one part per (entity, metric) pair. "X and Y both charge in 30 minutes" has two parts.
- A condition stated once ("in everyday use") applies to every part it governs.

For each part, note its **entity** (exact product, model, version, drug and dose, population), **comparator**,
**metric**, **quantity** ("twice", "up to 40%", "at least 10 hours"), **condition** (everyday use, video playback,
in mice, adults over 65) and **time**.

## Step 2: Tier each passage's source

| tier | source |
|---|---|
| 1 | independent test lab, peer-reviewed study, official scientific or regulatory body (WHO, CDC, FDA, NASA, a national statistics office, Notebookcheck, Consumer Reports) |
| 2 | reputable news outlet, professional fact-checker or preprint (Reuters, AP, BBC, The Verge, PolitiFact, arXiv/medRxiv) |
| 3 | the manufacturer, company or anyone with a stake in the claim (press release, marketing page, company blog, the claim's own speaker) |
| 4 | forum, social media, personal blog, anonymous or unknown source |

- Use the site list in `rc/sources.py` when the site is listed there.
- A maker writing about its own product is tier 3 even on a news-style page (e.g. `news.samsung.com` on a Galaxy claim).
- If an AVeriTeC passage's source is an archive link, judge the original site inside the link.
- Tier 1 and 2 are **reliable**. Tier 3 and 4 never decide a label on their own.

## Step 3: Give each passage a relation to the claim

**Relevance comes before reliability.** A tier-1 study about a different product, dose or population is
`not_applicable`, however good the study is.

| relation | when |
|---|---|
| `supports` | the passage speaks to a part **as stated** (same entity/version, comparator, metric, condition, time) and agrees |
| `refutes` | the passage speaks to a part as stated and contradicts it, including a passage that quotes the claim in order to reject it |
| `not_applicable` | on topic, but about a different entity, version, comparator, metric, condition or period; a best case ("up to 2x") for a typical claim; or it takes no position |
| `irrelevant` | shares keywords but is not about the claim's subject |

If a passage supports one part and refutes another, use `refutes`.

**Numbers** (the same rules as `rc/quantity.py`):
- Comparisons are judged on the claimed change. "Twice as long" means +100%, so a like-for-like measurement within
  10% of that change (+90% to +110%) **supports** the claim. +40% **refutes** it.
- "About" or "roughly" doubles the tolerance to 20%.
- "At least X" is supported by any value ≥ 0.9·X.
- A best case ("up to 2x") is `not_applicable` to a typical claim. A claimed maximum ("up to 2x") is checked only against a measured maximum.
- A comparison needs evidence about **both** entities under the same condition. A number for X alone is `not_applicable`.

## Step 4: Decide the label

Apply these in order, using only `supports` / `refutes` passages. "Strong" means the passage states the result
directly, not by hint or hedge. **One outlet counts once**: syndicated copies of the same article are one source.

1. If some part is refuted by a strong, reliable passage, and no reliable passage at least one year newer
   supports that part, the label is **Refuted**.
2. If some part has strong, reliable passages on both sides, and neither side is at least one year newer than the
   other, the label is **Conflicting**. A reliable source against only unreliable ones is not a conflict: the
   reliable side wins.
3. If every part is supported by a reliable passage, the label is **Supported**.
4. Otherwise the label is **NEE**. This covers:
   - no applicable evidence;
   - only tier 3 or 4 support, however many sources;
   - only mismatched evidence;
   - partial support (one part supported, another unaddressed);
   - weak evidence on both sides.

Newer evidence wins only when both passages carry dates and the newer one is at least a calendar year later.

## Step 5: Mark decisive passages

`decisive = y` for the passages your label rests on:
- Supported or Refuted: the reliable passages that support or refute.
- Conflicting: the reliable passages on both sides.
- NEE: mark no passage decisive.

## Step 6: Tag edge cases (claim row, separated by `;`, leave blank if none)

| tag | when |
|---|---|
| `condition_mismatch` | evidence measured under a different condition (lab vs real-world, in mice vs humans) |
| `entity_version_mismatch` | evidence about a previous model, different dose, related product |
| `quantity_mismatch` | different quantity, or "up to" vs typical |
| `partial_support` | a multi-part claim where only some parts are supported |
| `conflict_equal_tier` | reliable sources on both sides |
| `conflict_mixed_tier` | a reliable source on one side, an unreliable one on the other |
| `low_reliability_only` | the only support or refutation is from tier 3 or 4 |
| `topical_distractor` | a passage that shares keywords but says nothing about the claim |
| `outdated_evidence` | a finding superseded by a newer one in the bundle |
| `comparison` | the claim compares two entities |
| `multi_part` | the claim has two or more checkable parts |

## Worked example

Claim: "The new Phone X battery lasts twice as long as the Phone W battery in everyday use."

| pid | passage | tier | relation | decisive |
|---|---|---|---|---|
| P1 | Notebookcheck: Phone X lasted 40% longer than Phone W in continuous video playback. | 1 | not_applicable (condition: video playback, not everyday use) | n |
| P2 | phonex.com: "up to 2x the battery life of Phone W". | 3 | not_applicable (best case, and the maker) | n |
| P3 | Review of Phone W: all-day battery. | 2 | not_applicable (no comparison with Phone X) | n |

Label: **NEE**. Edge cases: `condition_mismatch; quantity_mismatch; low_reliability_only; comparison`.
If P1 had measured +40% **in everyday use**, P1 would be `refutes` and decisive, and the label would be **Refuted**.
If it had measured +95%, it would be `supports` and the label **Supported**.

## Disagreements

The adjudicator resolves each disagreement in `disagreements.csv` (`final` column) by re-applying these steps, and
writes any rule clarification into this document as a numbered note, so later claims follow it.
