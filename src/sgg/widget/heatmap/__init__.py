"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.pcolormesh.html
"""

from numpy import meshgrid

from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import (
    _is_array1d,
    _realnumber_array,
    _setDefaultValues2,
    _update_dict,
)

__all__ = ("HeatMap",)


class HeatMap(TwoDimensional):
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        x = kw.get("x", None)
        y = kw.get("y", None)
        if x is None or y is None:
            self._graph = self._ax.pcolormesh(
                kw["C"], **_setDefaultValues2(kw, {"x", "y", "C"})
            )
        else:
            if not (_is_array1d(x) and _realnumber_array(x)):
                raise ValueError
            if not (_is_array1d(y) and _realnumber_array(y)):
                raise ValueError
            X, Y = meshgrid(x, y)
            self._graph = self._ax.pcolormesh(
                X, Y, kw["C"], **_setDefaultValues2(kw, {"x", "y", "C"})
            )
        if kw["label"] is not None:
            self._ax.legend()
        self._redraw()

    def update(self, x=None, y=None, C=None, **kw):
        self._clear()
        self._update(kw)
        if x is not None:
            self._common_dict["x"] = self._exclusive_dict["x"] = x
        if y is not None:
            self._common_dict["y"] = self._exclusive_dict["y"] = y
        if C is not None:
            self._common_dict["C"] = self._exclusive_dict["C"] = C
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)

    def colorbar(self, **kwargs):
        colorbar = self._fig.colorbar(self._graph, ax=self._ax, **kwargs)
        self._redraw()
        return colorbar
