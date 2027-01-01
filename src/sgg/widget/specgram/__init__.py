"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.specgram.html
"""

from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues2, _update_dict

__all__ = ("Specgram",)


class Specgram(TwoDimensional):
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        self._graph = self._ax.specgram(
            kw["value"], **_setDefaultValues2(kw, {"value"})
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

    @property
    def spectrum(self):
        return self._graph[0]

    @property
    def freqs(self):
        return self._graph[1]

    @property
    def t(self):
        return self._graph[2]

    @property
    def im(self):
        return self._graph[3]

    def colorbar(self, **kwargs):
        colorbar = self._fig.colorbar(self._graph[3], ax=self._ax, **kwargs)
        self._redraw()
        return colorbar
