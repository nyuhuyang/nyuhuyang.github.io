# nyuhuyang.github.io

Personal learning notes, published at <https://nyuhuyang.github.io/>.

- `index.html` — homepage (note list)
- `notes/` — knitted R Markdown HTML files; images in `notes/<note>_files/`, shared CSS/JS in `notes/assets/`
- `src/` — R Markdown sources of the notes that link to their code (all except `inequality_origins_*` for now)
- `tools/externalize.py` — moves inlined images/CSS/JS of a knitted page into those folders

## Publishing workflow

1. Knit the source `.Rmd` (worked on in its own project repo) to HTML:
   `rmarkdown::render("note.Rmd")`. Set the `Updated` date in the `.Rmd` by hand.
2. Copy the HTML into `notes/`, then run `python3 tools/externalize.py notes/note.html`.
3. Copy the same `.Rmd` into `src/notes/` (and any changed `.bib` into `src/shared/`), so the
   page's Code link shows the source that produced it.
4. Add or update the entry in `index.html`: newest first by first-published date, and dates
   written `First published YYYY-MM-DD · Updated YYYY-MM-DD` / `首次发布 YYYY-MM-DD · 更新 YYYY-MM-DD`.
5. Commit + push — GitHub Pages redeploys automatically in ~1 minute.
