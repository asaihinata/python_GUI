"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.eventplot.html
"""

from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues2, _update_dict

__all__ = ("Eventplot",)


class Eventplot(TwoDimensional):
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        graph = self._ax.eventplot(kw["values"], **_setDefaultValues2(kw, {"values"}))
        self._graph = graph[0] if isinstance(graph, list) and len(graph) == 1 else graph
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

    def get_positions(self):
        if isinstance(self._graph, list):
            return [i.get_positions() for i in self._graph]
        return self._graph.get_positions()
