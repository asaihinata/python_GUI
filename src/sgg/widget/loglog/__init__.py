"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.loglog.html
    https://matplotlib.org/stable/api/_as_gen/matplotlib.lines.Line2D.html
"""

from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues1, _setDefaultValues2, _update_dict
from sgg._widget.plot import _Plot

__all__ = ("Loglog",)


class Loglog(TwoDimensional, _Plot):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._exclusive_dict = {
            "antialiased": None,
            "base": 10.0,
            "color": None,
            "dash_capstyle": None,
            "dash_joinstyle": None,
            "drawstyle": None,
            "fillstyle": None,
            "gapcolor": None,
            "label": None,
            "linestyle": None,
            "linewidth": None,
            "marker": None,
            "markeredgecolor": None,
            "markeredgewidth": None,
            "markerfacecolor": None,
            "markerfacecoloralt": "none",
            "markersize": None,
            "markevery": None,
            "nonpositive": "clip",
            "pickradius": 5,
            "solid_capstyle": None,
            "solid_joinstyle": None,
            "subs": None,
            "x": None,
            "y": None,
        }
        cls._default_dict = cls._exclusive_dict | {
            "dpi": 100,
            "edgecolor": None,
            "facecolor": None,
            "grid": True,
            "grid_alpha": 0.5,
            "grid_axis": "both",
            "grid_color": "gray",
            "grid_linestyle": "--",
            "grid_linewidth": 0.7,
            "grid_which": "both",  # "both"
            "title": None,
            "xlabel": None,
            "ylabel": None,
        }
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
        self._graph = self._ax.loglog(
            kw["x"], kw["y"], **_setDefaultValues2(kw, {"x", "y"})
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
