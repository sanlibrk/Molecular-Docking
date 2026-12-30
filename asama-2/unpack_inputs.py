"""Unpack only packaged research data, verify its checksums."""
import argparse,gzip,hashlib,json,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent
parser=argparse.ArgumentParser();parser.add_argument('--outputs',action='store_true');args=parser.parse_args()
if args.outputs:
 for row in json.loads((ROOT/'archives'/'manifest.json').read_text()):
  path=ROOT/'archives'/row['archive']
  assert hashlib.sha256(path.read_bytes()).hexdigest()==row['sha256'],path
  with zipfile.ZipFile(path) as z:
   for name in z.namelist():
    dest=(ROOT/name).resolve()
    assert dest.is_relative_to(ROOT/'outputs')
   z.extractall(ROOT)
  for file in row['files']:
   p=ROOT/file['path']; assert hashlib.sha256(p.read_bytes()).hexdigest()==file['sha256'],p
else:
 manifest=json.loads((ROOT/'inputs'/'manifest.json').read_text())
 for row in manifest:
  fn=ROOT/'inputs'/row['file'];src=fn.with_suffix(fn.suffix+'.gz')
  if src.exists(): fn.write_bytes(gzip.decompress(src.read_bytes()))
  assert hashlib.sha256(fn.read_bytes()).hexdigest()==row['sha256'],fn
 print(len(manifest),'original input checksums verified')
