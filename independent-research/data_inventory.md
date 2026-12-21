# Data inventory and provenance

The inventory script recursively records file path, extension, size, and SHA-256 for all three supplied archives in `data/processed/archive_inventory.csv`. `src/validation.py` uses the manifest to confirm that source files remain unchanged. Originals are not copied into this project.

## Archive contents

| Archive | Relevant contents | Research use |
|---|---|---|
| `4nfsu-osfstorage-archive` | `OttAlg-Nodes.csv` (182 rows, 8 fields); `OttAlg-Edges.csv` (220 rows, 5 fields); node-level statistics (182 rows); CSV and Excel codebooks | Network construction, evidence-status audit, relationship classifications, centrality reproduction |
| `kjg3c-osfstorage-Ottoman-Constantine-Governors-archive` | Governor workbook (46 rows in `ConstantineBeys`, codebook and codes sheets); `GovData.csv` (46 rows); codebook and codes CSVs | Succession, tenure, period coding, ethnicity/fate/family fields, reconciliation |
| `wrhax-osfstorage-archive` | 138 text chunks (46 each for `gaid`, `mercier`, `vay2002`); French stop list; governor-name index workbook; 4-, 7-, 11-, and 20-topic outputs, key lists, compressed topic states | Corpus provenance, output audit, independent LDA reproduction and preprocessing sensitivity |

The full recursive inventory is machine-readable. Workbook sheets are `ConstantineBeys`, `Code Book`, `Codes`; `CodeBook-Nodes`, `CodeBook-Edges`; and the one-sheet governor-name index.

## Provenance and historical period

The governor table covers 46 records from 1567 through 1837. The network is a reconstructed set of people and relationships, not a census or a contemporaneous register. Its codebook says names and identity fields derive from French and Algerian sources; some identities are inferred. Edge labels include kinship, marriage, patronage, friendship, and alliance, plus 12 self-loop rows labelled `isolate`.

The text files are one indexed chunk per governor per source series. Project materials identify Ga?d?s chronicle (related literature identifies it as a 1978 Algerian historical account), Ernest Mercier?s *Histoire de Constantine* (1903), and Eug?ne Vayssettes?s *Histoire de Constantine sous la domination turque* (a 19th-century account reissued in 2002). Vayssettes?s title covers 1517?1837; the indexed corpus has 46 chunks corresponding to the governor sequence. These texts are retrospective histories in French, not primary administrative records. Individual fragments vary sharply in length; some contain only a heading or a few words.

## Missingness and uncertainty

All 46 governor rows have start and end years, but month and day are missing for most endpoints. Tenure precision for year-only entries is limited, and some dates are reconciled from neighboring reigns as the codebook notes. Ethnicity, family links, prior office, spouse counts, and fate are not uniformly known. `unknown`, blank, and disputed are not interchangeable.

Each source series has multiple chunks under 100 characters. All 138 are retained to match the supplied segmentation, but short fragments and unequal text lengths weaken comparisons at document level.
