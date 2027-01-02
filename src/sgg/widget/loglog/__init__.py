"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.loglog.html
    https://matplotlib.org/stable/api/_as_gen/matplotlib.lines.Line2D.html
"""

from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues, _update_dict
from sgg._widget.plot import _Plot

__all__ = ("Loglog",)


class Loglog(TwoDimensional, _Plot):
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        self._graph = self._ax.loglog(
            kw["x"], kw["y"], **_setDefaultValues(kw, {"x", "y"})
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

    def _set_style(self):
        if self._common_dict["grid"]:
            self._ax.grid(True, which="both")
        self._ax.set_title(self._common_dict["title"])
        self._ax.set_xlabel(self._common_dict["xlabel"])
        self._ax.set_ylabel(self._common_dict["ylabel"])
