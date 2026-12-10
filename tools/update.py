#!/usr/bin/env python3
"""One-command update: bring a version published in the editor into this repo.

  python tools/update.py                 newest kh-equipment-db*.zip in your Downloads folder
  python tools/update.py <zip>           a specific zip
  python tools/update.py --commit        also commit the result locally (never pushes)
  python tools/update.py --force         import even when the zip is not newer than the repo
  python tools/update.py --deploy        after committing, push to GitHub so GitHub Pages serves the new version

When Publish wrote the new version straight into this folder (Chrome/Edge with the folder connected), there is no zip
to import: update.py sees that data/equipment is newer than the last commit and only checks, builds and commits.

Steps: find the zip, show its version and change notes next to the repo's, import it
(tools/equipment_db.py import: replaces data/equipment, adds manuals, checks), then build
(index.html, equipment.json, equipment.js). --deploy pushes to GitHub (GitHub Pages); it refuses until a
GitHub remote is set up.
"""
import json, pathlib, subprocess, sys, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
import equipment_db  # noqa: E402


def newest_zip():
    zs = sorted((pathlib.Path.home() / 'Downloads').glob('kh-equipment-db*.zip'), key=lambda p: p.stat().st_mtime)
    return zs[-1] if zs else None


def committed_version():
    r = subprocess.run(['git', 'show', 'HEAD:data/equipment/db.json'], cwd=ROOT, capture_output=True, text=True, encoding='utf-8')
    try:
        return json.loads(r.stdout)['version'] if r.returncode == 0 else 0
    except ValueError:
        return 0


def finish(v, notes, commit, deploy):
    if subprocess.run([sys.executable, '-I', str(ROOT / 'build.py')], cwd=ROOT).returncode:
        sys.exit('Build failed.')
    subprocess.run(['git', 'status', '--short'], cwd=ROOT)
    if commit or deploy:
        msg = f'Equipment database version {v}\n\n' + '\n'.join(f'v{c["version"]}: ' + ' '.join(c.get('changes', [])) for c in notes)
        subprocess.run(['git', 'add', '-A'], cwd=ROOT, check=True)
        if subprocess.run(['git', 'diff', '--cached', '--quiet'], cwd=ROOT).returncode:
            subprocess.run(['git', 'commit', '-q', '-m', msg], cwd=ROOT, check=True)
            print('Committed locally.')
        else:
            print('Nothing new to commit.')
    else:
        print('Review with git diff, then commit (or run again with --commit).')
    if deploy:
        if subprocess.run(['git', 'remote', 'get-url', 'origin'], cwd=ROOT, capture_output=True).returncode:
            sys.exit('No GitHub remote (origin) is set up yet, so nothing was deployed. See README: Publishing to GitHub Pages.')
        if subprocess.run(['git', 'push', 'origin', 'HEAD:main'], cwd=ROOT).returncode:
            sys.exit('Push failed; nothing was deployed.')
        print('Pushed. GitHub Pages serves the new version in a minute or two.')


def main(a):
    commit, force, deploy = '--commit' in a, '--force' in a, '--deploy' in a
    a = [x for x in a if not x.startswith('--')]
    cur, was = equipment_db.head(), committed_version()
    if not a and cur['version'] > was:
        print(f'Publish already wrote version {cur["version"]} into this folder (last commit has version {was}).')
        notes = [c for c in cur.get('changelog', []) if c['version'] > was]
        for c in notes:
            print(f'  v{c["version"]} {c.get("date", "")}: ' + ' '.join(c.get('changes', [])))
        equipment_db.write_index()
        if not equipment_db.check():
            sys.exit('The database has problems (above). Fix them, then run this again.')
        return finish(cur['version'], notes, commit, deploy)
    zp = pathlib.Path(a[0]) if a else newest_zip()
    if not zp or not zp.is_file():
        sys.exit('No kh-equipment-db*.zip found. Publish in the editor first, or give the zip path.')
    try:
        with zipfile.ZipFile(zp) as z:
            new = json.loads(z.read('data/equipment/db.json'))
    except (KeyError, zipfile.BadZipFile):
        sys.exit(f'{zp} is not an equipment database zip.')
    print(f'zip: {zp}\nrepo version {cur["version"]}, zip version {new["version"]}')
    notes = [c for c in new.get('changelog', []) if c['version'] > cur['version']]
    for c in notes:
        print(f'  v{c["version"]} {c.get("date", "")}: ' + ' '.join(c.get('changes', [])))
    if new['version'] <= cur['version'] and not force:
        sys.exit('That zip is not newer than the repo, so nothing changed (use --force to import it anyway).')
    if not equipment_db.import_zip(zp):
        sys.exit('The imported database has problems (above). Review with git diff, fix them, then run build.py.')
    finish(new['version'], notes, commit, deploy)


if __name__ == '__main__':
    main(sys.argv[1:])
