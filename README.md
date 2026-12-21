\# Visualizing History's Fragments

\### An independent computational and historical investigation of Ottoman Constantine



\*\*Exploring how computational methods can help us investigate the people, relationships, political transitions, and historical narratives embedded in fragmented historical records.\*\*



\---



\## About the project



This project is an independent exploration inspired by Ashley R. Sanders's \*Visualizing History's Fragments: A Computational Approach to Humanistic Research\* (2024).



The starting point is a collection of historical research materials concerning Ottoman Constantine (modern-day Constantine, Algeria), including social-network data, governor records, and a corpus used for topic modeling.



Rather than treating these datasets as isolated collections of information, this project explores how they can be examined computationally and interpreted historically.



The central question is:



> \*\*What can we discover about a historical society when we examine its people, relationships, political structures, and written records as interconnected sources of information?\*\*



This is both a reproduction-oriented exercise and an independent investigation. It attempts to understand the original computational methods, evaluate their assumptions, and explore additional questions that the available data might help answer.



\## Visualizations



The following figures were generated as part of the independent analysis.



\### 1. Social networks and relationships



!\[Largest connected component of the social network](independent-research/visualizations/network\_largest\_component.png)



\*The largest connected component of the reconstructed social network. The network provides a way to examine how recorded individuals are connected through relationships represented in the source dataset.\*



!\[Women's visibility in the social network](independent-research/visualizations/women\_network\_visibility.png)



\*An examination of women's representation and visibility in the reconstructed network.\*



\### 2. Political succession and governance



!\[Governor succession timeline](independent-research/visualizations/governor\_succession\_timeline.png)



\*A chronological view of governor succession in Constantine, based on the available governor records.\*



!\[Governor tenure by period](independent-research/visualizations/governor\_tenure\_by\_period.png)



\*An examination of recorded governor tenure across historical periods.\*



\### 3. Textual patterns and topic modeling



!\[Topic model source comparison](independent-research/visualizations/topic\_source\_comparison.png)



\*A comparison of topic-model outputs across textual sources, exploring differences in the distribution of themes.\*



\---



\## Research areas



\### 1. Social network analysis



Historical relationships can be difficult to reconstruct from fragmented records. Social network analysis offers a way to represent individuals as nodes and their recorded relationships as connections.



This investigation examines:



\- Family relationships, including marriage, parentage, and kinship.

\- Patronage, client relationships, and other recorded associations.

\- The structure and connectivity of the reconstructed network.

\- The visibility of women and individuals whose identities are incompletely documented.

\- How inferred individuals affect the overall network structure.



An important distinction is maintained between named individuals, referenced individuals, and inferred individuals. These categories do not carry the same evidentiary weight.



\### 2. Governors and political chronology



The governor dataset provides an opportunity to investigate political succession and administrative continuity.



Questions include:



\- How did governor succession unfold over time?

\- What patterns appear in recorded tenures?

\- Where do dates or identities conflict across records?

\- Can governors be connected to individuals in the social network?

\- What can chronology reveal, and what remains uncertain?



The analysis treats disputed or incomplete dates as historical uncertainties rather than forcing them into a falsely precise timeline.



\### 3. Topic modeling and textual analysis



The project also investigates the available textual corpus and the topic-modeling materials.



The analysis explores:



\- How documents are distributed across sources.

\- Which terms characterize the generated topics.

\- How different topic-model configurations compare.

\- Whether preprocessing choices meaningfully change the results.

\- Whether computationally identified themes correspond to historically meaningful patterns.



Topic models are treated as exploratory tools, not as automatic explanations of historical events or authorial intent.



\---



\## Methodology



The project uses Python to inspect, process, analyze, and visualize the available datasets.



The analytical workflow includes:



1\. \*\*Data inspection:\*\* inventorying source files, examining schemas, and understanding codebooks.

2\. \*\*Data preparation:\*\* cleaning and reconciling records while preserving original data.

3\. \*\*Reproduction:\*\* examining and attempting to reproduce selected analyses from the original research materials.

4\. \*\*Independent analysis:\*\* developing additional questions and testing alternative analytical choices.

5\. \*\*Visualization:\*\* translating computational outputs into figures that can be examined historically.

6\. \*\*Critical evaluation:\*\* documenting uncertainty, methodological assumptions, and limitations.



The emphasis is not simply on producing charts or network diagrams. It is on understanding what the underlying data represents, what computational methods reveal, and what they might obscure.



\## Repository structure



```text

Visualizing-Historys-Fragments/

│

├── independent-research/

│   ├── data/

│   │   └── processed/

│   │

│   ├── notebooks/

│   │

│   ├── reports/

│   │

│   ├── src/

│   │

│   ├── visualizations/

│   │

│   ├── data\_dictionary.md

│   ├── data\_inventory.md

│   ├── methodology\_audit.md

│   ├── research\_questions.md

│   └── requirements.txt

│

├── 4nfsu-osfstorage-archive/

├── kjg3c-osfstorage-Ottoman-Constantine-Governors-archive/

└── wrhax-osfstorage-archive/

```



\### Research documentation



| Document | Description |

|---|---|

| \[Independent findings](independent-research/reports/independent\_findings.md) | Findings from the independent investigation |

| \[Historical interpretation](independent-research/reports/historical\_interpretation.md) | Historical interpretation of the computational outputs |

| \[Original research reproduction](independent-research/reports/original\_research\_reproduction.md) | Reproduction work and comparisons |

| \[Methodology audit](independent-research/methodology\_audit.md) | Evaluation of analytical methods and assumptions |

| \[Limitations](independent-research/reports/limitations.md) | Data and methodological limitations |

| \[Research questions](independent-research/research\_questions.md) | Questions guiding the investigation |

| \[Data inventory](independent-research/data\_inventory.md) | Overview of the available source materials |

| \[Data dictionary](independent-research/data\_dictionary.md) | Description of processed data fields |



\## Tools and technologies



\- \*\*Python\*\* — data inspection, processing, and analysis

\- \*\*Pandas\*\* — tabular data manipulation

\- \*\*Network analysis\*\* — examining relationships and network structure

\- \*\*Topic modeling\*\* — exploratory analysis of historical text

\- \*\*Matplotlib / visualization libraries\*\* — graphical representation of results



See \[`independent-research/requirements.txt`](independent-research/requirements.txt) for the project's Python dependencies.



\## Historical and methodological considerations



Computational representations are not neutral descriptions of the past.



A network diagram can make certain individuals appear central because of how the underlying records were constructed. An inferred relationship is not equivalent to a documented one. A topic model can identify recurring word patterns without necessarily identifying the historical meaning of a text.



For this reason, the project aims to:



\- Distinguish documented, referenced, and inferred individuals.

\- Preserve uncertainty in historical dates and identities.

\- Avoid treating network centrality as direct evidence of historical power.

\- Examine how missing records and uneven documentation affect visibility.

\- Treat topic-model outputs as exploratory rather than definitive.

\- Separate computational observations from historical interpretation.



The objective is to use computation to ask better historical questions, not to replace historical reasoning with numerical outputs.



\## Data and attribution



This investigation builds on research materials associated with Ashley R. Sanders's work on Ottoman Constantine.



Original datasets, codebooks, and topic-model materials are retained separately from the independent analytical outputs in this repository.



Please consult the original research and the associated OSF materials for source attribution, dataset descriptions, and applicable reuse terms. The redistribution status of the original materials should be verified against their source licenses before further redistribution.



\## Project status



This is an ongoing independent research project.



The current repository contains the source materials, analysis scripts, processed datasets, research documentation, and initial visualizations. Analyses and interpretations may change as the data is examined more closely and additional historical context is incorporated.



\---



\*The broader motivation is to explore how information science, computational methods, and historical inquiry can work together to make fragmented records more interpretable — while remaining attentive to the people and stories that those records leave out.\*

