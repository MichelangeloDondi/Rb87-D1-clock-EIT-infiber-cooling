# Text and figures as LaTeX

[← README](../README.md) · [Start here](../START_HERE.md) · [Index](../docs/INDEX.md)

This folder holds the pages of the study as LaTeX, with every equation and figure and one list of references. [`tools/latex.py`](../tools/latex.py) writes it from the pages, so that both always say the same. The [compiled document](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases/latest/download/study.pdf) has the theory, every chapter with its derivations and the pages of `docs/`.

## A section in another document

Each page is one file: `theory/`, `chapters/` and `docs/` have the names of the pages, and the derivations of a chapter stand in the file that ends in `_appendix`. The figures are the PDF files beside the images of the pages, 8.6 or 17.8 cm wide with text of at least 6.5 pt. A thesis reads a whole file, or takes a paragraph, an equation or a figure from it:

```latex
\newcommand{\pageroot}{path/to/the/clone}   % the figures are found from here
\input{path/to/the/clone/latex/preamble}
\input{path/to/the/clone/latex/chapters/17_stretched_pair}
```

[`preamble.tex`](preamble.tex) lists the packages and defines the few commands that the files use. A reference to a page that your document leaves out prints ?? and gives a warning.

## Numbers of equations, figures and tables

Equations, figures and tables keep the numbers of the pages. These three definitions leave the numbering to your document, and every reference follows:

```latex
\renewcommand{\pageeq}[2]{\label{#2}}
\renewcommand{\pagefig}[2]{\label{#2}}
\renewcommand{\pagetab}[2]{\label{#2}}
```

## References

[`references.bib`](references.bib) holds the references of all pages once. A key is the first author, the year and the first page, as in `Morigi2000_4458`. The pages give no titles, so that a style which prints them needs the titles added.

## The document again

```bash
.venv/bin/python tools/latex.py pdf
```

This writes the folder again and compiles `study.pdf` with `latexmk`, in about half a minute. The checks of the repository refuse a folder that no longer matches the pages.
