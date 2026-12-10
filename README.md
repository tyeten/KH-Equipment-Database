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
2. **Publish** on the database page: the new version is live in this editor at once and `kh-equipment-db.zip` downloads.
3. `python tools/update.py --commit`: imports the newest `kh-equipment-db*.zip` from Downloads (refuses one that isn't newer), checks, rebuilds and commits locally. Without `--commit` it stops so you can review `git diff`. (By hand: `python tools/equipment_db.py import <zip>`, then `python build.py`.)
4. Deploy (push to the published site). KH Builder always loads the latest `equipment.js`, and halls whose models changed see **Update available**.

## How KH Builder finds it

KH Builder tries, in order: the address set on its Equipment database page (Database source), then `../KH-Equipment-Database/equipment.js` (this repo cloned next to KH-Builder, for development), then the published site (`https://tyeten.github.io/KH-Equipment-Database/equipment.js`, once deployed). The last copy it loaded is kept in the browser for offline use.

Manual files are served beside `equipment.js` (`manuals/<model-id>/...`), so KH Builder opens them from the same place.
