"""
塗りつぶしグラフのオブジェクトが入ったモジュール

References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.fill.html
    https://matplotlib.org/stable/api/_as_gen/matplotlib.patches.Polygon.html
"""

from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues2, _update_dict

__all__ = ("Fill",)


class Fill(TwoDimensional):
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        self._graph = self._ax.fill(
            kw["x"], kw["y"], **_setDefaultValues2(kw, {"x", "y"})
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
