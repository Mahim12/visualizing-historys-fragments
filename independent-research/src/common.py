from pathlib import Path
import hashlib
PROJECT=Path(__file__).resolve().parents[1]
WORKSPACE=PROJECT.parent
PROCESSED=PROJECT/'data'/'processed'
FIGURES=PROJECT/'visualizations'
ARCHIVES=[WORKSPACE/'4nfsu-osfstorage-archive',WORKSPACE/'kjg3c-osfstorage-Ottoman-Constantine-Governors-archive',WORKSPACE/'wrhax-osfstorage-archive']
def source_file(prefix,pattern):
 f=sorted((WORKSPACE/prefix).glob(pattern))
 if not f: raise FileNotFoundError(f'{prefix}/{pattern}')
 return f[0]
def sha256(path):
 h=hashlib.sha256()
 with open(path,'rb') as s:
  for b in iter(lambda:s.read(1024*1024),b''): h.update(b)
 return h.hexdigest()
def ensure_outputs():
 PROCESSED.mkdir(parents=True,exist_ok=True); FIGURES.mkdir(parents=True,exist_ok=True)
