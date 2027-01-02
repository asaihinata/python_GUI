import copy

from matplotlib.figure import Figure

from sgg._graph._axes import _AXESPOLAR
from sgg._graph._base import _Top_Graph
from sgg._models import _getdictkv

__all__ = ("Polar",)


class Polar(_Top_Graph, _AXESPOLAR):

    def __new__(cls, **kw):
        cls = super().__new__(cls)
        cls._kwargs_dict = copy.copy(kw)
        cls._common_set = set(
            [
                "dpi",
                "edgecolor",
                "facecolor",
                "grid",
                "theta_direction",
                "theta_offset",
                "theta_zero_location_loc",
                "theta_zero_location_offset",
                "title",
            ]
        )
        cls._common_dict = dict()
        for key in cls._common_set:
            if key in kw:
                cls._common_dict[key] = kw.pop(key)
        cls._exclusive_dict = kw
        return cls

    def __init__(self, **kw):
        self._fig = Figure(
            figsize=(5, 4), **_getdictkv(kw, "dpi", "facecolor", "edgecolor")
        )
        self._ax = self._fig.add_subplot(111, projection="polar")
        self._set_style()

    def _set_style(self):
        if self._common_dict["grid"]:
            self._ax.grid(True)
        self._ax.set_title(self._common_dict["title"])
        self._ax.set_theta_direction(1 if self._common_dict["theta_direction"] else -1)
        self._ax.set_theta_offset(self._common_dict["theta_offset"])
        self._ax.set_theta_zero_location(
            self._common_dict["theta_zero_location_loc"],
            self._common_dict["theta_zero_location_offset"],
        )
        self._redraw()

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
