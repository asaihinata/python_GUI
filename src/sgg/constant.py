from enum import IntEnum, StrEnum

from sgg.color import Color_enum, TkColor_enum
from sgg.style import Cursor_enum

__all__ = (
    "Color_enum",
    "Cursor_enum",
    "Direction_enum",
    "Grid_Axis_enum",
    "Grid_Which_enum",
    "HistType_enum",
    "Legend_Loc_enum",
    "Month_enum",
    "Popup_icon_enum",
    "TkColor_enum",
    "WeekDay_enum",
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


class HistType_enum(StrEnum):
    BAR = "bar"
    BARSTACKED = "barstacked"
    STEP = "step"
    STEPFILLED = "stepfilled"


class HistKind_enum(StrEnum):
    AUTO = "auto"
    FD = "fd"
    DOANE = "doane"
    SCOTT = "scott"
    STONE = "stone"
    RICE = "rice"
    STURGES = "sturges"
    SQRT = "sqrt"


class Month_enum(IntEnum):
    JANUARY = 1
    FEBRUARY = 2
    MARCH = 3
    APRIL = 4
    MAY = 5
    JUNE = 6
    JULY = 7
    AUGUST = 8
    SEPTEMBER = 9
    OCTOBER = 10
    NOVEMBER = 11
    DECEMBER = 12


class WeekDay_enum(IntEnum):
    MONDAY = 0
    TUESDAY = 1
    WEDNESDAY = 2
    THURSDAY = 3
    FRIDAY = 4
    SATURDAY = 5
    SUNDAY = 6
