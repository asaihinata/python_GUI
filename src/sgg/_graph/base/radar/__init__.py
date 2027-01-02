import copy

import numpy as np
from matplotlib.figure import Figure

from sgg._graph._axes import _AXESPOLAR
from sgg._graph._base import _Top_Graph
from sgg._graph.base.radar.custom import radar_factory
from sgg._models import _getdictkv

__all__ = ("Radar",)


class Radar(_Top_Graph, _AXESPOLAR):
    def __new__(cls, **kw):
        cls = super().__new__(cls)
        cls._kwargs_dict = copy.copy(kw)
        cls._common_set = set(["dpi", "facecolor", "edgecolor", "grid", "title"])
        cls._common_dict = dict()
        for key in cls._common_set:
            if key in kw:
                cls._common_dict[key] = kw.pop(key)
        cls._exclusive_dict = kw
        return cls

    def __init__(self, **kw):
        self._set_theta()
        self._fig = Figure(
            figsize=(5, 4), **_getdictkv(kw, "dpi", "facecolor", "edgecolor")
        )
        self._ax = self._fig.add_subplot(111, projection="radar")
        self._set_style()

    def _set_style(self):
        if self._common_dict["grid"]:
            self._ax.grid(True)
        self._set_theta()
        self._ax.set_title(self._common_dict["title"])
        self._ax.set_xticks(self._theta)
        self._ax.set_theta_zero_location("N")  # 方向の決定
        self._ax.set_theta_direction(-1)  # 時計回り
        self._redraw()

    def _set_theta(self):
        self._theta = radar_factory(np.asarray(self._exclusive_dict["value"]).shape[-1])
        return self._theta

    def _update(self, kw):
        for k, v in kw.items():
            if k == "value":
                continue
            self._common_dict[k] = v

    def text(self, text, x=0, y=0, **kwargs):
        text = self._ax.text(x, y, text, **kwargs)
        self._redraw()
        return text

    def axvspan(self, xmin, xmax, ymin=0, ymax=1, **kwargs):
        result = self._ax.axvspan(xmin, xmax, ymin, ymax, **kwargs)
        self._redraw()
        return result

    def axhspan(self, ymin, ymax, xmin=0, xmax=1, **kwargs):
        result = self._ax.axhspan(ymin, ymax, xmin, xmax, **kwargs)
        self._redraw()
        return result

    def axvline(self, x=0, ymin=0, ymax=1, **kwargs):
        line = self._ax.axvline(x, ymin, ymax, **kwargs)
        self._redraw()
        return line

    def axhline(self, y=0, xmin=0, xmax=1, **kwargs):
        line = self._ax.axhline(y, xmin, xmax, **kwargs)
        self._redraw()
        return line

    def vlines(
        self, x, ymin, ymax, colors=None, linestyles="solid", label="", **kwargs
    ):
        line = self._ax.vlines(x, ymin, ymax, colors, linestyles, label, **kwargs)
        self._redraw()
        return line

    def hlines(
        self, y, xmin, xmax, colors=None, linestyles="solid", label="", **kwargs
    ):
        line = self._ax.hlines(y, xmin, xmax, colors, linestyles, label, **kwargs)
        self._redraw()
        return line
