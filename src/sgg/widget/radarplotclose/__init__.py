"""
折線レーダーグラフのオブジェクトが入ったモジュール

References:
    https://matplotlib.org/stable/gallery/specialty_plots/radar_chart.html
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.plot.html
"""

from sgg._constant import _RADAR_PROPERTY_DICT
from sgg._graph.base.radar import Radar
from sgg._models import _setDefaultValues1, _setDefaultValues2, _update_dict
from sgg._widget.plot import _Plot

__all__ = ("Radarplotclose",)


class Radarplotclose(Radar, _Plot):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._exclusive_dict = {
            "antialiased": None,
            "color": None,
            "dash_capstyle": None,
            "dash_joinstyle": None,
            "drawstyle": None,
            "fillstyle": None,
            "gapcolor": None,
            "label": None,
            "linestyle": None,
            "linewidth": None,
            "marker": None,
            "markeredgecolor": None,
            "markeredgewidth": None,
            "markerfacecolor": None,
            "markerfacecoloralt": "none",
            "markersize": None,
            "markevery": None,
            "pickradius": 5,
            "solid_capstyle": None,
            "solid_joinstyle": None,
            "value": None,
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
        self._graph = self._ax.plot_close(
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
