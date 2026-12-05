"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.bar.html
    https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.bar_label.html
"""

import numpy as np

from sgg._constant import _TWODIMENSIONAL_PROPERTY_DICT
from sgg._graph.base.twodimensional import TwoDimensional
from sgg.exceptions import FraudAxis
from sgg.models import _setDefaultValues1, _setDefaultValues2, _update_dict

__all__ = ("Waterfall",)


class Waterfall(TwoDimensional):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._exclusive_dict = {
            "alpha": 1,
            "downcolor": "#e97132",
            "label": None,
            "upcolor": "#156082",
            "width": 1,
            "x": None,
            "y": None,
        }
        cls._default_dict = cls._exclusive_dict | _TWODIMENSIONAL_PROPERTY_DICT
        return cls

    def __init__(self, cnf={}, **kw):
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kw)
        self._exclusive_dict = _setDefaultValues1(
            self._exclusive_dict, self._default_dict
        )
        super().__init__(self._default_dict)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        self._y = np.asarray(kw["y"])
        if self._y.ndim != 1:
            raise FraudAxis
        if not self._y.dtype.kind in ("b", "i", "u", "f"):
            raise TypeError
        _len = len(self._y)
        x = np.asarray(kw["x"], dtype=str)
        if x.ndim != 1:
            raise FraudAxis
        elif len(x) != _len:
            raise ValueError("xとyの長さが異なります")
        bottom = np.cumsum(np.append(0, self._y)[0 : self._y.size])
        color = np.where(self._y <= 0, kw["downcolor"], kw["upcolor"])
        self._graph = self._ax.bar(
            x,
            self._y,
            bottom=bottom,
            color=color,
            **_setDefaultValues2(kw, {"x", "y", "bottom", "downcolor", "upcolor"}),
        )
        self._ax.set_xticks(np.arange(_len), x)
        if kw["label"] is not None:
            self._ax.legend()

    def update(self, x=None, y=None, **kw):
        self._clear()
        if x is not None:
            self._default_dict["x"] = self._exclusive_dict["x"] = x
        if y is not None:
            self._default_dict["y"] = self._exclusive_dict["y"] = y
        self._update(kw)
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)
        self._redraw()

    def bar_label(
        self, labels=None, *, fmt="%g", label_type="edge", padding=0, **kwargs
    ):
        if label_type not in ("edge", "center"):
            label_type = "edge"
        return self._ax.bar_label(
            self._graph,
            labels,
            fmt=fmt,
            label_type=label_type,
            padding=padding,
            **kwargs,
        )

    def sum(self):
        return np.sum(self._y)
