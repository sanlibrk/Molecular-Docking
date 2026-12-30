"""Phase II preregistered PYL2 redocking: native crystal by structure, ABA charge sensitivity, PYV orthogonal ligand."""
import csv, json, hashlib, os, sys, time, subprocess, itertools
from pathlib import Path
from importlib.metadata import version
import numpy as np
import gemmi
from rdkit import Chem
from rdkit.Chem import AllChem
from meeko import MoleculePreparation, PDBQTWriterLegacy
from spyrmsd.rmsd import symmrmsd
from vina import Vina
ROOT=Path(__file__).resolve().parent
SRC=ROOT/'inputs'; OUT=ROOT/'outputs'; PREP=OUT/'prepared'; PREP.mkdir(parents=True,exist_ok=True)
SEEDS=[11,22,33,44]
ARMS=[('3KB0','A8S',-1),('3KB0','A8S',0),('3KDI','A8S',-1),('3KDI','A8S',0),('3NS2','PYV',0)]
BOX=[20.,20.,20.]; EXHAUST=8; MAX_POSES=9; CUTOFF=4.; SUCCESS=2.
def dump(p,x): p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def xyz(l): return [float(l[i:i+8]) for i in (30,38,46)]
def writer(p,m):
    w=Chem.SDWriter(str(p)); w.write(m); w.close()
def rows_to_csv(p,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
def prepare(pdb,lig,q):
    tag=f'{pdb}_{lig}_q{q}'; dest=PREP/tag; dest.mkdir(exist_ok=True)
    lines=(SRC/f'{pdb}.pdb').read_text().splitlines()
    chain=[l for l in lines if l.startswith('ATOM  ') and l[21]=='A']
    byres={}
    for l in chain:
        if l[16]!=' ': byres.setdefault(l[17:27],{}).setdefault(l[16],[]).append(float(l[54:60]))
    chosen={r:max(sorted(v),key=lambda a:np.mean(v[a])) for r,v in byres.items()}
    rec=[l[:16]+' '+l[17:] for l in chain if l[16]==' ' or chosen.get(l[17:27])==l[16]]
    assert len({l[12:27] for l in rec})==len(rec)
    crystal={l[12:16].strip():xyz(l) for l in lines if l.startswith('HETATM') and l[17:20]==lig and l[21]=='A' and l[16] in ' A' and l[76:78].strip() not in ('H','D')}
    assert len(crystal)>0
    (dest/'protein.pdb').write_text('\n'.join(rec+['TER','END'])+'\n')
    runner=Path(os.environ.get('MEEKO_RECEPTOR',str(ROOT/'deps/bin/mk_prepare_receptor.py')))
    if not runner.exists():
        import shutil
        runner=Path(shutil.which('mk_prepare_receptor.py') or '')
    log=subprocess.run([sys.executable,str(runner),'--read_pdb',str(dest/'protein.pdb'),'-p',str(dest/'protein.pdbqt')],capture_output=True,text=True)
    (dest/'receptor.log').write_text(log.stdout+log.stderr)
    if log.returncode: raise RuntimeError(log.stdout+log.stderr)
    table=gemmi.cif.read_file(str(SRC/f'{lig}.cif')).sole_block().find('_chem_comp_atom.',['atom_id','type_symbol','pdbx_model_Cartn_x_ideal','pdbx_model_Cartn_y_ideal','pdbx_model_Cartn_z_ideal'])
    ideal=[(r[0],r[1],np.array([float(t) for t in list(r)[2:]])) for r in table if r[1]!='H']
    base=Chem.SDMolSupplier(str(SRC/f'{lig}_ideal.sdf'),removeHs=True)[0]
    ids=[]
    for i,p in enumerate(base.GetConformer().GetPositions()):
        can=[n for n,s,c in ideal if s.upper()==base.GetAtomWithIdx(i).GetSymbol().upper() and np.linalg.norm(p-c)<.002]
        assert len(can)==1,(i,can); ids.append(can[0])
    assert set(ids)==set(crystal),(set(ids)-set(crystal),set(crystal)-set(ids))
    ref=np.array([crystal[n] for n in ids]); conformer=Chem.Conformer(len(ids)); conformer.Set3D(True)
    for i,p in enumerate(ref): conformer.SetAtomPosition(i,tuple(p))
    refmol=Chem.Mol(base); refmol.RemoveAllConformers(); refmol.AddConformer(conformer)
    writer(dest/'crystal.sdf',refmol)
    ligand=Chem.Mol(base)
    if q==-1:
        acid=ligand.GetSubstructMatches(Chem.MolFromSmarts('[CX3](=[OX1])[OX2H1]')); assert len(acid)==1
        atom=ligand.GetAtomWithIdx(acid[0][2]); atom.SetFormalCharge(-1); atom.SetNumExplicitHs(0); atom.SetNoImplicit(True)
        Chem.SanitizeMol(ligand)
    assert Chem.GetFormalCharge(ligand)==q
    ligand.RemoveAllConformers(); ligand=Chem.AddHs(ligand)
    par=AllChem.ETKDGv3();par.randomSeed=2026
    assert AllChem.EmbedMolecule(ligand,par)==0
    assert AllChem.MMFFOptimizeMolecule(ligand,maxIters=2000)==0
    writer(dest/'input.sdf',ligand)
    setup,=MoleculePreparation().prepare(ligand)
    qt,ok,err=PDBQTWriterLegacy.write_string(setup,add_index_map=True)
    assert ok,err
    (dest/'input.pdbqt').write_text(qt)
    pairs=[]
    for l in qt.splitlines():
        if l.startswith('REMARK INDEX MAP'):
            n=list(map(int,l.split()[3:])); pairs.extend(zip(n[::2],n[1::2]))
    order={i-1:j for i,j in pairs if i<=len(ids)}
    assert len(order)==len(ids) and len(set(order.values()))==len(ids)
    elem=np.array([a.GetAtomicNum() for a in base.GetAtoms()]); adj=Chem.GetAdjacencyMatrix(base)
    prot=np.array([xyz(l) for l in rec if l[76:78].strip() not in ('H','D')])
    residues=[l[17:27].strip() for l in rec if l[76:78].strip() not in ('H','D')]
    center=[round(float(i),3) for i in ref.mean(0)]
    dump(dest/'metadata.json',{'tag':tag,'pdb':pdb,'ligand':lig,'charge':q,'chain':'A','protein_atoms':len(rec),'altloc_choices':chosen,'center_A':center,'heavy_atom_count':len(ids),'atom_ids':ids,'atom_map':order,'elements':elem.tolist(),'adjacency':adj.tolist(),'smiles':Chem.MolToSmiles(Chem.RemoveHs(ligand)),'sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (SRC/f'{pdb}.pdb',SRC/f'{lig}.cif',SRC/f'{lig}_ideal.sdf')}})
    return dict(tag=tag,dir=dest,ref=ref,order=order,elem=elem,adj=adj,protein=prot,residues=residues,center=center,pdb=pdb,ligand=lig,charge=q)
def positions(path,order):
    for block in path.read_text().split('ENDMDL'):
        atoms={int(l[6:11]):xyz(l) for l in block.splitlines() if l.startswith(('ATOM  ','HETATM'))}
        if atoms: yield np.array([atoms[order[i]] for i in range(len(order))])
def contact(p,d):
    distances=np.linalg.norm(d['protein'][:,None,:]-p[None,:,:],axis=2).min(axis=1)
    return {r for r,dist in zip(d['residues'],distances) if dist<=CUTOFF}
def rms(p,d):
    return float(symmrmsd(d['ref'],p,d['elem'],d['elem'],d['adj'],d['adj'],center=False,minimize=False))
def load_prepared(pdb,lig,q):
    tag=f'{pdb}_{lig}_q{q}'; dest=PREP/tag
    meta=json.loads((dest/'metadata.json').read_text())
    for name,digest in meta['sha256'].items(): assert hashlib.sha256((SRC/name).read_bytes()).hexdigest()==digest
    ref=Chem.SDMolSupplier(str(dest/'crystal.sdf'),removeHs=True)[0].GetConformer().GetPositions()
    rec=[l for l in (dest/'protein.pdb').read_text().splitlines() if l.startswith('ATOM')]
    prot=np.array([xyz(l) for l in rec if l[76:78].strip() not in ('H','D')])
    residues=[l[17:27].strip() for l in rec if l[76:78].strip() not in ('H','D')]
    assert len(rec)==meta['protein_atoms'] and len(ref)==meta['heavy_atom_count']
    return dict(tag=tag,dir=dest,ref=ref,order={int(i):int(j) for i,j in meta['atom_map'].items()},elem=np.array(meta['elements']),adj=np.array(meta['adjacency']),protein=prot,residues=residues,center=meta['center_A'],pdb=pdb,ligand=lig,charge=q)
def execute(seed,d):
    tag=d['tag']; refcontacts=contact(d['ref'],d)
    out=OUT/'runs'/tag/str(seed); out.mkdir(parents=True,exist_ok=True)
    v=Vina(sf_name='vina',cpu=1,seed=seed,verbosity=0); v.set_receptor(str(d['dir']/'protein.pdbqt')); v.set_ligand_from_file(str(d['dir']/'input.pdbqt'))
    v.compute_vina_maps(center=d['center'],box_size=BOX,spacing=.375)
    t=time.perf_counter();v.dock(exhaustiveness=EXHAUST,n_poses=MAX_POSES,min_rmsd=1.);seconds=time.perf_counter()-t
    raw=out/'poses.pdbqt';v.write_poses(str(raw),n_poses=MAX_POSES,energy_range=5.,overwrite=True)
    scores=v.energies(n_poses=MAX_POSES,energy_range=5.);ps=list(positions(raw,d['order']))
    assert len(scores)==len(ps)>0
    rows=[]
    for i,(p,e) in enumerate(zip(ps,scores),1):
        c=contact(p,d);rows.append({'arm':tag,'pdb':d['pdb'],'ligand':d['ligand'],'charge':d['charge'],'seed':seed,'rank':i,'score':float(e[0]),'rmsd_A':rms(p,d),'jaccard_4A':len(c&refcontacts)/len(c|refcontacts),'contacts':';'.join(sorted(c)),'reference_contacts':';'.join(sorted(refcontacts))})
    rows_to_csv(out/'metrics.csv',rows)
    top=rows[0];best=min(rows,key=lambda r:r['rmsd_A'])
    result={'arm':tag,'pdb':d['pdb'],'ligand':d['ligand'],'charge':d['charge'],'seed':seed,'n_poses':len(rows),'score_top1':top['score'],'rmsd_top1_A':top['rmsd_A'],'rmsd_best_A':best['rmsd_A'],'best_rank':best['rank'],'jaccard_top1':top['jaccard_4A'],'seconds':seconds}
    return result, rows
def main():
    import argparse
    from concurrent.futures import ProcessPoolExecutor, as_completed
    import multiprocessing
    parser=argparse.ArgumentParser();parser.add_argument('--resume',action='store_true');parser.add_argument('--workers',type=int,default=1);args=parser.parse_args()
    assert 1<=args.workers<=4
    protocol={'seeds':SEEDS,'arms':ARMS,'box_size_A':BOX,'exhaustiveness':EXHAUST,'cpu':1,'spacing_A':.375,'max_poses':MAX_POSES,'min_rmsd_A':1,'energy_range_kcal_mol':5,'success_A':SUCCESS,'contact_A':CUTOFF,'embedding_seed':2026,'score':'vina','timed':'dock() only','software':{m:version(m) for m in ['vina','meeko','rdkit','gemmi','numpy','spyrmsd']},'python':sys.version}
    if args.resume:
        previous=json.loads((OUT/'protocol.json').read_text())
        assert json.loads(json.dumps(protocol))==previous,'resume must preserve parameters'
        prepared=[load_prepared(*arm) for arm in ARMS]
        allrows=list(csv.DictReader((OUT/'pose_metrics.csv').open())); runs=list(csv.DictReader((OUT/'run_summary.csv').open()))
    else:
        dump(OUT/'protocol.json',protocol); prepared=[prepare(*arm) for arm in ARMS];allrows=[];runs=[]
    for d in prepared:
        assert rms(d['ref'],d)<1e-10 and abs(rms(d['ref']+[5,0,0],d)-5)<1e-9
        print('PREPARED',d['tag'],d['center'],flush=True)
    complete={(int(r['seed']),r['arm']) for r in runs}; assert len(complete)==len(runs)
    assert len(allrows)==sum(int(r['n_poses']) for r in runs)
    jobs=[(seed,d) for k,seed in enumerate(SEEDS) for d in (prepared if k%2==0 else prepared[::-1])]
    ordering={(seed,d['tag']):i for i,(seed,d) in enumerate(jobs)}
    jobs=[(seed,d) for seed,d in jobs if (seed,d['tag']) not in complete]
    print('RESUME' if args.resume else 'NEW','complete before start:',len(complete),'remaining:',len(jobs),'workers:',args.workers,flush=True)
    def save(result,rows):
        runs.append(result);allrows.extend(rows)
        runs.sort(key=lambda r:ordering[int(r['seed']),r['arm']]);allrows.sort(key=lambda r:(ordering[int(r['seed']),r['arm']],int(r['rank'])))
        rows_to_csv(OUT/'pose_metrics.csv',allrows);rows_to_csv(OUT/'run_summary.csv',runs)
        print(result['arm'],result['seed'],round(result['rmsd_top1_A'],3),round(result['rmsd_best_A'],3),result['score_top1'],round(result['seconds'],2),flush=True)
    if args.workers==1:
        for seed,d in jobs:save(*execute(seed,d))
    else:
        with ProcessPoolExecutor(max_workers=args.workers,mp_context=multiprocessing.get_context('spawn')) as pool:
            futures=[pool.submit(execute,seed,d) for seed,d in jobs]
            for future in as_completed(futures):save(*future.result())
    assert len(runs)==len(SEEDS)*len(ARMS)
if __name__=='__main__':main()
