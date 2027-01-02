"""
散布図レーダーグラフのオブジェクトが入ったモジュール

References:
    https://matplotlib.org/stable/gallery/specialty_plots/radar_chart.html
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.scatter.html
"""

from sgg._graph.base.radar import Radar
from sgg._models import _setDefaultValues, _update_dict
from sgg._widget.scatter import _Radarscatter

__all__ = ("Radarscatter",)


class Radarscatter(Radar, _Radarscatter):
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        self._graph = self._ax.scatter(
            self._theta, kw["value"], **_setDefaultValues(kw, {"value"})
        )
        if kw["label"] is not None:
            self._ax.legend()
        self._redraw()

    def update(self, value=None, **kw):
        self._clear()
        self._update(kw)
        if value is not None:
            self._common_dict["value"] = self._exclusive_dict["value"] = value
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)
