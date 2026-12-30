from calendar import Calendar, monthrange
from datetime import date, datetime, timedelta

import numpy as np

from sgg.exceptions import FirstWeekdayError

__all__ = (
    "itermonthdates",
    "iteryeardates",
    "monthdatescalendar",
    "yeardatescalendar",
    "monthstart",
)


def monthstart(year, month):
    w, d = monthrange(year, month)
    return w.value, d


def _firstweekday(firstweekday):
    if not isinstance(firstweekday, int):
        raise FirstWeekdayError("'firstweekday'の型が不正です")
    if not (0 <= firstweekday <= 6):
        raise FirstWeekdayError("0<=firstweekday<=6の範囲で指定してください")
    return firstweekday


def itermonthdates(year, month, firstweekday=0):
    return np.asarray(
        list(Calendar(_firstweekday(firstweekday)).itermonthdates(year, month)),
        dtype="datetime64[D]",
    )


def iteryeardates(year, firstweekday=0):
    first = date(year, 1, 1)
    last = date(year, 12, 31)
    return np.arange(
        first - timedelta(days=(first.weekday() - firstweekday) % 7),
        last + timedelta(days=(firstweekday - last.weekday() - 1) % 7 + 1),
        dtype="datetime64[D]",
    )


def monthdatescalendar(year, month, firstweekday=0):
    return np.asarray(
        Calendar(_firstweekday(firstweekday)).monthdatescalendar(year, month),
        dtype="datetime64[D]",
    )


def yeardatescalendar(year, firstweekday=0):
    arr = iteryeardates(year, firstweekday)
    return arr.reshape(len(arr) // 7, 7)
