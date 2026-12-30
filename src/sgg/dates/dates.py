from datetime import date, datetime, timedelta

import numpy as np
from dateutil.parser import parse

__all__ = (
    "dates_arange",
    "dates_isleap",
    "dates_weekdays",
    "leapyears",
)


def dates_arange(start, end, step=1, dtype="datetime64[D]"):
    dt = np.dtype(dtype)
    if dt.kind != "M":
        raise ValueError(f"{dtype}の値が不正です")
    if not isinstance(step, int | timedelta | np.timedelta64):
        raise TypeError('"step"の型が不正です')
    if isinstance(start, str):
        start = _parse(start, dt)
    elif not isinstance(start, date | datetime | np.datetime64):
        raise TypeError(f"{start}の型が不正です")
    if isinstance(end, str):
        end = _parse(end, dt)
    elif not isinstance(end, date | datetime | np.datetime64):
        raise TypeError(f"{end}の型が不正です")
    return np.arange(
        start, end, np.timedelta64(step, np.datetime_data(dt)[0]), dtype=dt
    )


def dates_weekdays(dates):
    if isinstance(dates, date | datetime):
        return dates.weekday()
    elif isinstance(dates, np.datetime64):
        return datetime.fromisoformat(str(dates)).weekday()
    elif isinstance(dates, np.ndarray) and dates.dtype.kind == "M":

        def _func(_date):
            return datetime.fromisoformat(str(_date)).weekday()

        return np.frompyfunc(_func, 1, 1)(dates)
    raise TypeError(f'"dates"が不正の型です')


def dates_isleap(dates):
    def _func1(year):
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    if isinstance(dates, date | datetime):
        return _func1(dates.year)
    elif isinstance(dates, np.datetime64):
        return _func1(date.fromisoformat(str(dates)).year)
    elif isinstance(dates, np.ndarray) and dates.dtype.kind == "M":

        def _func2(_date):
            return _func1(date.fromisoformat(str(_date)).year)

        return np.frompyfunc(_func2, 1, 1)(dates)
    raise TypeError(f'"dates"が不正の型です')


def leapyears(y1, y2):
    if not isinstance(y1, int):
        y1 = _to_datetime(y1).year
    if not isinstance(y2, int):
        y2 = _to_datetime(y2).year
    result = np.arange(y1, y2)
    result = (
        result[(result % 4 == 0) & ((result % 100 != 0) | (result % 400 == 0))] - 1970
    )
    return result.astype("datetime64[Y]")


def _to_datetime(obj):
    if not isinstance(obj, datetime | date | np.datetime64):
        raise TypeError
    if isinstance(obj, np.datetime64):
        return datetime.fromisoformat(str(obj))
    return obj


def _parse(txt, dt):
    parsed = parse(txt)
    if parsed is None:
        raise ValueError(f"日付として解釈できません: {txt!r}")
    return np.datetime64(parsed.replace(tzinfo=None)).astype(dt)
