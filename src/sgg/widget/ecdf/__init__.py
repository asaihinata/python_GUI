"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.ecdf.html
"""

from sgg._constant import _TWODIMENSIONAL_PROPERTY_DICT
from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues1, _setDefaultValues2, _update_dict

__all__ = ("Ecdf",)


class Ecdf(TwoDimensional):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._exclusive_dict = {
            "alpha": 1,
            "complementary": False,
            "compress": False,
            "linestyle": None,
            "linewidth": None,
            "marker": None,
            "markeredgecolor": None,
            "markeredgewidth": None,
            "markerfacecolor": None,
            "markerfacecoloralt": None,
            "markersize": None,
            "label": None,
            "orientation": "vertical",
            "values": None,
            "weights": None,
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
        self._graph = self._ax.ecdf(kw["values"], **_setDefaultValues2(kw, {"values"}))
        if kw["label"] is not None:
            self._ax.legend()

    def update(self, values=None, **kw):
        self._clear()
        if values is not None:
            self._default_dict["values"] = self._exclusive_dict["values"] = values
        self._update(kw)
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)
        self._redraw()

    def get_xydata(self):
        return self._graph.get_xydata()

    def get_xdata(self):
        return self._graph.get_xdata()

    def get_ydata(self):
        return self._graph.get_ydata()
