# Data dictionary

## Network tables

| Field | Source meaning | Audit treatment |
|---|---|---|
| `Id` / `ID` | Node identifier | Integer key |
| `Label` | Name or descriptive reference, often French spelling | Source wording, not a guaranteed unique identity |
| `Arabic Name` | Arabic form where supplied | Missing/unknown retained |
| `Gender` | Source-coded Man/Woman | Historically constructed binary classification |
| `Ethnicity` | Author-coded identity category | Attributed coding, not self-identification |
| `Named` | Named, Referenced, or Inference | Kept as separate evidence statuses |
| `Tribal Affiliation` | Family or tribal affiliation in sources | Missing values not imputed |
| `Source`, `Target`, `Label` | Relationship endpoints and wording | `isolate` self-loops excluded; other labels retained |
| `Degree`, centrality fields | Supplied network statistics | Degree and raw betweenness recalculated with NetworkX |

## Governor workbook

`ConstantineBeys` has 46 rows and 27 fields: source/transliterated/Arabic names; start/end month, day, year; tenure; `Historic_Period`; source fate and simplified fate fields; ethnicity; prior leadership experience; office type; origin; Algerian wife count; family; citations; and notes. `Code Book` defines variables; `Codes` lists original and simplified codes.

The workbook is the analytical source because it includes citations and notes. `GovData.csv` is a derived view with 16 columns and different simplifications. `governor_reconciliation.csv` flags disagreements instead of selecting a value silently.

## Text corpus and model outputs

Corpus filenames follow `<source>-<index>.txt`: 46 indices per source. Model matrices have one row per chunk and one numeric column per topic. Some key files have no header row; some topic matrices lack filename columns. `supplied_topic_output_audit.csv` records matrix size, row sums, finite values, and filename-column availability; `supplied_topic_key_audit.csv` records key-list row counts and whether a header row is present.

## Derived outputs

See headers in `data/processed/*.csv`. Key tables include `network_construction_metrics.csv`, `network_nodes_metrics.csv`, `relationship_type_summary.csv`, `governor_records_processed.csv`, `governor_period_summary.csv`, `governor_reconciliation.csv`, `topic_corpus_document_inventory.csv`, `supplied_topic_output_audit.csv`, and `reproduced_lda_topic_terms.csv`.
