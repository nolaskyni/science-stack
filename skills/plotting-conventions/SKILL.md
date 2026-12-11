---
name: plotting-conventions
description: >-
  Write figure and table code whose output readers can scan and compare:
  resolution for each medium, color for circular variables, color scales, and
  categories, and numbers in generated tables. Use when writing or changing code
  that draws research figures, such as Matplotlib figures in notebooks or panels
  for a paper, or that generates tables of results. Also use when asked why a
  figure or table looks wrong, such as faded colors or blurry text. Not for
  dashboards or interactive charts.
---

# Plotting conventions

## Overview

These rules cover how figures and generated tables look, not what they show.
Which measures to plot or report is the researcher's decision; follow the
`scientific-coding` skill for that when it's available.

If another skill for charts also applies, such as `dataviz` in Claude Code,
follow this skill for research figures and tables.

The rules don't depend on the plotting library. The
[`references/matplotlib.md`](references/matplotlib.md) file gives the Matplotlib
settings, and the [`references/tables.md`](references/tables.md) file gives a
Python helper for the numbers in tables.

## Resolution

Set each figure's size and resolution for the medium where readers see it,
rather than relying on the plotting library's defaults. Set the size first,
because the size and the resolution together fix the image's pixels and the size
of its text. The right values depend on the medium:

- **Notebooks**: choose the DPI that shows the figure at the size you want, such
  as 200, and use high pixel-density output, such as Jupyter's retina format. In
  a notebook, the DPI also sets how large the figure appears, because the
  notebook shows the image at its size in pixels. Retina output stores twice the
  pixels in each direction and shows them at the same size, so text stays sharp
  on high-resolution screens. If the project commits notebook outputs to Git, a
  higher DPI also makes the repository larger.
- **Papers**: follow the journal's figure instructions, and save each figure at
  the width it will print, such as one or two columns. Save plots as vector
  files, such as PDF or EPS. A vector file can still contain images, such as a
  heatmap drawn as an image, so set its resolution too. Common minimums for
  images are 300 DPI for photographs and heatmaps, and 1,000 DPI for line art
  saved as an image rather than as a vector file.
- **Other media**, such as slides or posters: use the size and resolution of
  that medium, and tell the user which you chose.

The [`references/matplotlib.md`](references/matplotlib.md) file gives the
Matplotlib settings for each medium.

## Color

- For a circular variable, such as an angle, a phase, or a time of day, use a
  cyclic colormap, so that the colors at the two ends of the range match. In
  Matplotlib, use `twilight` or `twilight_shifted`. Don't use `hsv`, even though
  Matplotlib lists it as cyclic: its lightness rises and falls around the
  circle, so some values stand out more than others, and it doesn't convert to
  grayscale.
- Show a key for every color scale, so that readers can read values from the
  colors. Use a color bar for a continuous variable. When the colors stand for a
  few categories, such as eight target angles, a legend or a label next to each
  group also works.
- Draw categories with a marker or line style as well as a color, such as solid,
  dashed, and dotted lines, so that readers who can't tell the colors apart, or
  who print in grayscale, can still tell the categories apart.
- Draw a single series in black or dark gray, and keep other colors for
  categories.

## Numbers in tables

These rules apply to tables that code generates, such as a table that a notebook
displays or a script writes to a Markdown file. Code prints small and large
numbers in E notation, such as `2.6e-07`, by default and with format
specifications such as `.2e` and `.3g`. Readers don't expect E notation in a
table. Format the numbers as follows:

- Write each value that needs a power of ten in math syntax, such as
  `$2.6 \times 10^{-7}$`, and display the table in a form that renders math,
  such as Markdown output in a notebook. Where the output can't render math,
  such as a plain-text table, write a times sign and a superscript, such as
  `2.6 × 10⁻⁷`.
- Write negative numbers with a minus sign (`−`, U+2212), not a hyphen (`-`).
  Inside math syntax, write a hyphen, as in `$-2.6 \times 10^{-7}$`, because
  LaTeX draws it as a minus sign.
- Use one notation for every value in a column, such as decimals or powers of
  ten, so that readers can compare the rows.
- Format the values with a helper function that raises an error when a value
  would print in E notation, rather than checking the output by eye. Whether a
  value prints in E notation depends on the value, so a column can pass for one
  run and fail for the next.

The [`references/tables.md`](references/tables.md) file gives a Python helper
and shows how to use it with pandas and with Markdown tables.
