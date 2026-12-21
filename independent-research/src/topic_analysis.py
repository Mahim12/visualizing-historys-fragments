import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import re, unicodedata
from gensim.corpora import Dictionary
from gensim.models import LdaModel
from common import PROCESSED,FIGURES,source_file,ensure_outputs
ensure_outputs(); folder=source_file('wrhax-osfstorage-archive','**/Topic Modeling Corpus/gaid-00.txt').parent
texts=[]; rows=[]
for p in sorted(folder.glob('*.txt')):
 raw=p.read_text(encoding='utf-8',errors='replace'); src,num=p.stem.rsplit('-',1)
 rows.append({'document':p.name,'source_key':src,'index':int(num),'characters':len(raw),'nonspace_characters':len(re.sub(r'\s+','',raw)),'word_count_whitespace':len(raw.split()),'short_under_100_chars':len(raw.strip())<100}); texts.append(raw)
docs=pd.DataFrame(rows); docs['source_key']=pd.Categorical(docs.source_key,categories=['gaid','mercier','vay2002'],ordered=True); docs.to_csv(PROCESSED/'topic_corpus_document_inventory.csv',index=False)
pd.DataFrame([
 {'source_key':'gaid','author':'Mouloud Gaid','work':'Chroniques des beys de Constantine','publication_context':'20th-century Algerian historical account; project literature identifies Ga?d (1978)','source_type':'secondary historical narrative'},
 {'source_key':'mercier','author':'Ernest Mercier','work':'Histoire de Constantine','publication_context':'French-language local history, 1903','source_type':'secondary historical narrative'},
 {'source_key':'vay2002','author':'Eug?ne Vayssettes','work':'Histoire de Constantine sous la domination turque, 1517-1837','publication_context':'19th-century account, reissued by Bouch?ne in 2002','source_type':'secondary historical narrative'}]).to_csv(PROCESSED/'topic_corpus_source_metadata.csv',index=False)
docs.groupby('source_key',observed=False).agg(documents=('document','size'),total_characters=('characters','sum'),median_characters=('characters','median'),minimum_characters=('characters','min'),short_under_100=('short_under_100_chars','sum')).reset_index().to_csv(PROCESSED/'topic_corpus_source_stats.csv',index=False)
stopraw=source_file('wrhax-osfstorage-archive','**/fr-stop-oa.txt').read_text(encoding='utf-8',errors='replace')
def fold(s): return unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
stops={fold(w) for w in re.findall(r'[^\s,;]+',stopraw) if len(fold(w))>=2}
def tokenize(raw,stopset):
 words=re.findall(r'[a-z]{3,}',fold(raw))
 return [w for w in words if w not in stopset]
tokens=[tokenize(t,stops) for t in texts]
def fit_model(k, corpus_tokens, seed=17):
 dictionary=Dictionary(corpus_tokens); dictionary.filter_extremes(no_below=2,no_above=.92,keep_n=5000)
 bow=[dictionary.doc2bow(doc) for doc in corpus_tokens]
 lda=LdaModel(corpus=bow,id2word=dictionary,num_topics=k,random_state=seed,passes=8,iterations=40,chunksize=128,alpha='symmetric',eta='symmetric',minimum_probability=0.0,eval_every=None)
 theta=np.zeros((len(bow),k))
 for i,row in enumerate(bow):
  for tid,prob in lda.get_document_topics(row,minimum_probability=0.0): theta[i,tid]=prob
 return lda,dictionary,bow,theta
models={}; topicrows=[]
for k in [4,7,11,20]:
 lda,dictionary,bow,theta=fit_model(k,tokens); models[k]=(lda,dictionary,bow,theta)
 for tid in range(k): topicrows.append({'topics':k,'topic_id':tid,'top_terms':' '.join(w for w,_ in lda.show_topic(tid,topn=12))})
 out=docs[['document','source_key','index']].copy()
 for tid in range(k): out[f'topic_{tid}']=theta[:,tid]
 out['dominant_topic']=theta.argmax(axis=1); out.to_csv(PROCESSED/f'reproduced_lda_{k}_document_topics.csv',index=False)
pd.DataFrame(topicrows).to_csv(PROCESSED/'reproduced_lda_topic_terms.csv',index=False)
shares=[]
for tid in range(4):
 for src in ['gaid','mercier','vay2002']:
  mask=docs.source_key.astype(str).eq(src).to_numpy(); shares.append({'topics':4,'topic_id':tid,'source_key':src,'mean_document_topic_share':models[4][3][mask,tid].mean(),'documents':int(mask.sum())})
shares=pd.DataFrame(shares); shares.to_csv(PROCESSED/'reproduced_lda_4_source_shares.csv',index=False)
outdir=source_file('wrhax-osfstorage-archive','**/Topic Models - Output Files/oa4-doc-topics.csv').parent; audit=[]
for p in sorted(outdir.glob('*doc-topics*.csv')):
 d=pd.read_csv(p); num=d.select_dtypes(include=[np.number]); sums=num.sum(axis=1); audit.append({'file':p.name,'documents':len(d),'topic_columns':num.shape[1],'min_row_sum':sums.min(),'max_row_sum':sums.max(),'nonfinite_values':int((~np.isfinite(num.to_numpy())).sum()),'has_filename_column':any('doc' in str(c).lower() or 'name' in str(c).lower() for c in d.columns)})
pd.DataFrame(audit).to_csv(PROCESSED/'supplied_topic_output_audit.csv',index=False)
keyaudit=[]
for p in sorted(outdir.glob('*keys.csv')):
 d=pd.read_csv(p,header=None,dtype=str,keep_default_na=False)
 first=d.iloc[0,0].strip().lower() if len(d) else ''
 header=first in {'topic_number','topic-num'}
 keyaudit.append({'file':p.name,'topic_rows':len(d)-int(header),'header_row_present':header,'columns':d.shape[1]})
pd.DataFrame(keyaudit).to_csv(PROCESSED/'supplied_topic_key_audit.csv',index=False)
# Sensitivity: refit seven topics without the supplied custom French stop list.
alt,altdict,altbow,alttheta=fit_model(7,[tokenize(t,set()) for t in texts])
rows=[]
for name,model in [('7 topics; no supplied stop list',alt),('7 topics; supplied French stop list',models[7][0])]:
 for tid in range(7): rows.append({'model':name,'topic_id':tid,'top_terms':' '.join(w for w,_ in model.show_topic(tid,topn=12))})
pd.DataFrame(rows).to_csv(PROCESSED/'topic_preprocessing_sensitivity.csv',index=False)
fig,ax=plt.subplots(figsize=(11,5))
topics4=pd.DataFrame(topicrows)
words=topics4[topics4.topics.eq(4)].set_index('topic_id').top_terms
mat=shares.pivot(index='source_key',columns='topic_id',values='mean_document_topic_share').reindex(['gaid','mercier','vay2002'])
mat.plot(kind='bar',stacked=True,ax=ax,colormap='Set2',width=.7)
ax.set_xticklabels(['Gaid','Mercier','Vayssettes (2002 ed.)'],rotation=0)
ax.set_ylabel('Mean topic proportion per governor-indexed chunk')
ax.set_title('Independent four-topic model: source averages for name-heavy clusters')
legend_labels=['Topic '+str(i)+': '+' / '.join(words.loc[i].split()[:3]) for i in mat.columns]
ax.legend(legend_labels,fontsize=7,loc='upper left',bbox_to_anchor=(1.01,1))
fig.tight_layout(); fig.savefig(FIGURES/'topic_source_comparison.png',dpi=180,bbox_inches='tight'); plt.close(fig)
print(f'Topics: {len(docs)} texts; fitted 4/7/11/20-topic gensim LDA and preprocessing alternative.')
