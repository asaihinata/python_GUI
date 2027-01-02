"""
References:
    https://matplotlib.org/stable/api/toolkits/mplot3d/axes3d.html
    https://matplotlib.org/stable/api/ticker_api.html
    https://matplotlib.org/stable/api/dates_api.html
"""

from matplotlib.dates import (
    AutoDateLocator,
    DateFormatter,
    DayLocator,
    HourLocator,
    MicrosecondLocator,
    MinuteLocator,
    MonthLocator,
    SecondLocator,
    WeekdayLocator,
    YearLocator,
)
from matplotlib.scale import ScaleBase
from matplotlib.ticker import (
    AutoLocator,
    FuncFormatter,
    LogLocator,
    MaxNLocator,
    NullFormatter,
    NullLocator,
    PercentFormatter,
    ScalarFormatter,
    StrMethodFormatter,
)
from mpl_toolkits.mplot3d import Axes3D

from sgg._graph._axes import _AXES

__all__ = ("_AXES3D",)


class _AXES3D(_AXES):
    # axis
    _ax: Axes3D

    @property
    def ax(self) -> Axes3D:
        return self._ax

    def grid(self, visible=None, **kwargs):
        self._ax.grid(visible, **kwargs)
        self._redraw()

    # x軸
    def set_xlim(
        self,
        min=None,
        max=None,
        *,
        emit=True,
        auto=False,
        view_margin=None,
        xmin=None,
        xmax=None,
    ):
        self._ax.set_xlim(
            min,
            max,
            emit=emit,
            auto=auto,
            view_margin=view_margin,
            xmin=xmin,
            xmax=xmax,
        )
        self._redraw()

    def set_xbound(self, min=None, max=None, view_margin=None):
        self._ax.set_xbound(min, max, view_margin=view_margin)
        self._redraw()

    # y軸
    def set_ylim(
        self,
        min=None,
        max=None,
        *,
        emit=True,
        auto=False,
        view_margin=None,
        ymin=None,
        ymax=None,
    ):
        self._ax.set_ylim(
            min,
            max,
            emit=emit,
            auto=auto,
            view_margin=view_margin,
            ymin=ymin,
            ymax=ymax,
        )
        self._redraw()

    def set_ybound(self, min=None, max=None, view_margin=None):
        self._ax.set_ybound(min, max, view_margin=view_margin)
        self._redraw()

    # z軸
    def set_zlim(
        self,
        min=None,
        max=None,
        *,
        emit=True,
        auto=False,
        view_margin=None,
        zmin=None,
        zmax=None,
    ):
        self._ax.set_zlim(
            min,
            max,
            emit=emit,
            auto=auto,
            view_margin=view_margin,
            zmin=zmin,
            zmax=zmax,
        )
        self._redraw()

    def get_zlim(self):
        return self._ax.get_zlim()

    def set_zbound(self, min=None, max=None, view_margin=None):
        self._ax.set_zbound(min, max, view_margin=view_margin)
        self._redraw()

    def get_zbound(self):
        return self._ax.get_zbound()

    def set_zlabel(self, label, fontdict=None, labelpad=None, *, loc=None, **kwargs):
        if "zlabel" in self._common_dict:
            if label is None:
                label = self._common_dict.get("zlabel", None)
            if label is None:
                raise ValueError('"label"の値がありません')
            self._common_dict["zlabel"] = label
            self._ax.set_ylabel(label, fontdict, labelpad, loc=loc, **kwargs)
            self._redraw()
        else:
            raise AttributeError("zlabelというパラメータが存在しません")

    def get_zlabel(self):
        return self._ax.get_zlabel()

    def set_zticks(self, ticks, labels=None, *, minor=False, **kwargs):
        self._ax.set_zticks(ticks, labels=labels, minor=minor, **kwargs)
        self._redraw()

    def get_zticks(self, *, minor=False):
        return self._ax.get_zticks(minor=minor)

    def set_zscale(self, value, **kwargs):
        if value in (
            "asinh",
            "function",
            "functionlog",
            "linear",
            "log",
            "logit",
            "symlog",
        ) or isinstance(value, ScaleBase):
            self._ax.set_zscale(value, **kwargs)
            self._redraw()

    def get_zscale(self):
        return self._ax.get_zscale()

    # z_ticker
    # major
    def zmajor_setlocator(
        self,
        nbins=10,
        steps=None,
        integer=False,
        symmetric=False,
        prune=None,
        min_n_ticks=2,
    ):
        self._ax.zaxis.set_major_locator(
            MaxNLocator(
                nbins,
                steps=steps,
                integer=integer,
                symmetric=symmetric,
                prune=prune,
                min_n_ticks=min_n_ticks,
            )
        )
        self._redraw()

    def zmajor_auto(self):
        self._ax.zaxis.set_major_locator(AutoLocator())
        self._redraw()

    def zmajor_setlog(self, base=10.0, subs=(1.0,), numticks=None):
        if not isinstance(base, int | float):
            raise TypeError('"base"の型が不正です')
        elif base < 0:
            raise ValueError('"base"の値が不正です')
        self._ax.zaxis.set_major_locator(LogLocator(base, subs, numticks=numticks))
        self._redraw()

    def zmajor_hide(self):
        self._ax.zaxis.set_major_locator(NullLocator())
        self._redraw()

    def zmajor_strformat(self, format):
        self._ax.zaxis.set_major_formatter(StrMethodFormatter(format))
        self._redraw()

    def zmajor_percentformat(self, xmax=100, decimals=None, symbol="%", is_latex=False):
        self._ax.zaxis.set_major_formatter(
            PercentFormatter(xmax, decimals, symbol, is_latex)
        )
        self._redraw()

    def zmajor_funcformat(self, func):
        self._ax.zaxis.set_major_formatter(FuncFormatter(func))
        self._redraw()

    def zmajor_scalarformat(
        self, useOffset=None, useMathText=None, useLocale=None, usetex=None
    ):
        self._ax.zaxis.set_major_formatter(
            ScalarFormatter(useOffset, useMathText, useLocale, usetex=usetex)
        )
        self._redraw()

    def zmajor_hideformat(self):
        self._ax.zaxis.set_major_formatter(NullFormatter())
        self._redraw()

    # 日付
    def zmajor_yearlocator(self, base=1, month=1, day=1, tz=None):
        self._ax.zaxis.set_major_locator(YearLocator(base, month, day, tz))
        self._redraw()

    def zmajor_monthlocator(self, bymonth=None, bymonthday=1, interval=1, tz=None):
        self._ax.zaxis.set_major_locator(
            MonthLocator(bymonth, bymonthday, interval, tz)
        )
        self._redraw()

    def zmajor_weekdaylocator(self, byweekday=1, interval=1, tz=None):
        self._ax.zaxis.set_major_locator(WeekdayLocator(byweekday, interval, tz))
        self._redraw()

    def zmajor_daylocator(self, bymonthday=None, interval=1, tz=None):
        self._ax.zaxis.set_major_locator(DayLocator(bymonthday, interval, tz))
        self._redraw()

    def zmajor_hourlocator(self, byhour=None, interval=1, tz=None):
        self._ax.zaxis.set_major_locator(HourLocator(byhour, interval, tz))
        self._redraw()

    def zmajor_minutelocator(self, byminute=None, interval=1, tz=None):
        self._ax.zaxis.set_major_locator(MinuteLocator(byminute, interval, tz))
        self._redraw()

    def zmajor_secondlocator(self, bysecond=None, interval=1, tz=None):
        self._ax.zaxis.set_major_locator(SecondLocator(bysecond, interval, tz))
        self._redraw()

    def zmajor_microsecondlocator(self, interval=1, tz=None):
        self._ax.zaxis.set_major_locator(MicrosecondLocator(interval, tz))
        self._redraw()

    def zmajor_autodatelocator(
        self, tz=None, minticks=5, maxticks=None, interval_multiples=True
    ):
        self._ax.zaxis.set_major_locator(
            AutoDateLocator(tz, minticks, maxticks, interval_multiples)
        )
        self._redraw()

    def zmajor_dateformat(self, fmt, tz=None, *, usetex=None):
        self._ax.zaxis.set_major_formatter(DateFormatter(fmt, tz, usetex=usetex))
        self._redraw()

    # minor
    def zminor_setlocator(
        self,
        nbins=10,
        steps=None,
        integer=False,
        symmetric=False,
        prune=None,
        min_n_ticks=2,
    ):
        self._ax.zaxis.set_minor_locator(
            MaxNLocator(
                nbins,
                steps=steps,
                integer=integer,
                symmetric=symmetric,
                prune=prune,
                min_n_ticks=min_n_ticks,
            )
        )
        self._redraw()

    def zminor_auto(self):
        self._ax.zaxis.set_minor_locator(AutoLocator())
        self._redraw()

    def zminor_setlog(self, base=10.0, subs=(1.0,), numticks=None):
        if not isinstance(base, int | float):
            raise TypeError('"base"の型が不正です')
        elif base < 0:
            raise ValueError('"base"の値が不正です')
        self._ax.zaxis.set_minor_locator(LogLocator(base, subs, numticks=numticks))
        self._redraw()

    def zminor_hide(self):
        self._ax.zaxis.set_minor_locator(NullLocator())
        self._redraw()

    def zminor_strformat(self, format):
        self._ax.zaxis.set_minor_formatter(StrMethodFormatter(format))
        self._redraw()

    def zminor_percentformat(self, xmax=100, decimals=None, symbol="%", is_latex=False):
        self._ax.zaxis.set_minor_formatter(
            PercentFormatter(xmax, decimals, symbol, is_latex)
        )
        self._redraw()

    def zminor_funcformat(self, func):
        self._ax.zaxis.set_minor_formatter(FuncFormatter(func))
        self._redraw()

    def zminor_scalarformat(
        self, useOffset=None, useMathText=None, useLocale=None, usetex=None
    ):
        self._ax.zaxis.set_minor_formatter(
            ScalarFormatter(useOffset, useMathText, useLocale, usetex=usetex)
        )
        self._redraw()

    def zminor_hideformat(self):
        self._ax.zaxis.set_minor_formatter(NullFormatter())
        self._redraw()

    # 日付
    def zminor_yearlocator(self, base=1, month=1, day=1, tz=None):
        self._ax.zaxis.set_minor_locator(YearLocator(base, month, day, tz))
        self._redraw()

    def zminor_monthlocator(self, bymonth=None, bymonthday=1, interval=1, tz=None):
        self._ax.zaxis.set_minor_locator(
            MonthLocator(bymonth, bymonthday, interval, tz)
        )
        self._redraw()

    def zminor_weekdaylocator(self, byweekday=1, interval=1, tz=None):
        self._ax.zaxis.set_minor_locator(WeekdayLocator(byweekday, interval, tz))
        self._redraw()

    def zminor_daylocator(self, bymonthday=None, interval=1, tz=None):
        self._ax.zaxis.set_minor_locator(DayLocator(bymonthday, interval, tz))
        self._redraw()

    def zminor_hourlocator(self, byhour=None, interval=1, tz=None):
        self._ax.zaxis.set_minor_locator(HourLocator(byhour, interval, tz))
        self._redraw()

    def zminor_minutelocator(self, byminute=None, interval=1, tz=None):
        self._ax.zaxis.set_minor_locator(MinuteLocator(byminute, interval, tz))
        self._redraw()

    def zminor_secondlocator(self, bysecond=None, interval=1, tz=None):
        self._ax.zaxis.set_minor_locator(SecondLocator(bysecond, interval, tz))
        self._redraw()

    def zminor_microsecondlocator(self, interval=1, tz=None):
        self._ax.zaxis.set_minor_locator(MicrosecondLocator(interval, tz))
        self._redraw()

    def zminor_autodatelocator(
        self, tz=None, minticks=5, maxticks=None, interval_multiples=True
    ):
        self._ax.zaxis.set_minor_locator(
            AutoDateLocator(tz, minticks, maxticks, interval_multiples)
        )
        self._redraw()

    def zminor_dateformat(self, fmt, tz=None, *, usetex=None):
        self._ax.zaxis.set_minor_formatter(DateFormatter(fmt, tz, usetex=usetex))
        self._redraw()
