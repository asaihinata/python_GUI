from collections.abc import Sequence

from matplotlib.typing import ColorType

__all__ = (
    "ColorListType",
    "ColorNoneType",
)
type ColorListType = ColorType | Sequence[ColorType]
type ColorNoneType = ColorType | None
