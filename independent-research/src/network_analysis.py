import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import networkx as nx
import numpy as np
import pandas as pd
from common import PROCESSED,FIGURES,source_file,ensure_outputs
ensure_outputs()
n=pd.read_csv(source_file('4nfsu-osfstorage-archive','**/OttAlg-Nodes.csv')).fillna('Unknown'); e=pd.read_csv(source_file('4nfsu-osfstorage-archive','**/OttAlg-Edges.csv')).fillna(''); orig=pd.read_csv(source_file('4nfsu-osfstorage-archive','**/Ottoman_Constantine-networkStats-v2.csv'))
n['Id']=n.Id.astype(int); e[['Source','Target']]=e[['Source','Target']].astype(int)
# Self-loops labelled isolate are placeholders, not ordinary relationships.
e=e[(e.Source!=e.Target)&e.Label.str.lower().ne('isolate')].copy(); ids=set(n.Id); e=e[e.Source.isin(ids)&e.Target.isin(ids)]
G=nx.Graph(); G.add_nodes_from(n.Id); G.add_edges_from((r.Source,r.Target,{'label':r.Label}) for r in e.itertuples()); meta=n.set_index('Id')
rows=[]
for title,status in [('all records',['Named','Referenced','Inference']),('named + referenced',['Named','Referenced']),('named only',['Named'])]:
 keep=set(n.loc[n.Named.isin(status),'Id']); g=nx.Graph(); g.add_nodes_from(keep); g.add_edges_from((a,b) for a,b in G.edges if a in keep and b in keep); comps=list(nx.connected_components(g))
 rows.append({'construction':title,'nodes':len(g),'edges':g.number_of_edges(),'isolates':nx.number_of_isolates(g),'components':len(comps),'largest_component_nodes':max(map(len,comps),default=0),'mean_degree':np.mean([d for _,d in g.degree()]),'density':nx.density(g)})
pd.DataFrame(rows).to_csv(PROCESSED/'network_construction_metrics.csv',index=False)
degree=dict(G.degree()); bet=nx.betweenness_centrality(G,normalized=False); compid={}; commid={}
for k,c in enumerate(sorted(nx.connected_components(G),key=len,reverse=True),1):
 for i in c: compid[i]=k
main=G.subgraph(max(nx.connected_components(G),key=len)).copy()
for k,c in enumerate(nx.community.greedy_modularity_communities(main),1):
 for i in c: commid[i]=k
m=n.copy(); m['degree_recomputed']=m.Id.map(degree); m['betweenness_recomputed_raw']=m.Id.map(bet); m['component_rank_by_size']=m.Id.map(compid); m['largest_component_community']=m.Id.map(commid); m.to_csv(PROCESSED/'network_nodes_metrics.csv',index=False)
kin={'son of','wife of','daughter of','brother of','sister of','nephew of','cousin of','grandson of','adopted son of','relative of','engaged to but never wife of','descendant of','son-in-law of'}
polit={'client of','allies with'}
def cat(x):
 x=x.lower().strip()
 return 'kinship / marriage' if x in kin else ('patronage / alliance' if x in polit else ('friendship' if x=='friend of' else 'other / uncoded'))
e['category']=e.Label.map(cat); e['women_in_edge']=[int(meta.loc[a,'Gender']=='Woman')+int(meta.loc[b,'Gender']=='Woman') for a,b in zip(e.Source,e.Target)]
e.groupby(['category','Label']).agg(edges=('Source','size'),edges_with_women=('women_in_edge',lambda x:int((x>0).sum()))).reset_index().to_csv(PROCESSED/'relationship_type_summary.csv',index=False)
o=orig.set_index('Id'); checks=[]
for field,vals in [('Degree',degree),('betweenesscentrality',bet)]:
 ds=[abs(float(o.loc[i,field])-float(vals[i])) for i in G.nodes if i in o.index]; checks.append({'metric':field,'nodes_compared':len(ds),'max_absolute_difference':max(ds),'matches_within_1e-5':sum(x<=1e-5 for x in ds)})
pd.DataFrame(checks).to_csv(PROCESSED/'network_reproduction_check.csv',index=False)
w=m[m.Gender.str.lower().eq('woman')].copy(); w.groupby('Named').agg(women=('Id','size'),mean_degree=('degree_recomputed','mean'),median_degree=('degree_recomputed','median'),connected=('degree_recomputed',lambda x:int((x>0).sum()))).reindex(['Named','Referenced','Inference']).fillna(0).reset_index().to_csv(PROCESSED/'women_network_summary.csv',index=False)
fig,ax=plt.subplots(1,2,figsize=(11,4.5)); order=['Named','Referenced','Inference']; counts=w.Named.value_counts().reindex(order,fill_value=0)
ax[0].bar(order,counts.values,color=['#276FBF','#F29E4C','#8E6C8A']); ax[0].set_title('Women recorded by evidence status'); ax[0].set_ylabel('People in node table')
for i,v in enumerate(counts.values): ax[0].text(i,v+.6,str(v),ha='center')
ax[1].boxplot([w.loc[w.Named.eq(s),'degree_recomputed'] for s in order],tick_labels=order,showfliers=True); ax[1].set_title('Degree among women by evidence status'); ax[1].set_ylabel('Distinct recorded relationships'); fig.suptitle('Women in the reconstructed network by evidence status'); fig.tight_layout(); fig.savefig(FIGURES/'women_network_visibility.png',dpi=180,bbox_inches='tight'); plt.close(fig)
main_nodes=max(nx.connected_components(G),key=len); H=G.subgraph(main_nodes).copy(); pos=nx.spring_layout(H,seed=17,k=.38,iterations=150); colors={'kinship / marriage':'#667788','patronage / alliance':'#E07A5F','friendship':'#81B29A','other / uncoded':'#999999'}
for a,b in H.edges:
 found=e[((e.Source==a)&(e.Target==b))|((e.Source==b)&(e.Target==a))]; H[a][b]['category']=cat(found.iloc[0].Label) if len(found) else 'other / uncoded'
fig,ax=plt.subplots(figsize=(12,10))
for kind,color in colors.items():
 es=[(a,b) for a,b,d in H.edges(data=True) if d['category']==kind]
 if es: nx.draw_networkx_edges(H,pos,edgelist=es,edge_color=color,alpha=.55,width=1.1,ax=ax,label=kind)
nx.draw_networkx_nodes(H,pos,node_color=['#CF5C6C' if meta.loc[i,'Gender']=='Woman' else '#3D78A6' for i in H.nodes],node_size=[18+22*min(degree[i],12) for i in H.nodes],edgecolors='white',linewidths=.35,ax=ax)
leaders=sorted(H.nodes,key=lambda i:degree[i],reverse=True)[:2]; labelids=set(leaders)
nx.draw_networkx_labels(H,pos,labels={i:str(meta.loc[i,'Label']) for i in labelids},font_size=6,ax=ax); ax.set_title(f'Largest connected component ({H.number_of_nodes()} people); node color marks gender'); ax.axis('off'); edge_handles,edge_labels=ax.get_legend_handles_labels(); gender_handles=[Line2D([0],[0],marker='o',color='w',markerfacecolor='#3D78A6',markersize=7,label='Man'),Line2D([0],[0],marker='o',color='w',markerfacecolor='#CF5C6C',markersize=7,label='Woman')]; ax.legend(handles=gender_handles+edge_handles,labels=['Man','Woman']+edge_labels,loc='lower left',fontsize=7,frameon=False,ncol=2); fig.tight_layout(); fig.savefig(FIGURES/'network_largest_component.png',dpi=180,bbox_inches='tight'); plt.close(fig)
print(f'Network: {G.number_of_nodes()} nodes, {G.number_of_edges()} non-loop ties; outputs and two figures written.')
