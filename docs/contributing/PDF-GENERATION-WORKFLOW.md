# PDF Generation Workflow

## Overview

Standard way to generate PDF documents from the Markdown sources of spec-kit-pm-dev.
Sources follow [MARKDOWN-STYLE.md](MARKDOWN-STYLE.md). PDFs are generated on demand and are
not committed.

The default tool is `pandoc` with the XeLaTeX engine. A project that needs a designed layout
(cover, figures with captions, wide tables, many embedded images) may use another renderer,
for example HTML and CSS printed by WeasyPrint. Such a project describes its own command in
this document and keeps the steps below.

## Prerequisites

- **pandoc**: universal document converter
- **XeLaTeX** and LaTeX packages: PDF engine with Unicode and font support
- **Fonts**: DejaVu Sans and DejaVu Sans Mono (Czech and other accented characters included)

Install on Debian/Ubuntu:

```bash
sudo apt install -y pandoc texlive-xetex texlive-lang-czechslovak \
  texlive-latex-base texlive-fonts-recommended texlive-latex-extra fonts-dejavu

# Verify the installation
pandoc --version
```

On other systems, install the same tools with the system package manager.

## Workflow

### Step 1 — Check the Markdown Source

Lint the source (`markdownlint-cli2`) and check it against
[MARKDOWN-STYLE.md](MARKDOWN-STYLE.md). The PDF reproduces source defects. The most common
one is a missing blank line between an introduction line and the list that follows:

```markdown
**Important notes:**

- First item
- Second item
```

Without the blank line after `**Important notes:**`, the list merges into one paragraph.

### Step 2 — Generate the PDF

```bash
# Replace the source and output paths with the paths of your document
pandoc docs/contributing/MARKDOWN-STYLE.md -o dist/MARKDOWN-STYLE.pdf \
  --pdf-engine=xelatex \
  -V geometry:margin=2cm \
  -V documentclass=article \
  -V lang=en \
  -V fontsize=11pt \
  -V mainfont="DejaVu Sans" \
  -V monofont="DejaVu Sans Mono" \
  --highlight-style=tango \
  --toc \
  --toc-depth=2
```

- Create the output directory first: `mkdir -p dist`
- Set `-V lang` to the language of the document (`en`, `cs`, `de`, ...)
- An existing PDF at the target path is overwritten without prompting

| Parameter | Purpose |
| --------- | ------- |
| `--pdf-engine=xelatex` | Unicode and system font support |
| `-V geometry:margin=2cm` | Page margins |
| `-V documentclass=article` | Standard article layout |
| `-V lang=en` | Language for hyphenation and labels |
| `-V fontsize=11pt` | Readable body text size |
| `-V mainfont`, `-V monofont` | Unicode fonts for text and code |
| `--highlight-style=tango` | Colors of code blocks |
| `--toc`, `--toc-depth=2` | Table of contents with H1 and H2 headings |

### Step 3 — Quality Check

Open the PDF and confirm:

- Lists render as bullets, not merged paragraphs
- Code blocks are highlighted
- The table of contents and the PDF bookmarks match the headings
- Accented characters display correctly
- Every image and table is shown

## Common Issues

### Lists Display as Paragraphs

- **Symptom**: bullet points merge into one paragraph
- **Cause**: missing blank line before the list
- **Fix**: add a blank line after the heading or bold text that introduces the list

### Missing LaTeX Package

- **Symptom**: `! LaTeX Error: File 'xcolor.sty' not found`
- **Fix**: install the LaTeX packages from [Prerequisites](#prerequisites)

### Wrong or Missing Characters

- **Symptom**: accented characters are missing or shown as boxes
- **Fix**: use the XeLaTeX engine and the DejaVu fonts as in the command above

## File Locations

| Source | PDF output |
| ------ | ---------- |
| `docs/<path>/<file>.md` | `dist/<file>.pdf` |
| Translation `.translated/<lang>/<source path>` | Next to the translation, with the extension `.pdf` |

Both `dist/` and `.translated/` are in `.gitignore`. For translations, see
[TRANSLATION-WORKFLOW.md](TRANSLATION-WORKFLOW.md).

## Version Control

- **In Git**: the Markdown sources
- **Not in Git**: generated PDFs; generate them again when the source changes
- A project that must publish a PDF in the repository (for example a manual) records this
  decision here, lists the committed PDFs, and builds them again with every change of their
  sources
