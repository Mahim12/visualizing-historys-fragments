import pandas as pd
from common import ARCHIVES,PROCESSED,sha256,ensure_outputs
ensure_outputs(); rows=[]
for archive in ARCHIVES:
 if not archive.is_dir(): raise FileNotFoundError(archive)
 for p in sorted(archive.rglob('*')):
  if p.is_file(): rows.append({'archive':archive.name,'relative_path':str(p.relative_to(archive)).replace('\\','/'),'extension':p.suffix.lower(),'bytes':p.stat().st_size,'sha256':sha256(p)})
pd.DataFrame(rows).to_csv(PROCESSED/'archive_inventory.csv',index=False)
print(f'Inventoried {len(rows)} files across {len(ARCHIVES)} archives; source hashes recorded.')
