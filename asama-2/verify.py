"""Independent audit: reads raw PDBQT, enumerates graph automorphisms with NetworkX, no spyrmsd."""
from pathlib import Path
import json,csv,re,math
import networkx as nx
import numpy as np
from rdkit import Chem
R=Path(__file__).resolve().parent; out=R/'outputs'
rows=list(csv.DictReader((out/'pose_metrics.csv').open()))
runs=list(csv.DictReader((out/'run_summary.csv').open()))
protocol=json.loads((out/'protocol.json').read_text())
assert len(runs)==len(protocol['arms'])*len(protocol['seeds'])==20
assert sum(int(r['n_poses']) for r in runs)==len(rows)
def xyz(l): return [float(l[i:i+8]) for i in (30,38,46)]
checks=0; deviations=[]; scoredev=[]; contactdev=[]; aut={}
for run in runs:
 arm=run['arm']; seed=run['seed']; prep=out/'prepared'/arm
 meta=json.loads((prep/'metadata.json').read_text());ref=Chem.SDMolSupplier(str(prep/'crystal.sdf'),removeHs=True)[0].GetConformer().GetPositions()
 graph=nx.Graph();graph.add_nodes_from((i,{'z':z}) for i,z in enumerate(meta['elements']));graph.add_edges_from((i,j) for i,row in enumerate(meta['adjacency']) for j,v in enumerate(row) if j>i and v)
 maps=list(nx.algorithms.isomorphism.GraphMatcher(graph,graph,node_match=lambda a,b:a['z']==b['z']).isomorphisms_iter())
 perm=np.array([[m[i] for i in range(len(ref))] for m in maps]);aut[arm]=len(perm)
 def rms(p):
  return np.min(np.sqrt(np.mean(np.sum((ref[None,:,:]-p[perm])**2,axis=2),axis=1)))
 assert rms(ref)<1e-10 and abs(rms(ref+[5,0,0])-5)<1e-10
 prot={}; 
 for l in (prep/'protein.pdb').read_text().splitlines():
  if l.startswith('ATOM') and l[76:78].strip() not in ('H','D'):prot.setdefault(l[17:27].strip(),[]).append(xyz(l))
 def contacts(p):
  return {r for r,coords in prot.items() if np.min(np.linalg.norm(np.asarray(coords)[:,None,:]-p[None,:,:],axis=2))<=4}
 refc=contacts(ref)
 path=out/'runs'/arm/seed/'poses.pdbqt'
 obs=[x for x in rows if x['arm']==arm and x['seed']==seed];pos=[]
 for model in path.read_text().split('ENDMDL'):
  ats={int(l[6:11]):xyz(l) for l in model.splitlines() if l.startswith(('ATOM  ','HETATM'))}
  if not ats:continue
  energy=float(re.search(r'REMARK VINA RESULT:\s+([-0-9.]+)',model).group(1))
  p=np.array([ats[meta['atom_map'][str(i)]] for i in range(len(ref))]);pos.append((p,energy))
 assert len(pos)==len(obs)==int(run['n_poses'])
 for rank,((p,e),row) in enumerate(zip(pos,obs),1):
  assert int(row['rank'])==rank
  r=float(rms(p));c=contacts(p);jc=len(c&refc)/len(c|refc)
  deviations.append(abs(r-float(row['rmsd_A'])));scoredev.append(abs(e-float(row['score'])));contactdev.append(abs(jc-float(row['jaccard_4A'])))
  assert set(row['contacts'].split(';'))==c and set(row['reference_contacts'].split(';'))==refc
  checks+=1
 assert abs(float(run['rmsd_top1_A'])-float(obs[0]['rmsd_A']))<1e-12
 assert abs(float(run['rmsd_best_A'])-min(float(r['rmsd_A']) for r in obs))<1e-12
assert max(deviations)<1e-10 and max(scoredev)<=.001 and max(contactdev)<1e-10
result={'verified_runs':len(runs),'verified_poses':checks,'independent_max_abs_RMSD_diff_A':max(deviations),'independent_max_abs_score_diff_kcal_mol':max(scoredev),'independent_max_abs_contact_jaccard_diff':max(contactdev),'automorphisms_by_arm':aut,'translation_test':'5 Å displacement -> RMSD 5 Å','status':'PASS'}
(out/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
