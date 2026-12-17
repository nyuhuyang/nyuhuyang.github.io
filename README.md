# nyuhuyang.github.io

Personal learning notes, published at <https://nyuhuyang.github.io/>.

- `index.html` — homepage (note list)
- `notes/` — knitted R Markdown HTML files; images in `notes/<note>_files/`, shared CSS/JS in `notes/assets/`
- `src/` — the R Markdown sources of the notes (each note links to its own file)
- `tools/externalize.py` — moves inlined images/CSS/JS of a knitted page into those folders

## Publishing workflow

1. Knit the source `.Rmd` (kept in its own project repo) to a self-contained HTML:
   `rmarkdown::render("note.Rmd")`
2. Copy the HTML into `notes/`, then run `python3 tools/externalize.py notes/note.html`.
3. Add a list entry in `index.html`.
4. Commit + push — GitHub Pages redeploys automatically in ~1 minute.
