"""Extract real seed 11 crystal/top1/best coordinates for the R projection panels."""
from study import *
root=OUT
rows=list(csv.DictReader((root/'pose_metrics.csv').open())); result=[];edges=[]
for pdb,lig,q in ARMS:
 tag=f'{pdb}_{lig}_q{q}'; prep=PREP/tag; meta=json.loads((prep/'metadata.json').read_text())
 ref=Chem.SDMolSupplier(str(prep/'crystal.sdf'),removeHs=True)[0].GetConformer().GetPositions()
 order={int(i):int(j) for i,j in meta['atom_map'].items()}
 ps=list(positions(root/'runs'/tag/'11'/'poses.pdbqt',order)); m=[r for r in rows if r['arm']==tag and int(r['seed'])==11]
 best=min(m,key=lambda r:float(r['rmsd_A'])); ranking=int(best['rank'])
 # common orthonormal crystal-defined projection, no fit of predicted ligands
 U,s,V=np.linalg.svd(ref-ref.mean(0),full_matrices=False); transform=V[:2].T
 for name,coords,rmsd in [('crystal',ref,0),('top1',ps[0],m[0]['rmsd_A']),('best',ps[ranking-1],best['rmsd_A'])]:
  xy=(coords-ref.mean(0))@transform
  result.extend({'arm':tag,'pose':name,'atom_index':i+1,'atom_name':atom,'x':float(a),'y':float(b),'rmsd_A':float(rmsd),'rank':0 if name=='crystal' else 1 if name=='top1' else ranking} for i,((a,b),atom) in enumerate(zip(xy,meta['atom_ids'])))
 for i,row in enumerate(meta['adjacency']):
  for j,e in enumerate(row):
   if j>i and e:edges.append({'arm':tag,'atom_i':i+1,'atom_j':j+1})
rows_to_csv(root/'seed11-projections.csv',result);rows_to_csv(root/'projection-bonds.csv',edges)
