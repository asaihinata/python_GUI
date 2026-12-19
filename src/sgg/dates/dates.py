from datetime import date, datetime, timedelta

import numpy as np
from dateparser import parse

__all__ = (
    "dates_arange",
    "dates_weekdays",
)


def dates_arange(start, end, step=1, dtype="datetime64[D]"):
    if isinstance(start, str):
        start = _parse(start)
    elif not isinstance(start, date | datetime | np.datetime64):
        raise TypeError(f"{start}の型が不正です")
    if isinstance(end, str):
        end = _parse(end)
    elif not isinstance(end, date | datetime | np.datetime64):
        raise TypeError(f"{end}の型が不正です")
    dt = np.dtype(dtype)
    if dt.kind != "M":
        raise ValueError(f"{dtype}の値が不正です")
    if not isinstance(step, int | timedelta | np.timedelta64):
        raise TypeError("'step'の型が不正です")
    elif step < 1:
        raise ValueError(f"{step}には1以上の値にしてください")
    return np.arange(
        start, end, np.timedelta64(step, np.datetime_data(dt)[0]), dtype=dt
    )


def dates_weekdays(dates):
    if isinstance(dates, date | datetime):
        return dates.weekday()
    elif isinstance(dates, np.datetime64):
        return datetime.fromisoformat(str(dates)).weekday()
    elif isinstance(dates, np.ndarray) and dates.dtype.kind == "M":
        return [datetime.fromisoformat(str(d)).weekday() for d in dates]
    raise TypeError(f'"dates"が不正の型です')


def _parse(txt, dt):
    parsed = parse(txt)
    if parsed is None:
        raise ValueError(f"日付として解釈できません: {txt!r}")
    return np.datetime64(parsed.replace(tzinfo=None)).astype(dt)
