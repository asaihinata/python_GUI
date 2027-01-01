"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.ecdf.html
"""

from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues2, _update_dict

__all__ = ("Ecdf",)


class Ecdf(TwoDimensional):
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        self._graph = self._ax.ecdf(kw["values"], **_setDefaultValues2(kw, {"values"}))
        if kw["label"] is not None:
            self._ax.legend()
        self._redraw()

    def update(self, values=None, **kw):
        self._clear()
        self._update(kw)
        if values is not None:
            self._common_dict["values"] = self._exclusive_dict["values"] = values
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)

    def get_xydata(self):
        return self._graph.get_xydata()

    def get_xdata(self):
        return self._graph.get_xdata()

    def get_ydata(self):
        return self._graph.get_ydata()
