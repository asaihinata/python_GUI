"""
散布図レーダーグラフのオブジェクトが入ったモジュール

References:
    https://matplotlib.org/stable/gallery/specialty_plots/radar_chart.html
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.scatter.html
"""

import numpy as np

from sgg._constant import _RADAR_PROPERTY_DICT
from sgg._graph.base.radar import Radar
from sgg._models import _setDefaultValues1, _setDefaultValues2, _update_dict
from sgg._widget.scatter import _Radarscatter

__all__ = ("Radarscatter",)


class Radarscatter(Radar, _Radarscatter):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._exclusive_dict = {
            "alpha": None,
            "c": None,
            "cmap": None,
            "colorizer": None,
            "edgecolors": None,
            "label": None,
            "linewidths": None,
            "marker": None,
            "norm": None,
            "plotnonfinite": False,
            "value": None,
            "vmax": None,
            "vmin": None,
        }
        cls._default_dict = cls._exclusive_dict | _RADAR_PROPERTY_DICT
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
        self._graph = self._ax.scatter(
            self._theta, kw["value"], **_setDefaultValues2(kw, {"value"})
        )
        if kw["label"] is not None:
            self._ax.legend()

    def update(self, value=None, **kw):
        self._clear()
        self._update(kw)
        if value is not None:
            self._default_dict["value"] = self._exclusive_dict["value"] = value
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)
        self._redraw()
