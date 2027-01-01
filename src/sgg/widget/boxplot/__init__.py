"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.boxplot.html
"""

import numpy as np

from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _realnumber_array, _setDefaultValues2, _update_dict
from sgg.version import __matplotlib_version_info__

__all__ = ("Boxplot",)


class Boxplot(TwoDimensional):
    # if __matplotlib_version_info__ >= (3, 10):
    #     cls._exclusive_dict["orientation"] = "vertical"
    # else:
    #     cls._exclusive_dict["vert"] = None
    # if __matplotlib_version_info__ >= (3, 9):
    #     cls._exclusive_dict["tick_labels"] = None
    # else:
    #     cls._exclusive_dict["labels"] = None
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        values = kw.get("values")
        if values is None or not _realnumber_array(values):
            raise TypeError
        self._graph = self._ax.boxplot(
            np.asarray(values).T, **_setDefaultValues2(kw, {"values"})
        )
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

    def interquartile(self):
        return [
            np.quantile(i, [0.25, 0.5, 0.75]) for i in self._exclusive_dict["values"]
        ]

    @property
    def boxes(self):
        return self._graph["boxes"]

    @property
    def whiskers(self):
        return self._graph["whiskers"]

    @property
    def medians(self):
        return self._graph["medians"]

    @property
    def caps(self):
        return self._graph["caps"]

    @property
    def means(self):
        return self._graph["means"]

    @property
    def fliers(self):
        return self._graph["fliers"]
