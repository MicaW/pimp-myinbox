# Publishing the dashboard

The page is a Claude artifact of the **Data** type. Its content lives in the artifact's own store as documents, not as files you publish. Tool names below are the claude-artifacts server's. If your Artifact tool spells them differently, the type's own instructions (returned by `create_from_type` or `describe_type`) say how.

## 1. Create the artifact

1. `list_types` with query "Data" gives the Data type's slug.
2. `describe_type` with that slug: skim its instructions. They win over this file if they disagree.
3. `create_from_type` with the slug and title "Pimp my inbox". Do this once. Keep the new artifact's slug.

## 2. Upload fonts and data

- `upload_asset` the 9 files in `assets/fonts/` (up to 10 per call). Note each returned url and write `fonts.json`:

```json
{"ARCHIVO_400": "/_blob/…", "ARCHIVO_500": "/_blob/…", "ARCHIVO_800": "/_blob/…",
 "MONO_400": "/_blob/…", "MONO_700": "/_blob/…", "OSWALD_700": "/_blob/…",
 "CASLON_400": "/_blob/…", "CASLON_700": "/_blob/…", "CASLON_400_ITALIC": "/_blob/…"}
```

The file to key mapping is in `scripts/preview.py` (`FONTS`).

- `upload_asset` the 15 dataset JSON files. Note each url.

## 3. Prepare the page

```
python3 scripts/prepare_page.py --name <FirstName> --fonts fonts.json --out page_one.txt
```

This fills the placeholders, checks there are no double quotes or backslashes, and flattens the page onto one line (about 44,000 characters). Read `page_one.txt` and pass its exact contents as the `text` value. Don't retype it.

## 4. Write everything in one batch

`db_write` with these ops (all `set`, no `ifVersion` because they're new):

- `dash/meta`: `{"title": "Pimp my inbox", "lang": "en-GB"}` (or their locale)
- `datasets/<id>` for each of the 15 datasets (shape in `datasets.md`)
- `files/index.html`: `{"text": "<contents of page_one.txt>"}`

Keep each call under 64 KB. If the batch is too big, write the datasets first, then the page in its own call.

## 5. Check it

1. `db_whoami` gives your user id.
2. `db_list` on `data/users/<id>` shows:
   - `check`, which says `passed` or `failed` with what threw,
   - `runs`, which only exists while something is wrong,
   - `page`, the HTML as it shows once the person opens it.

These only appear once someone has the page open. If they're missing, tell the person to open it, then read again. Fix anything `failed`, and compare `page` with what you expect: empty sections, wrong numbers.

## One writer

The template starts with `<meta name='dash-one-writer'>`. That means:

- Text known in advance (headings, labels, sentences) is written in the HTML. Scripts never write it.
- Anything the data decides is an element with `data-draw='name'`, stored empty or with a single `—`, and filled by `dash.draw('name', fn)`.
- Outside a drawing, a script may only set classes, styles and attributes such as `hidden` or `aria-*`.
- Build repeated rows as `<ul>` lists. `<tbody>` drawings have stayed empty in the live runtime even when they worked in preview.

## Ticks

The to-do ticks are saved per person in `data/users/<id>/ticks` as `{done: {<action id>: <ISO time>}}`, through `claude.use('db')` and `claude.use('user')`, which the Data type already declares. Nothing to set up. The weekly task must never touch `data/users/`.

## Editing later

- **Small text change:** `db_str_replace` on `files/index.html`, field `text`, with `ifVersion` from your last write. Copy `old_str` exactly as stored.
- **Bigger change:** edit `templates/index.html`, rerun `prepare_page.py`, then `db_write` `set` on `files/index.html` with `ifVersion`.
- **New data:** upload the JSON, then `db_write` `update` on `datasets/<id>`, setting `source.url` and `updated`.
