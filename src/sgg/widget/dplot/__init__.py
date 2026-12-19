"""
References:
    https://matplotlib.org/stable/api/_as_gen/mpl_toolkits.mplot3d.axes3d.Axes3D.plot.html
"""

from sgg._constant import _THREEDIMENSIONAL_PROPERTY_DICT
from sgg._graph.base.threedimensional import ThreeDimensional
from sgg._models import _setDefaultValues1, _setDefaultValues2, _update_dict
from sgg._widget.plot import _Plot3D

__all__ = ("DPlot",)


class DPlot(ThreeDimensional, _Plot3D):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._exclusive_dict = {
            "antialiased": None,
            "color": None,
            "dash_capstyle": None,
            "dash_joinstyle": None,
            "drawstyle": None,
            "fillstyle": None,
            "gapcolor": None,
            "linewidth": None,
            "label": None,
            "linestyle": None,
            "marker": None,
            "markeredgecolor": None,
            "markeredgewidth": None,
            "markerfacecolor": None,
            "markerfacecoloralt": "none",
            "markersize": None,
            "markevery": None,
            "pickradius": 5,
            "solid_capstyle": None,
            "solid_joinstyle": None,
            "x": None,
            "y": None,
            "z": 0,
            "zdir": "z",
        }
        cls._default_dict = cls._exclusive_dict | _THREEDIMENSIONAL_PROPERTY_DICT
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
        if kw["zdir"] not in ("x", "y", "z"):
            kw["zdir"] = "z"
        self._graph = self._ax.plot(
            kw["x"], kw["y"], kw["z"], **_setDefaultValues2(kw, {"x", "y", "z"})
        )
        if kw["label"] is not None:
            self._ax.legend()

    def update(self, x=None, y=None, z=None, **kw):
        self._clear()
        if x is not None:
            self._default_dict["x"] = self._exclusive_dict["x"] = x
        if y is not None:
            self._default_dict["y"] = self._exclusive_dict["y"] = y
        if z is not None:
            self._default_dict["z"] = self._exclusive_dict["z"] = z
        self._update(kw)
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)
        self._redraw()
