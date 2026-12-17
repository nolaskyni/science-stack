# Numbers in tables

This reference gives a Python helper for the rules in the "Numbers in tables"
section of the [`SKILL.md`](../SKILL.md) file. Copy the helper into the
project's own module, such as the module that holds its plotting code, and
format every number in a generated table through it.

## Helper

The helper has four functions:

- `positional_notation` writes a value in positional notation, such as `0.0109`,
  with a minus sign, and raises an error if the format would give E notation.
- `scientific_notation` writes a value as a power of ten in math syntax, such as
  `$2.6 \times 10^{-7}$`.
- `formatted_column` writes every value in a column in one notation: powers of
  ten if any value needs one, and positional notation otherwise.
- `markdown_table` joins formatted columns into a Markdown table.

```python
import math
from collections.abc import Iterable, Sequence
from decimal import Decimal


def positional_notation(value: float, *, format_spec: str = "") -> str:
    """Return a number in positional notation, with a minus sign.

    Parameters
    ----------
    value : float
        Number to format.
    format_spec : str, default: ""
        Python format specification, such as ``".3f"``.

    Returns
    -------
    str
        Formatted number. Negative numbers start with a minus sign
        (U+2212), not a hyphen.

    Raises
    ------
    ValueError
        If the format specification gives E notation for the value, as
        ``".3g"`` does for very small or large values.

    Examples
    --------
    >>> positional_notation(-0.048, format_spec=".3f")
    '−0.048'
    """
    text = format(value, format_spec)
    if "e" in text.lower():
        raise ValueError(
            f"expected `format_spec` {format_spec!r} to give positional notation "
            f"for {value!r}, got {text!r}; use `scientific_notation` or "
            "`formatted_column`"
        )
    return text.replace("-", "\N{MINUS SIGN}")


def scientific_notation(value: float, *, significant_digits: int | None = None) -> str:
    r"""Return a number as a power of ten in inline LaTeX math.

    Parameters
    ----------
    value : float
        Number to format.
    significant_digits : int or None, default: None
        Significant digits to show. If ``None``, show the fewest digits
        that identify the value, which suits settings such as a learning
        rate of ``1e-5``.

    Returns
    -------
    str
        The number as ``$m \times 10^{e}$``. LaTeX draws the hyphen in a
        negative mantissa or exponent as a minus sign. Zero is ``$0$``,
        and values that aren't finite are formatted with
        `positional_notation`.

    Raises
    ------
    ValueError
        If `significant_digits` is less than 1.

    Examples
    --------
    >>> print(scientific_notation(2.6e-7))
    $2.6 \times 10^{-7}$
    >>> print(scientific_notation(-0.0109, significant_digits=2))
    $-1.1 \times 10^{-2}$
    """
    if significant_digits is not None and significant_digits < 1:
        raise ValueError(
            f"`significant_digits` must be at least 1, got {significant_digits!r}"
        )
    if not math.isfinite(value):
        return positional_notation(value)
    if value == 0:
        return "$0$"
    text = (
        format(Decimal(repr(float(value))), "e")
        if significant_digits is None
        else format(value, f".{significant_digits - 1}e")
    )
    mantissa, exponent = text.split("e")
    return f"${mantissa} \\times 10^{{{int(exponent)}}}$"


def formatted_column(
    values: Iterable[float], *, significant_digits: int = 3
) -> list[str]:
    r"""Return a column's values in one notation.

    Parameters
    ----------
    values : Iterable[float]
        The column's numbers.
    significant_digits : int, default: 3
        Significant digits to show for each value.

    Returns
    -------
    list[str]
        Every value as a power of ten if the ``g`` format would give any
        of them in E notation, and every value in positional notation
        otherwise.

    Raises
    ------
    ValueError
        If `significant_digits` is less than 1.

    Examples
    --------
    >>> formatted_column([0.0109, 3.27e-5])
    ['$1.09 \\times 10^{-2}$', '$3.27 \\times 10^{-5}$']
    >>> formatted_column([-2.31, 0.716])
    ['−2.31', '0.716']
    """
    if significant_digits < 1:
        raise ValueError(
            f"`significant_digits` must be at least 1, got {significant_digits!r}"
        )
    numbers = list(values)
    format_spec = f".{significant_digits}g"
    if any("e" in format(number, format_spec) for number in numbers):
        return [
            scientific_notation(number, significant_digits=significant_digits)
            for number in numbers
        ]
    return [positional_notation(number, format_spec=format_spec) for number in numbers]


def markdown_table(headers: Sequence[str], columns: Sequence[Sequence[str]]) -> str:
    """Return formatted columns as a Markdown table.

    Parameters
    ----------
    headers : Sequence[str]
        Column headers.
    columns : Sequence[Sequence[str]]
        Formatted values, one sequence for each column.

    Returns
    -------
    str
        Table in GitHub Flavored Markdown.

    Examples
    --------
    >>> columns = [["0", "1"], ["−2.3", "5.9"]]
    >>> print(markdown_table(["Seed", "Drift"], columns))
    | Seed | Drift |
    | --- | --- |
    | 0 | −2.3 |
    | 1 | 5.9 |
    """
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    lines.extend("| " + " | ".join(row) + " |" for row in zip(*columns, strict=True))
    return "\n".join(lines)
```

## Display a table in a notebook

Notebooks render math in Markdown output, so display the table as Markdown. Not
every notebook viewer renders math in HTML output, such as a pandas data frame
or a `Styler`. For example, with a data frame `summary` that holds one row for
each seed, end a cell with the following code:

```python
from IPython.display import Markdown

columns = [
    [str(seed) for seed in summary.index],
    formatted_column(summary["final_loss"]),
    formatted_column(summary["map_error"]),
    [
        positional_notation(value, format_spec=".2f")
        for value in summary["drift_degrees"]
    ],
]
headers = ["Seed", "Final loss", "Map error", "Drift (°)"]
Markdown(markdown_table(headers, columns))
```

Use `positional_notation` with a fixed-point format, such as `.2f`, for a column
with a set number of decimal places, such as the drift in the example. A
fixed-point format never gives E notation, but it rounds small values to zero,
so use `formatted_column` for a column whose values span several powers of ten.

With 3 significant digits, the `g` format gives E notation for values below
0.0001 and for values that round to 1,000 or more. So `formatted_column` writes
a column of weight norms, such as 412.7, 1,203.4, and 2,301.9, as powers of ten.
To show 1,203.4, use `positional_notation` with a fixed-point format, such as
`,.1f`.

With a general format, such as `.3g`, `positional_notation` raises an error when
a later run gives a value that the format would show in E notation, rather than
showing a mixed column.
