import numpy as np
from matplotlib.figure import Figure

from sgg._graph._axes import _AXESPOLAR
from sgg._graph._base import _Top_Graph
from sgg._graph.base.radar.custom import radar_factory
from sgg._models import _setDefaultValues1

__all__ = ("Radar",)


class Radar(_Top_Graph, _AXESPOLAR):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._default_dict = {
            "dpi": 100,
            "edgecolor": None,
            "facecolor": None,
            "grid": True,
            "grid_alpha": 0.5,
            "grid_axis": "both",
            "grid_color": "gray",
            "grid_linestyle": "--",
            "grid_linewidth": 0.7,
            "grid_which": "major",
            "title": None,
        }
        return cls

    def __init__(self, cnf={}, **kwargs):
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kwargs)
        self._set_theta()
        self._fig = Figure(
            figsize=(5, 4),
            dpi=self._default_dict["dpi"],
            facecolor=self._default_dict["facecolor"],
            edgecolor=self._default_dict["edgecolor"],
        )
        self._ax = self._fig.add_subplot(111, projection="radar")
        self._set_style()

    def _set_style(self):
        dicts = self._default_dict
        ax = self._ax
        if dicts["grid"]:
            ax.grid(
                alpha=dicts["grid_alpha"],
                axis=dicts["grid_axis"],
                color=dicts["grid_color"],
                linestyle=dicts["grid_linestyle"],
                linewidth=dicts["grid_linewidth"],
                which=dicts["grid_which"],
            )
        self._set_theta()
        ax.set_title(dicts["title"])
        ax.set_xticks(self._theta)
        ax.set_theta_zero_location("N")  # 方向の決定
        ax.set_theta_direction(-1)  # 時計回り

    def _set_theta(self):
        self._theta = radar_factory(np.asarray(self._default_dict["value"]).shape[-1])
        return self._theta

    def _update(self, kw):
        for k, v in kw.items():
            if k == "value":
                continue
            self._default_dict[k] = v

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
