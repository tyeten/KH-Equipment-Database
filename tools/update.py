#!/usr/bin/env python3
"""One-command update: bring a version published in the editor into this repo.

  python tools/update.py                 newest kh-equipment-db*.zip in your Downloads folder
  python tools/update.py <zip>           a specific zip
  python tools/update.py --commit        also commit the result locally (never pushes)
  python tools/update.py --force         import even when the zip is not newer than the repo

Steps: find the zip, show its version and change notes next to the repo's, import it
(tools/equipment_db.py import: replaces data/equipment, adds manuals, checks), then build
(index.html, equipment.json, equipment.js). Deploying to the web (GitHub Pages) is a later
step: push this repo once the site is set up.
"""
import json, pathlib, subprocess, sys, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
import equipment_db  # noqa: E402


def newest_zip():
    zs = sorted((pathlib.Path.home() / 'Downloads').glob('kh-equipment-db*.zip'), key=lambda p: p.stat().st_mtime)
    return zs[-1] if zs else None


def main(a):
    commit, force = '--commit' in a, '--force' in a
    a = [x for x in a if not x.startswith('--')]
    zp = pathlib.Path(a[0]) if a else newest_zip()
    if not zp or not zp.is_file():
        sys.exit('No kh-equipment-db*.zip found. Publish in the editor first, or give the zip path.')
    try:
        with zipfile.ZipFile(zp) as z:
            new = json.loads(z.read('data/equipment/db.json'))
    except (KeyError, zipfile.BadZipFile):
        sys.exit(f'{zp} is not an equipment database zip.')
    cur = equipment_db.head()
    print(f'zip: {zp}\nrepo version {cur["version"]}, zip version {new["version"]}')
    notes = [c for c in new.get('changelog', []) if c['version'] > cur['version']]
    for c in notes:
        print(f'  v{c["version"]} {c.get("date", "")}: ' + ' '.join(c.get('changes', [])))
    if new['version'] <= cur['version'] and not force:
        sys.exit('That zip is not newer than the repo, so nothing changed (use --force to import it anyway).')
    if not equipment_db.import_zip(zp):
        sys.exit('The imported database has problems (above). Review with git diff, fix them, then run build.py.')
    if subprocess.run([sys.executable, '-I', str(ROOT / 'build.py')], cwd=ROOT).returncode:
        sys.exit('Build failed.')
    subprocess.run(['git', 'status', '--short'], cwd=ROOT)
    if commit:
        msg = f'Equipment database version {new["version"]}\n\n' + '\n'.join(f'v{c["version"]}: ' + ' '.join(c.get('changes', [])) for c in notes)
        subprocess.run(['git', 'add', '-A'], cwd=ROOT, check=True)
        subprocess.run(['git', 'commit', '-q', '-m', msg], cwd=ROOT, check=True)
        print('Committed locally (not pushed).')
    else:
        print('Review with git diff, then commit (or run again with --commit).')


if __name__ == '__main__':
    main(sys.argv[1:])
