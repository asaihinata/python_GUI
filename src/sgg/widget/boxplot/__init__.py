"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.boxplot.html
"""

import numpy as np

from sgg._constant import _TWODIMENSIONAL_PROPERTY_DICT
from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import (_realnumber_array, _setDefaultValues1,
                         _setDefaultValues2, _update_dict)
from sgg.version import __matplotlib_version_info__

__all__ = ("Boxplot",)


class Boxplot(TwoDimensional):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._exclusive_dict = {
            "autorange": False,
            "bootstrap": None,
            "boxprops": None,
            "capprops": None,
            "capwidths": None,
            "conf_intervals": None,
            "flierprops": None,
            "label": None,
            "manage_ticks": True,
            "meanline": None,
            "meanprops": None,
            "medianprops": None,
            "notch": None,
            "patch_artist": None,
            "positions": None,
            "showbox": None,
            "showcaps": None,
            "showfliers": None,
            "showmeans": None,
            "sym": None,
            "usermedians": None,
            "values": None,
            "whis": None,
            "whiskerprops": None,
            "widths": None,
            "zorder": None,
        }
        if __matplotlib_version_info__ >= (3, 10):
            cls._exclusive_dict["orientation"] = "vertical"
        else:
            cls._exclusive_dict["vert"] = None
        if __matplotlib_version_info__ >= (3, 9):
            cls._exclusive_dict["tick_labels"] = None
        else:
            cls._exclusive_dict["labels"] = None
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
        values = kw["values"]
        if values is None or not _realnumber_array(values):
            raise TypeError
        self._graph = self._ax.boxplot(
            np.asarray(values).T, **_setDefaultValues2(kw, {"values"})
        )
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
