"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.acorr.html
"""

from matplotlib.mlab import detrend_none

from sgg._constant import _TWODIMENSIONAL_PROPERTY_DICT
from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues1, _setDefaultValues2, _update_dict

__all__ = ("Acorr",)


class Acorr(TwoDimensional):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._exclusive_dict = {
            "detrend": detrend_none,
            "label": None,
            "maxlags": 10,
            "normed": True,
            "usevlines": True,
            "x": None,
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
        self._graph = self._ax.acorr(kw["x"], **_setDefaultValues2(kw, {"x"}))
        print(self._graph)
        if kw["label"] is not None:
            self._ax.legend()

    def update(self, x=None, **kw):
        self._clear()
        if x is not None:
            self._default_dict["x"] = self._exclusive_dict["x"] = x
        self._update(kw)
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)
        self._redraw()

    @property
    def lags(self):
        return self._graph[0]

    @property
    def c(self):
        return self._graph[1]

    @property
    def line(self):
        return self._graph[2]

    @property
    def b(self):
        return self._graph[3]
