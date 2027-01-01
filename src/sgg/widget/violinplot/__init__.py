"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.violinplot.html
"""

from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues2, _update_dict
from sgg.version import __matplotlib_version_info__

__all__ = ("Violinplot",)


class Violinplot(TwoDimensional):
    # if __matplotlib_version_info__ < (3, 10):
    #     cls._exclusive_dict.update({"vert": True})
    # elif __matplotlib_version_info__ >= (3, 10):
    #     cls._exclusive_dict.update({"orientation": "vertical"})
    # elif __matplotlib_version_info__ >= (3, 11):
    #     cls._exclusive_dict.update({"facecolor": None, "linecolor": None})
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        self._graph = self._ax.violinplot(
            kw["values"], **_setDefaultValues2(kw, {"values"})
        )
        self._redraw()

    def update(self, values=None, **kw):
        self._clear()
        self._update(kw)
        if values is not None:
            self._common_dict["values"] = self._exclusive_dict["values"] = values
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)
