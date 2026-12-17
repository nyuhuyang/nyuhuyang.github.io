# Note sources

The R Markdown sources behind the notes in `../notes/`. Each `.Rmd` computes every number and
draws every figure on its page when knitted.

Render from this folder (`src/`):

```bash
Rscript -e "rmarkdown::render('notes/bridging-study_en.Rmd')"
```

Packages: `rmarkdown`, `flextable`, `showtext`, `survival` (bridging study). Each note's
`setup` chunk loads what it needs.

Not here yet: `inequality_origins_{en,zh}`. Its working source has moved on from the published page.
