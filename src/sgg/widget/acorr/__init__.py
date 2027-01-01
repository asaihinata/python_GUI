"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.acorr.html
"""

from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues2, _update_dict

__all__ = ("Acorr",)


class Acorr(TwoDimensional):
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        self._graph = self._ax.acorr(kw["x"], **_setDefaultValues2(kw, {"x"}))
        if kw["label"] is not None:
            self._ax.legend()
        self._redraw()

    def update(self, x=None, **kw):
        self._clear()
        self._update(kw)
        if x is not None:
            self._common_dict["x"] = self._exclusive_dict["x"] = x
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)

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
