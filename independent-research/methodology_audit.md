# Methodology audit

## Network

The edge file contains 220 rows, including 12 self-loops labelled `isolate`. Removing those leaves 208 relationship rows among 182 nodes. Supplied degree values reproduce exactly from the loop-free undirected graph; supplied raw betweenness reproduces within rounding error. This checks the calculation, not the truth of each encoded relationship. The codebook describes directional wording (?son of?, ?wife of?), while the supplied centrality is consistent with an undirected graph. Analysis retains edge labels and reports broad relationship families separately.

The network is mainly genealogical: 66 son-of, 57 wife-of, and 48 daughter-of ties, compared with eight client-of and one allies-with tie. Centrality in this graph reflects recorded connectedness, not power or influence. Edges have no dates, so relationships spanning generations are aggregated into one graph.

Inclusion sensitivity is substantial: the largest component has 39 nodes for named-only, 76 when referenced people are included, and 87 with inferred people. All 25 inferred nodes are coded women. Their inclusion affects the apparent reach of women?s ties. All three categories remain distinct throughout.

## Governors

The structured workbook is treated as the primary analytical table because it includes citations and notes. `GovData.csv` is a derived simplification and is reconciled field by field. The binary `Assassinated`, `Simplest_Fate`, and `Simplified_Fate` fields do not always agree with `Fate_original` or one another; none is silently treated as ground truth. Ethnicity is an author-assigned comparison category, with acknowledged ambiguity around ?Turk,? local origin, and mixed ancestry. Counts describe coding, not population statistics.

All 46 rows have start and end years, but only one has month and day recorded for both endpoints. The workbook notes that disputed dates were sometimes resolved from preceding and succeeding tenures. Period and year-level comparisons are safer than precise duration claims for year-only entries. Very short recorded tenures are shown but interpreted cautiously.

## Text and topic models

The corpus comprises 138 governor-indexed chunks, 46 per source series. Multiple chunks are under 100 characters and total lengths vary considerably. These are three retrospective French-language narratives, not contemporary court or administrative records. A topic model therefore represents the authors? vocabulary and the researcher?s document segmentation and preprocessing.

Supplied 4-, 7-, 11-, and 20-topic matrices contain 138 rows and finite topic shares that sum to approximately one. Some matrices omit filename columns; companion files provide names for some runs. The seven- and twenty-topic key files are headerless, so they must be read without an inferred first-row header.

The independent models use Gensim variational LDA with accent folding, the supplied French stop list, alphabetic tokens of at least three letters, document-frequency filtering (2?92%), a 5,000-word ceiling, fixed seed 17, eight passes, and 40 iterations. Four topic counts (4/7/11/20) test granularity; a second seven-topic run omits the supplied stop list. This is a reproducible comparison, not a bit-for-bit MALLET reproduction. Topic labels summarize top words; no perplexity score is treated as historical validity.

## What computation can and cannot establish

Computation helps count, compare, and expose sensitivity across records that are cumbersome to hold in memory. It cannot correct inherited colonial categories, establish that a relationship or date is true, recover voices absent from sources, infer causation from succession patterns, or turn model clusters into historical actors? categories. Close reading of cited passages remains essential.
