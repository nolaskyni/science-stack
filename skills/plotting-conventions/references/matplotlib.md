# Matplotlib settings

This reference gives the Matplotlib settings for the rules in the
[`SKILL.md`](../SKILL.md) file. Put settings that every figure shares where the
project sets its figure style, such as a plotting module that every notebook
imports.

## Notebooks

Set the display DPI and retina output once, before the first figure:

```python
import matplotlib.pyplot as plt
from matplotlib_inline import backend_inline

plt.rcParams["figure.dpi"] = 200
backend_inline.set_matplotlib_formats("retina")
```

Unlike the `%config InlineBackend.figure_formats` magic,
`set_matplotlib_formats` also works in a module that the notebook imports. At
200 DPI with retina output, a figure 3.5 inches wide is stored about 1,300
pixels wide and shown about 650 pixels wide.

## Papers

Size each figure for the journal's column, and save it as a vector file:

```python
plt.rcParams.update(
    {
        "savefig.dpi": 600,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    }
)

figure, axes = plt.subplots(figsize=(3.54, 2.6), layout="constrained")
...
figure.savefig("figure-2.pdf")
```

These settings work as follows:

- `figsize` is in inches. Elsevier's columns, for example, are 90 mm (3.54
  inches) and 190 mm (7.48 inches) wide. Check the journal's own instructions.
- `savefig.dpi` sets the resolution of the images inside a PDF, such as a
  heatmap drawn with `imshow` and the gradient in a color bar. Lines and text
  stay vectors. In a figure 3.5 inches wide, a heatmap is stored about 240
  pixels across at 100 DPI, and about 1,430 at 600 DPI.
- `pdf.fonttype` and `ps.fonttype` set to 42 embed TrueType fonts, which
  journals such as Nature ask for. Matplotlib's default, 3, embeds Type 3 fonts.

## Color

Color a circular variable with `twilight`, from 0° to 360°, and add a color bar:

```python
scatter = axes.scatter(
    x,
    y,
    c=np.degrees(angle_radians),
    cmap="twilight",
    vmin=0,
    vmax=360,
    edgecolors="0.3",
    linewidths=0.3,
)
figure.colorbar(
    scatter, ax=axes, label="Target angle (°)", ticks=[0, 90, 180, 270, 360]
)
```

`twilight` is nearly white at 0°, and `twilight_shifted` is nearly white at
180°. Draw markers with a dark edge, as in the example, so that points at that
angle stay visible on a white background.

To draw categories with a line style as well as a color, set both in the
property cycle. The following example uses four Okabe-Ito colors, which readers
with color vision deficiencies can tell apart. Matplotlib 3.11 or later includes
them as the `okabe_ito` color sequence. The example takes blue, vermilion,
bluish green, and reddish purple, and leaves out black, which is for a single
series, and yellow, which is hard to see on white:

```python
import cycler

okabe_ito = plt.color_sequences["okabe_ito"]
colors = [okabe_ito[index] for index in (5, 6, 3, 7)]
plt.rcParams["axes.prop_cycle"] = cycler.cycler(color=colors) + cycler.cycler(
    linestyle=["-", "--", ":", "-."]
)
```

This cycle repeats after four categories. For more categories, also vary the
markers, or pass a color and a line style to each plot call.
