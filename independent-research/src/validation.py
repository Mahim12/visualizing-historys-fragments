from pathlib import Path
import pandas as pd
from common import ARCHIVES,PROCESSED,FIGURES,sha256
errors=[]; inv=pd.read_csv(PROCESSED/'archive_inventory.csv'); now=[]
for archive in ARCHIVES:
 for p in sorted(archive.rglob('*')):
  if p.is_file(): now.append((archive.name,str(p.relative_to(archive)).replace('\\','/'),p.stat().st_size,sha256(p)))
expected=set(zip(inv.archive,inv.relative_path,inv.bytes,inv.sha256))
if expected!=set(now): errors.append('Original archive file inventory/hash changed.')
for name in ['network_construction_metrics.csv','network_nodes_metrics.csv','relationship_type_summary.csv','network_reproduction_check.csv','women_network_summary.csv','governor_records_processed.csv','governor_period_summary.csv','governor_reconciliation.csv','governor_network_exact_matches.csv','topic_corpus_document_inventory.csv','topic_corpus_source_stats.csv','supplied_topic_output_audit.csv','supplied_topic_key_audit.csv','reproduced_lda_topic_terms.csv','topic_preprocessing_sensitivity.csv']:
 p=PROCESSED/name
 if not p.is_file() or p.stat().st_size==0: errors.append(f'Missing/empty output: {name}')
for p in PROCESSED.glob('reproduced_lda_*_document_topics.csv'):
 if len(pd.read_csv(p))!=138: errors.append(f'{p.name}: expected 138 document rows')
for name in ['network_largest_component.png','women_network_visibility.png','governor_succession_timeline.png','governor_tenure_by_period.png','topic_source_comparison.png']:
 p=FIGURES/name
 if not p.is_file() or p.stat().st_size<1000: errors.append(f'Missing/implausible figure: {name}')
project=Path(__file__).resolve().parents[1]
for p in [project/'README.md',project/'data_inventory.md',project/'data_dictionary.md',project/'research_questions.md',project/'methodology_audit.md',*sorted((project/'reports').glob('*.md'))]:
 if not p.is_file() or p.stat().st_size<500: errors.append(f'Missing/incomplete report: {p.name}')
if errors:
 print('VALIDATION FAILED')
 for x in errors: print('-',x)
 raise SystemExit(1)
print(f'VALIDATION PASSED: {len(inv)} originals unchanged; {len(list(PROCESSED.glob("*.csv")))} processed CSVs; {len(list(FIGURES.glob("*.png")))} figures; required reports present.')
