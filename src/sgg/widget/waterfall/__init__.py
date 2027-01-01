"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.bar.html
    https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.bar_label.html
"""

import numpy as np

from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues2, _update_dict
from sgg._widget.bar import _Bar
from sgg.exceptions import FraudAxis

__all__ = ("Waterfall",)


class Waterfall(TwoDimensional, _Bar):
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        self._y = np.asarray(kw.get("y"))
        if self._y.ndim != 1:
            raise FraudAxis
        if not self._y.dtype.kind in ("b", "i", "u", "f"):
            raise TypeError
        _len = len(self._y)
        x = np.asarray(kw.get("x"))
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
        if kw["label"] is not None:
            self._ax.legend()
        self._redraw()

    def update(self, x=None, y=None, **kw):
        self._clear()
        self._update(kw)
        if x is not None:
            self._common_dict["x"] = self._exclusive_dict["x"] = x
        if y is not None:
            self._common_dict["y"] = self._exclusive_dict["y"] = y
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)

    def sum(self):
        return np.sum(self._y)
