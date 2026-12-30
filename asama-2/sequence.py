"""Actual chickpea sequence comparison; no claim of structure or chickpea docking."""
from study import *
AA=dict(zip('ALA CYS ASP GLU PHE GLY HIS ILE LYS LEU MET ASN PRO GLN ARG SER THR VAL TRP TYR'.split(),'ACDEFGHIKLMNPQRSTVWY'))
MODEL='AF-A0A1S2Y5M5-F1-model_v6.pdb'
def protein_ca(path):
    lines=[l for l in path.read_text().splitlines() if l.startswith('ATOM  ') and l[21]=='A']
    return [(l[17:27].strip(),AA[l[17:20]],xyz(l),float(l[60:66])) for l in lines if l[12:16].strip()=='CA']
def align(a,b):
    # Needleman-Wunsch full dynamic program, match +2, mismatch -1, gap -2.
    n,m=len(a),len(b); score=np.zeros((n+1,m+1),dtype=int);score[:,0]=-2*np.arange(n+1);score[0,:]=-2*np.arange(m+1);trace=np.zeros_like(score); trace[:,0]=1;trace[0,:]=2
    for i in range(1,n+1):
        for j in range(1,m+1):
            opts=(score[i-1,j-1]+(2 if a[i-1]==b[j-1] else -1),score[i-1,j]-2,score[i,j-1]-2)
            trace[i,j]=np.argmax(opts);score[i,j]=max(opts)
    i,j=n,m; pairs=[]; ca=[];cb=[]
    while i or j:
        d=trace[i,j]
        if d==0: pairs.append((i-1,j-1));ca.append(a[i-1]);cb.append(b[j-1]);i-=1;j-=1
        elif d==1:ca.append(a[i-1]);cb.append('-');i-=1
        else:ca.append('-');cb.append(b[j-1]);j-=1
    return pairs[::-1],''.join(ca[::-1]),''.join(cb[::-1])

root=OUT/'chickpea-sequence';root.mkdir(exist_ok=True)
templ=PREP/'3KB0_A8S_q-1'; a=protein_ca(templ/'protein.pdb')
seqA=''.join(x[1] for x in a);seqB=''.join((SRC/'A0A1S2Y5M5.fasta').read_text().splitlines()[1:]);pairs,alnA,alnB=align(seqA,seqB)
ref=Chem.SDMolSupplier(str(templ/'crystal.sdf'),removeHs=True)[0].GetConformer().GetPositions()
lines=[l for l in (templ/'protein.pdb').read_text().splitlines() if l.startswith('ATOM')]
refc=contact(ref,{'protein':np.array([xyz(l) for l in lines]),'residues':[l[17:27].strip() for l in lines]})
rows=[{'template_residue':a[i][0],'template_aa':a[i][1],'chickpea_position':j+1,'chickpea_aa':seqB[j],'identical':a[i][1]==seqB[j],'template_contact_4A':a[i][0] in refc} for i,j in pairs]
rows_to_csv(root/'alignment.csv',rows); (root/'aligned-sequences.txt').write_text(alnA+'\n'+alnB+'\n');poc=[r for r in rows if r['template_contact_4A']]
result={'template':'3KB0 experimentally modeled chain A CA sequence','target':'A0A1S2Y5M5 / XP_004498910.1, predicted protein sequence','template_length_observed':len(seqA),'target_length':len(seqB),'aligned_pairs':len(pairs),'sequence_identity_aligned':sum(r['identical'] for r in rows)/len(rows),'template_contacts':len(refc),'mapped_contact_positions':len(poc),'identical_contact_positions':sum(r['identical'] for r in poc),'contact_identity_aligned':sum(r['identical'] for r in poc)/len(poc),'substituted_contact_positions':[r for r in poc if not r['identical']],'alignment_method':'Needleman-Wunsch, match 2, mismatch -1, gap -2','model_status':'AlphaFold API metadata found; PDB/CIF downloads HTTP 403; RCSB computed structure CIF HTTP 404. Not used, no chickpea docking or 3D inference.'}
dump(root/'summary.json',result);print(result)
