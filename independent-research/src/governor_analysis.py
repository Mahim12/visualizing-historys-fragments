import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import re, unicodedata
from common import PROCESSED,FIGURES,source_file,ensure_outputs
ensure_outputs()
wb=source_file('kjg3c-osfstorage-Ottoman-Constantine-Governors-archive','**/Constantine_Governors-Data.xlsx'); df=pd.read_excel(wb,sheet_name='ConstantineBeys')
df['Name_clean']=df['Name in Sources'].fillna('').astype(str).str.strip()
for c in ['Start-Year','End-Year','Tenure (Years)']: df[c]=pd.to_numeric(df[c],errors='coerce')
for c in ['Start-Month','Start-Day','End-Month','End-Day']: df[c+'_recorded']=df[c].notna()
df['full_calendar_dates_recorded']=df[['Start-Month','Start-Day','End-Month','End-Day']].notna().all(axis=1); df['sequence']=np.arange(1,len(df)+1)
df.to_csv(PROCESSED/'governor_records_processed.csv',index=False)
period=df.groupby('Historic_Period').agg(governors=('Name_clean','size'),first_start_year=('Start-Year','min'),last_end_year=('End-Year','max'),median_tenure_years=('Tenure (Years)','median'),mean_tenure_years=('Tenure (Years)','mean'),minimum_tenure_years=('Tenure (Years)','min'),maximum_tenure_years=('Tenure (Years)','max'),fully_dated_rows=('full_calendar_dates_recorded','sum')).reset_index(); period.to_csv(PROCESSED/'governor_period_summary.csv',index=False)
flat=pd.read_csv(source_file('kjg3c-osfstorage-Ottoman-Constantine-Governors-archive','**/GovData.csv'))
r=pd.DataFrame({'sequence':np.arange(1,len(df)+1),'name':df.Name_clean,'workbook_fate':df.Fate_original.astype(str).str.strip(),'csv_fate':flat.Fate_original.astype(str).str.strip(),'workbook_assassinated':df.Assassinated.astype(str).str.strip(),'csv_assassinated':flat.Assassinated.astype(str).str.strip(),'workbook_simplest_fate':df.Simplest_Fate.astype(str).str.strip(),'csv_simplest_fate':flat.Simplest_Fate.astype(str).str.strip(),'workbook_simplified_fate':df.Simplified_Fate.astype(str).str.strip(),'csv_simplified_fate':flat.Simplified_Fate.astype(str).str.strip(),'workbook_ethnicity':df.Ethnicity.astype(str).str.strip(),'csv_ethnicity':flat.Ethnicity.astype(str).str.strip(),'workbook_tenure':df['Tenure (Years)'],'csv_tenure':pd.to_numeric(flat['Tenure-Years'],errors='coerce')})
for key,left,right in [('fate','workbook_fate','csv_fate'),('assassinated','workbook_assassinated','csv_assassinated'),('simplest_fate','workbook_simplest_fate','csv_simplest_fate'),('simplified_fate','workbook_simplified_fate','csv_simplified_fate'),('ethnicity','workbook_ethnicity','csv_ethnicity')]: r[key+'_mismatch']=r[left].str.casefold()!=r[right].str.casefold()
r['source_fate_vs_binary_conflict']=r.workbook_fate.str.casefold().str.contains('assassinated',regex=False)!=r.workbook_assassinated.str.casefold().eq('assassinated')
r['assassinated_vs_simplest_conflict']=r.workbook_fate.str.casefold().str.contains('assassinated',regex=False)&r.workbook_simplest_fate.str.casefold().eq('non-violent fate')
r['tenure_mismatch']=(r.workbook_tenure-r.csv_tenure).abs()>.02; r.to_csv(PROCESSED/'governor_reconciliation.csv',index=False)
def norm(x): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',str(x)).encode('ascii','ignore').decode().lower())
nodes=pd.read_csv(source_file('4nfsu-osfstorage-archive','**/OttAlg-Nodes.csv')); netmetrics=pd.read_csv(PROCESSED/'network_nodes_metrics.csv').set_index('Id'); labels={}
for x in nodes.itertuples(): labels.setdefault(norm(x.Label),[]).append(x)
matches=[]
for row in df.itertuples():
 name=getattr(row,'Name_clean');
 for person in labels.get(norm(name),[]): matches.append({'governor_name':name,'network_id':person.Id,'network_label':person.Label,'network_gender':person.Gender,'network_evidence_status':person.Named,'network_degree':int(netmetrics.loc[person.Id,'degree_recomputed']),'network_betweenness_raw':float(netmetrics.loc[person.Id,'betweenness_recomputed_raw']),'match_rule':'normalized exact string'})
pd.DataFrame(matches,columns=['governor_name','network_id','network_label','network_gender','network_evidence_status','network_degree','network_betweenness_raw','match_rule']).to_csv(PROCESSED/'governor_network_exact_matches.csv',index=False)
# Source year fields are plotted as intervals; blank month/day precision is not fabricated.
fig,ax=plt.subplots(figsize=(13,14)); colors={1:'#3D5A80',2:'#98C1D9',3:'#EE6C4D',4:'#293241'}
for y,(_,row) in enumerate(df.iterrows()): ax.barh(y,max(row['End-Year']-row['Start-Year'],.025),left=row['Start-Year'],color=colors.get(row['Historic_Period'],'#777'),height=.72)
ax.set_yticks(range(len(df))); ax.set_yticklabels(df.Name_clean,fontsize=5.6); ax.invert_yaxis(); ax.set_xlabel('Recorded year (workbook start and end years)'); ax.set_title('Governor succession intervals; colors reproduce the workbook period coding')
for p,c in colors.items(): ax.barh([],[],color=c,label=f'Period {p}')
ax.legend(loc='lower right',fontsize=8,frameon=False); fig.tight_layout(); fig.savefig(FIGURES/'governor_succession_timeline.png',dpi=180,bbox_inches='tight'); plt.close(fig)
fig,ax=plt.subplots(figsize=(8,5)); order=sorted(df.Historic_Period.dropna().unique()); ax.boxplot([df.loc[df.Historic_Period.eq(p),'Tenure (Years)'].dropna() for p in order],tick_labels=[f'Period {int(p)}' for p in order],showfliers=True)
for x,p in enumerate(order,1):
 v=df.loc[df.Historic_Period.eq(p),'Tenure (Years)'].dropna().to_numpy(); ax.scatter(np.random.default_rng(int(p)).normal(x,.045,len(v)),v,s=18,alpha=.65,color='#2B6F77')
ax.set_ylabel('Recorded tenure (years)'); ax.set_title('Tenure varies sharply across coded periods'); fig.tight_layout(); fig.savefig(FIGURES/'governor_tenure_by_period.png',dpi=180,bbox_inches='tight'); plt.close(fig)
print(f'Governors: {len(df)} rows; {int(df.full_calendar_dates_recorded.sum())} have month and day for both endpoints; outputs written.')
