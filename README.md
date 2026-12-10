# KH Equipment Database

The master list of equipment models for [KH Builder](../KH-Builder): every model a Kingdom Hall can place in its setup, with its jacks, image and manuals. KH Builder reads the published version of this database and never writes to it; each hall keeps its own copies of the models it uses.

## What is here

| Path | What it is |
|---|---|
| `src/app.html` | The database editor (single-file vanilla HTML/CSS/JS). Edit this, then build. |
| `index.html` | Built editor: open it in a browser (or serve the repo). Read-only until you turn on **Admin mode**. |
| `equipment.json` | Built, published database (images as data URLs). |
| `equipment.js` | The same, as a script that sets `window.KH_EQUIPMENT_DB`. KH Builder loads this one, because a script tag also works when KH Builder is opened from a file. |
| `data/equipment/` | The database: `db.json` + one JSON file per model (see its README). |
| `manuals/` | Manuals and spec sheets per model (see its README). |
| `tools/update.py` | One command after Publish: import the newest zip from Downloads, rebuild, optionally commit. |
| `tools/equipment_db.py` | `check`, `index`, `import <zip>`, `split`. |
| `tools/fetch_manuals.py` | Downloads linked manuals into `manuals/` and rebuilds `manuals/index.json`. |
| `build.py` | Checks the database, then writes `index.html`, `equipment.json`, `equipment.js`. |

## Editing and publishing

1. Open `index.html`, turn on **Admin mode**, edit models (drafts stay in this browser).
2. **Publish** on the database page. In Chrome or Edge, connect this folder once (**Choose folder** on the Publish card): Publish then writes the new version straight into it (`data/equipment`, `manuals`, `equipment.js`, `equipment.json`), and KH Builder on this computer sees it right away. In other browsers `kh-equipment-db.zip` downloads instead. KH Builder opened from file:// in the same browser also reads the editor's published version directly.
3. `python tools/update.py --commit`: if Publish wrote into the folder, it checks, rebuilds and commits; otherwise it imports the newest `kh-equipment-db*.zip` from Downloads (refuses one that isn't newer) first. Without `--commit` it stops so you can review `git diff`. (By hand: `python tools/equipment_db.py import <zip>`, then `python build.py`.)
4. `python tools/update.py --deploy`: the same, then pushes to GitHub so GitHub Pages serves the new version. KH Builder checks for new versions while it is open and shows a red **Equipment database update needed** bar; halls whose models changed see **Update available**.

## Publishing to GitHub Pages (not set up yet)

1. Create the GitHub repo `tyeten/KH-Equipment-Database` and add it: `git remote add origin https://github.com/tyeten/KH-Equipment-Database.git`, then `git push -u origin main`.
2. On GitHub: Settings, Pages, Source: Deploy from a branch, `main`, `/ (root)`. The built files (`index.html`, `equipment.js`, `equipment.json`) are committed, and `.nojekyll` makes Pages serve the folder as is.
3. From then on `python tools/update.py --deploy` publishes each new version. The site is `https://tyeten.github.io/KH-Equipment-Database/`, which is KH Builder's default web address.

## How KH Builder finds it

KH Builder tries, in order: the address set in the Database source box at the bottom of its Equipment Configurator, then `../KH-Equipment-Database/equipment.js` (this repo cloned next to KH-Builder, for development), then the published site (`https://tyeten.github.io/KH-Equipment-Database/equipment.js`, once deployed). The last copy it loaded is kept in the browser for offline use.

Manual files are served beside `equipment.js` (`manuals/<model-id>/...`), so KH Builder opens them from the same place.
