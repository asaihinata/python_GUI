from calendar import Calendar

import numpy as np

from sgg.exceptions import FirstWeekdayError

__all__ = (
    "yeardatescalendar",
    "monthdatescalendar",
)


def _firstweekday(firstweekday):
    if not isinstance(firstweekday, int):
        raise FirstWeekdayError("'firstweekday'の型が不正です")
    if not (0 <= firstweekday <= 6):
        raise FirstWeekdayError("0<=firstweekday<=6の範囲で指定してください")
    return firstweekday


def yeardatescalendar(year, width=3, firstweekday=0):
    return np.asarray(
        Calendar(_firstweekday(firstweekday)).yeardatescalendar(year, width),
        dtype="datetime64[D]",
    )


def monthdatescalendar(year, month, firstweekday=0):
    return np.asarray(
        Calendar(_firstweekday(firstweekday)).monthdatescalendar(year, month),
        dtype="datetime64[D]",
    )
