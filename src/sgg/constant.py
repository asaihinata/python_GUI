from enum import StrEnum

__all__ = (
    "Direction_enum",
    "Grid_Axis_enum",
    "Grid_Which_enum",
    "Legend_Loc_enum",
    "Popup_icon_enum",
)


class Popup_icon_enum(StrEnum):
    ERROR = "error"
    INFO = "info"
    QUESTION = "question"
    WARNING = "warning"


class Direction_enum(StrEnum):
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"


class Grid_Which_enum(StrEnum):
    MAJOR = "major"
    MINOR = "minor"
    BOTH = "both"


class Grid_Axis_enum(StrEnum):
    X = "x"
    Y = "y"
    BOTH = "both"


class Legend_Loc_enum(StrEnum):
    BEST = "best"
    UPPERRIGHT = "upper right"
    UPPERLEFT = "upper left"
    LOWERLEFT = "lower left"
    LOWERRIGHT = "lower right"
    RIGHT = "right"
    CENTERLEFT = "center left"
    CENTERRIGHT = "center right"
    LOWERCENTER = "lower center"
    UPPERCENTER = "upper center"
    CENTER = "center"
