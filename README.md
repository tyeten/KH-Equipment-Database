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
| `tools/update.py` | Publishing without a key: import the newest zip from Downloads, rebuild, optionally commit and push. |
| `.github/workflows/publish.yml` | GitHub Action: checks and builds every push to `main`, then deploys GitHub Pages. |
| `tools/equipment_db.py` | `check`, `index`, `import <zip>`, `split`. |
| `tools/fetch_manuals.py` | Downloads linked manuals into `manuals/` and rebuilds `manuals/index.json`. |
| `build.py` | Checks the database, then writes `index.html`, `equipment.json`, `equipment.js`. |

## Who can publish

Anyone can **read** this repo and open the editor, but only GitHub accounts the owner has invited as collaborators can **publish**. Edits made by anyone else stay in their own browser. Every push to `main` runs the **Check and publish** GitHub Action (`.github/workflows/publish.yml`): it checks the database, builds it, commits the built files back, and only then updates the live site. If the check fails, nothing changes for KH Builder: the last good version stays live. A rule on `main` blocks force-pushes and deletion, so every earlier version can always be restored.

## Publishing from the editor

For invited editors. You need no Python or git, only Chrome, Edge or another modern browser.

**Once, to get a key:**
1. Accept the invitation email from GitHub (or open https://github.com/tyeten/KH-Equipment-Database/invitations).
2. On GitHub, click your picture (top right), then **Settings** > **Developer settings** > **Personal access tokens** > **Tokens (classic)** > **Generate new token (classic)**.
3. Note: `KH Equipment Database`. Expiration: **90 days**. Tick only **public_repo**. Click **Generate token** and copy the key (it starts with `ghp_`). GitHub shows it only once.
4. Open the editor (https://tyeten.github.io/KH-Equipment-Database/), turn on **Admin mode**, paste the key into **Publish to GitHub** on the Publish card and click **Save key**.

The key is kept only in that browser. Treat it like a password: don't email it or save it on a shared computer. When it expires, make a new one the same way. **Forget my key** removes it from the browser; to cancel it everywhere, delete it on GitHub under Tokens (classic).

**Each time:** edit models, write change notes, click **Publish version N**. The new version goes to GitHub with your name on it, and the live site and every KH Builder get it a minute or two later. **See publish progress** shows the check: a green tick means it is live, a red cross means the check found a problem and the previous version stays live (open the run to read what was wrong, fix it in the editor and publish again).

If someone else published since you opened the page, Publish refuses and keeps your changes: reload a few minutes later, then publish again.

## Publishing without a key (Python)

1. Open `index.html`, turn on **Admin mode**, edit models (drafts stay in this browser).
2. **Publish** on the database page. In Chrome or Edge, connect this folder once (**Choose folder** on the Publish card): Publish then writes the new version straight into it. In other browsers `kh-equipment-db.zip` downloads instead.
3. `python tools/update.py --commit`: checks, rebuilds and commits (importing the newest `kh-equipment-db*.zip` from Downloads first if Publish didn't write into the folder). Without `--commit` it stops so you can review `git diff`.
4. `python tools/update.py --deploy`: the same, then pushes to GitHub (needs your own GitHub sign-in on this computer, as an invited collaborator). The GitHub Action then checks and publishes it.

## Owner setup on GitHub (one time)

1. **Two-step sign-in:** your picture > **Settings** > **Password and authentication** > **Enable two-factor authentication**. Save the recovery codes.
2. **Pages from the Action:** repo **Settings** > **Pages** > **Build and deployment** > Source: **GitHub Actions**.
3. **Protect `main`:** repo **Settings** > **Rules** > **Rulesets** > **New ruleset** > **New branch ruleset**. Name `Protect main`, Enforcement status **Active**, Target branches > **Add target** > **Include default branch**. Leave **Restrict deletions** and **Block force pushes** ticked, untick everything else, **Create**.
4. **Invite editors:** repo **Settings** > **Collaborators** > **Add people**, type their GitHub user name. To remove someone, click **Remove** there; their key stops working on this repo at once.

The site is `https://tyeten.github.io/KH-Equipment-Database/`, which is KH Builder's default web address.

## How KH Builder finds it

KH Builder tries, in order: the address set in the Database source box at the bottom of its Equipment Configurator, then `../KH-Equipment-Database/equipment.js` (this repo cloned next to KH-Builder, for development), then the published site (`https://tyeten.github.io/KH-Equipment-Database/equipment.js`, once deployed). The last copy it loaded is kept in the browser for offline use.

Manual files are served beside `equipment.js` (`manuals/<model-id>/...`), so KH Builder opens them from the same place.
