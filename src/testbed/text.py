"""Text helpers."""

import re

_TRUE = {"1", "true", "yes", "on"}
_FALSE = {"0", "false", "no", "off"}


def slugify(text: str) -> str:
    """Lower-case `text` and join its words with single hyphens.

    >>> slugify("Hello World")
    'hello-world'
    """
    text = re.sub(r"[^a-z0-9\s-]", "", text.lower())
    return re.sub(r"\s", "-", text.strip())


def parse_bool(value: str) -> bool:
    """Read a yes/no setting such as "true", "no" or "1".

    Raises ValueError for anything else.
    """
    if value in _TRUE:
        return True
    if value in _FALSE:
        return False
    raise ValueError(f"not a boolean: {value!r}")
