"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.pie.html#matplotlib.axes.Axes.pie
"""

import numpy as np
from matplotlib.figure import Figure

from sgg._graph._base import _Top_Graph
from sgg.exceptions import FraudAxis, VersionError
from sgg.models import _setDefaultValues1, _setDefaultValues2, _update_dict
from sgg.version import __matplotlib_version_info__

__all__ = ("Pie",)


class Pie(_Top_Graph):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._exclusive_dict = {
            "autopct": None,
            "center": (0, 0),
            "colors": None,
            "counterclock": True,
            "explode": None,
            "frame": False,
            "hatch": None,
            "labels": None,
            "labeldistance": 1.1,
            "normalize": True,
            "pctdistance": 0.6,
            "radius": 1,
            "rotatelabels": False,
            "shadow": False,
            "startangle": 0,
            "textprops": None,
            "value": None,
            "wedgeprops": None,
        }
        cls._default_dict = cls._exclusive_dict | {
            "dpi": 100,
            "edgecolor": None,
            "facecolor": None,
            "title": None,
        }
        return cls

    def __init__(self, cnf={}, **kw):
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kw)
        self._exclusive_dict = _setDefaultValues1(
            self._exclusive_dict, self._default_dict
        )
        self._fig = Figure(
            figsize=(5, 4),
            dpi=self._default_dict["dpi"],
            facecolor=self._default_dict["facecolor"],
            edgecolor=self._default_dict["edgecolor"],
        )
        self._ax = self._fig.add_subplot(111)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._value = np.asarray(kw["value"])
        if not self._value.ndim == 1:
            raise FraudAxis('"value"は1次元にする必要があります')
        elif self._value.dtype.kind not in ("i", "u", "f", "b"):
            raise TypeError("配列内の要素の型が不正です")
        elif np.any(self._value < 0):
            raise ValueError("配列内の要素に負の数が含まれています")
        self._graph = self._ax.pie(self._value, **_setDefaultValues2(kw, {"value"}))
        self._ax.set_title(self._default_dict["title"])
        if kw["labels"] is not None:
            self._ax.legend()

    def update(self, value=None, **kw):
        self._clear()
        if value is not None:
            self._default_dict["value"] = self._exclusive_dict["value"] = value
        self._update(kw)
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)
        self._redraw()

    @property
    def texts(self):
        if __matplotlib_version_info__ < (3, 11):
            return self._graph[1]
        return self._graph.texts

    @property
    def values(self):
        return self._value

    @property
    def fracs(self):
        return self._value / np.sum(self._value)

    def pie_label(
        self,
        labels,
        *,
        distance=0.6,
        textprops=None,
        rotate=False,
        alignment="auto",
    ):
        if __matplotlib_version_info__ < (3, 11):
            raise VersionError(
                "matplotlibのバージョンを3.11以降のバージョンにしてください"
            )
        if not alignment in ("center", "outer", "auto"):
            alignment = "auto"
        return self._ax.pie_label(
            self._graph,
            labels,
            distance=distance,
            textprops=textprops,
            rotate=rotate,
            alignment=alignment,
        )
