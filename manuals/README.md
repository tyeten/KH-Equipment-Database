# Equipment documents

Manuals, spec sheets, quick starts and install guides for the equipment models in the equipment database (`data/equipment/`).

- Layout: `manuals/<model-id>/<type>-<slug>.<ext>`. Types: `manual`, `spec`, `quick`, `install`, `other`. Formats: PDF, Word (.doc/.docx/.rtf/.odt), text, saved web pages (.html/.mht) and images.
- `index.json` is the manifest (`app: "kh-manuals"`, `version: 1`). One entry per document: `model`, `modelName`, `brand`, `part`, `category`, `id`, `type`, `title`, `kind` (`file` = uploaded, `link` = web address), `file` (repo path, or the downloaded copy of a link), `url`, `mime`, `size`, `sha256`, `added`, `fetched`. The parsing module should read this file, not walk the folder.
- The same document records live on each model as `docs` in the model files under `data/equipment/`.

## Adding documents
1. In the database editor (`index.html`), turn on Admin mode, open a model > Documents. Upload a file or add a link.
2. Publish on the database page (live site, with your GitHub key). The uploaded files go to GitHub under `manuals/`, with `manuals/index.json`.
3. To keep copies of linked documents, Claude can run `python tools/fetch_manuals.py` (downloads them and rebuilds `index.json`), then `python build.py`, and commit.
