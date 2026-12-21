# Research questions

## 1. How much does the reconstructed social network depend on including unnamed or inferred people?

**Why it matters:** A named-only graph can make silence in the source appear to be social absence.

**Evidence and approach:** Compare named-only, named-plus-referenced, and all-person induced graphs. Exclude isolate self-loops; keep named, referenced, and inferred categories distinct.

**Finding:** Largest-component size rises from 39 to 76 to 87 nodes. Inclusion choices substantially change the represented structure, but do not prove inferred ties.

## 2. How does women?s visibility change with evidence status, and what kinds of ties connect them?

**Why it matters:** Women may be mentioned through kinship without being named, and inference can make that documentary silence visible while also adding uncertainty.

**Evidence and approach:** Compare node counts and degree by gender/evidence status; retain edge labels and separate kinship from patronage and friendship.

**Finding:** 70 of 182 people are coded women: 18 named, 27 referenced, 25 inferred. Named women average 3.06 ties, referenced women 1.89, inferred women 2.20. These are positions in a kinship-heavy reconstruction, not measures of women?s authority.

## 3. How do governor tenure and recorded exits vary across the coded periods?

**Why it matters:** A single average obscures changes in succession and continuity.

**Evidence and approach:** Use the 46-row governor workbook, its four `Historic_Period` values, tenure field, date precision, citations, and notes. Compare medians and reconcile the simplified CSV against the workbook.

**Finding:** Median recorded tenure by periods 1?4 is 13.5, 3, 16.5, and 2 years. The pattern identifies periods for closer reading; it does not explain the causes of succession.

## 4. Can topic models identify themes that are difficult to compare through ordinary reading?

**Why it matters:** Models can help search a large set of governor-indexed texts, but may reproduce author vocabulary and preprocessing decisions.

**Evidence and approach:** Audit supplied topic matrices and key files; fit 4-, 7-, 11-, and 20-topic Gensim LDA models, then compare a seven-topic model with and without the supplied French stop list.

**Finding:** The supplied project?s human-labeled model outputs foreground governance, succession, tribal negotiation, conflict, public works, religion, and women. The independent model?s top terms remain dominated by repeated names and narrative verbs, and change with topic count and stop-word choice. This is useful for passage discovery but does not establish new historical categories.
