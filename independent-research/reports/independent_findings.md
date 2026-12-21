# Independent findings

## 1. Network connectivity depends on who is counted

**Question and importance.** What changes when referenced and inferred people are included? A named-only network can turn a source?s failure to name someone into apparent social absence.

**Evidence and method.** The node table contains 119 named, 38 referenced, and 25 inferred people. I recalculated named-only, named-plus-referenced, and all-person graphs, excluding 12 self-loop placeholders. The supplied degree and betweenness statistics were independently recalculated as a check.

**Finding.** The largest component has 39 people in the named-only graph, 76 when referenced people are added, and 87 with inferred people. References and inference do more than add isolated nodes: they connect substantial parts of the reconstructed structure. All 25 inferred nodes are coded women, making women?s apparent visibility especially dependent on explicitly marked inference. Exact normalized name matching connects only 10 governor records to network nodes; aliases and spelling variation make this crosswalk incomplete, so I do not treat it as a governor influence measure.

**Alternative and limit.** The network is a scholarly reconstruction, not a population register. More links may reflect the research questions and uneven source detail. The result measures the sensitivity of this representation, not a correction factor for historical reality.

## 2. The network is more genealogical than political

**Question and importance.** Are central people politically connected, or central because the edge list records family ties?

**Evidence and method.** Edge wording is retained, with only a broad summary grouping for kinship/marriage, patronage/alliance, and friendship. The 208 ties include 66 son-of, 57 wife-of, 48 daughter-of, and eight client-of ties. The largest degree belongs to Salah Bey (23), followed by Ahmed-El-Kolli (12), then El-Hadj-Ahmed and Ferhat Bey (9 each).

**Finding.** Recorded centrality mostly reflects genealogical and marital connection. Named women such as Oum-Hani and Mebarka each have six ties. The graph can point to people and family clusters for close reading, but degree is not authority.

**Alternative and limit.** Family links may have political importance, but the data lack edge dates and descriptions of resources or influence. Explicit client/alliance labels are sparse. Claims about patronage or political action require checking the cited passages.

## 3. Recorded governor tenure alternates between longer and shorter periods

**Question and importance.** Does succession look similar across the full 1567?1837 span?

**Evidence and method.** The structured workbook supplies 46 governors, four `Historic_Period` codes, tenure estimates, citations, and uncertainty notes. I summarized tenure by period and reconciled the derived CSV against the workbook.

**Finding.** Period sizes are 8, 13, 6, and 19 records. Median tenure is 13.5, 3, 16.5, and 2 years. The last period has many brief tenures and violent exits in the source coding. Across all rows, 16 are coded `Assassinated` and three `Exiled and Assassinated` in `Fate_original`.

**Alternative and limit.** Period boundaries and fate categories are scholarly codings. The workbook contains two internal conflicts between its source-fate and simplified assassination coding; the derived CSV copies those values. The CSV differs from the workbook on ethnicity in three rows and tenure in one row, and most rows lack complete dates. The sequence is consistent with short late-period tenure but cannot establish why it occurred or whether one event caused it.

## 4. Topic models organize themes but do not discover independent event categories

**Question and importance.** Can a model help compare recurring vocabulary across 138 fragments that are cumbersome to read side by side?

**Evidence and method.** The corpus contains 46 fragments per source. I audited supplied outputs, fitted reproducible 4-, 7-, 11-, and 20-topic LDA models, and compared a seven-topic run without the supplied stop list.

**Finding.** The supplied project?s analyst-labeled outputs foreground governance, succession, tribal negotiations, conflict, French conquest/concessions, public works, religion, and women. In my independent Gensim models, top terms often remain dominated by recurrent names and narrative verbs; finer topic terms change with model size and stop-list choice. The models are useful as an index for selecting passages, but the independent topic clusters do not consistently form clear historical categories.

**Alternative and limit.** These topics are already visible in the governor-centered segmentation and conventional reading. The corpus contains retrospective French-language narratives rather than independent primary witnesses. Chunk length, author framing, tokenization, and stop words affect the models.

## Overall answer

The clearest gain is methodological visibility: sensitivity analysis quantifies how network connectivity changes when references and inferred people are included, while period summaries make tenure differences easy to compare. These results improve auditability and help focus close reading. They do not establish a new causal account of Constantine?s institutions or society. Given the available evidence, computational analysis primarily reorganizes and tests patterns already present in historical narratives, with a useful demonstration that data choices change the picture.
