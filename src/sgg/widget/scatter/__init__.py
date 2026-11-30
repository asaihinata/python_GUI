"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.scatter.html
"""

import numpy as np

from sgg._constant import _TWODIMENSIONAL_PROPERTY_DICT
from sgg._graph.base.twodimensional import TwoDimensional
from sgg.models import _setDefaultValues1, _setDefaultValues2, _update_dict

__all__ = ("Scatter",)


class Scatter(TwoDimensional):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._exclusive_dict = {
            "alpha": None,
            "c": None,
            "cmap": None,
            "colorizer": None,
            "edgecolors": None,
            "label": None,
            "linestyle": "-",
            "linewidths": None,
            "marker": None,
            "norm": None,
            "plotnonfinite": False,
            "s": None,
            "vmax": None,
            "vmin": None,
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
        self._graph = self._ax.scatter(
            kw["x"],
            kw["y"],
            **_setDefaultValues2(kw, {"x", "y"}),
        )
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

    def coordinate(self, position=None):
        if isinstance(position, str):
            position = position.lower()
        if position == "x":
            return self._graph.get_offsets().T[0]
        elif position == "y":
            return self._graph.get_offsets().T[1]
        else:
            return self._graph.get_offsets().T

    def coordinate_x(self):
        return self.coordinate("x")

    def coordinate_y(self):
        return self.coordinate("y")

    def polynomial(self, deg, **kw):
        if not isinstance(deg, int):
            raise TypeError('"deg"にはint型で指定してください')
        elif deg < 0:
            raise ValueError('"deg"には正の整数を指定してください')
        x, y = self._graph.get_offsets().T
        poly_func = np.poly1d(np.polyfit(x, y, deg=deg))
        x_smooth = np.linspace(x.min(), x.max(), 100)
        dicts = {
            "alpha": None,
            "color": None,
            "linestyle": "-",
            "linewidth": None,
            "marker": None,
            "markeredgecolor": None,
            "markeredgewidth": None,
            "markerfacecolor": None,
            "markerfacecoloralt": None,
            "markersize": None,
            "zorder": None,
        }
        return self._ax.plot(x_smooth, poly_func(x_smooth), **_update_dict(dicts, kw))
