"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.stairs.html
"""

from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues2, _update_dict

__all__ = ("Stairs",)


class Stairs(TwoDimensional):
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        self._graph = self._ax.stairs(
            kw["values"], **_setDefaultValues2(kw, {"values"})
        )
        if kw["label"] is not None:
            self._ax.legend()
        self._redraw()

    def update(self, values=None, **kw):
        self._clear()
        if values is not None:
            self._common_dict["values"] = self._exclusive_dict["values"] = values
        self._update(kw)
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)
