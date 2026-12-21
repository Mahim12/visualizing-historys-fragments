# Independent Historical Research: Ottoman Constantine

This project independently audits and reproduces selected analyses from Ashley R. Sanders, *Visualizing History?s Fragments* (2024), using the three local archives. It focuses on historical interpretation and methodological limits; visualizations summarize evidence but are not the objective.

## Reproduce

From this directory, install `requirements.txt`, then run `python src/inspect_data.py`, `python src/network_analysis.py`, `python src/governor_analysis.py`, `python src/topic_analysis.py`, and `python src/validation.py` in that order. The scripts read the original archives in the parent workspace and write only under this project directory. They do not copy or rewrite source files.

`data/processed/` stores inventories, audits, derived tables, and model outputs. `visualizations/` stores five research figures. `reports/` contains the reproduction, independent findings, historical interpretation, and limitations.

## Main result

The clearest computational contribution is a quantified sensitivity result: the largest network component grows from 39 people in a named-only graph to 76 when referenced people are included and 87 when inferred people are also included. This shows how much the reconstructed social structure depends on inclusion rules. It does not establish that every inferred tie existed or that degree measures historical power. Governor medians also show longer recorded tenures in periods 1 and 3 and shorter ones in periods 2 and 4, but the sequence is already legible in the historical narratives and does not explain its causes. The supplied analyst-labeled topic outputs organize themes in three selected French-language historical accounts. My independent Gensim models often return names and narrative verbs rather than stable historical categories, underscoring that these models do not independently validate events or establish a new historical claim.

The source archives contain scholarly reconstructions, not raw Ottoman registers. The 138-text topic corpus has 46 governor-indexed chunks per source series: Ga?d, Mercier, and Vayssettes. These are secondary narratives, not contemporary administrative records. The governor workbook cites additional works, including al-Anteri, but the full chronicle is not a text series in the topic corpus.

See `data_inventory.md`, `data_dictionary.md`, `methodology_audit.md`, and the reports for provenance and cautions. References: [Sanders (2024)](https://link.springer.com/book/10.1007/978-3-031-46976-3), [Mercier, *Histoire de Constantine* (1903)](https://books.google.com/books?id=V1koAAAAYAAJ), and [Vayssettes, *Histoire de Constantine sous la domination turque* (2002 ed.)](https://biblio.cca-paris.com/index.php?id=9936&lvl=notice_display).
