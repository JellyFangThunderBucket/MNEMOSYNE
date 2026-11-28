from pathlib import Path
import hashlib, json, zipfile
root = Path(__file__).resolve().parents[1]
ext = root / 'extension'
version = json.loads((ext / 'manifest.json').read_text())['version']
out = root / 'dist'
out.mkdir(exist_ok=True)
zpath = out / f'mnemosyne-{version}-extension.zip'
with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
    for p in sorted(ext.iterdir()):
        if p.is_file():
            z.write(p, p.name)
with zipfile.ZipFile(zpath) as z:
    assert z.testzip() is None and 'manifest.json' in z.namelist()
    assert all('/' not in name for name in z.namelist())
(out / 'SHA256SUMS').write_text(hashlib.sha256(zpath.read_bytes()).hexdigest() + '  ' + zpath.name + '\n')
print(zpath)
