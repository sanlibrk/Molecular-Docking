"""Archive each actual experiment arm, retaining the original raw files and paths."""
from pathlib import Path
import json,hashlib,zipfile,csv
P=Path(__file__).resolve().parent; a=P/'archives';a.mkdir(exist_ok=True)
runs=list(csv.DictReader((P/'outputs/run_summary.csv').open()));assert len(runs)==20
arms=sorted({r['arm'] for r in runs});manifest=[]
for arm in arms:
 files=list((P/'outputs/prepared'/arm).rglob('*'))+list((P/'outputs/runs'/arm).rglob('*'))
 files=[p for p in sorted(files) if p.is_file()]
 assert len([p for p in files if p.name=='poses.pdbqt'])==4
 dest=a/(arm+'.zip')
 with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for p in files:z.write(p,p.relative_to(P))
 with zipfile.ZipFile(dest) as z:
  assert z.testzip() is None
 manifest.append({'archive':dest.name,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'files':[{'path':str(p.relative_to(P)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in files]})
(a/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(len(arms),'arm archives verified;',sum(len(m['files']) for m in manifest),'original source/result files')
