"""
グループ棒グラフのオブジェクトが入ったモジュール

References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.grouped_bar.html
"""

import numpy as np

from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues2, _update_dict
from sgg.exceptions import FraudAxis
from sgg.version import _check_module_versions

__all__ = ("GroupBar",)


class GroupBar(TwoDimensional):
    def __init__(self, **kw):
        _check_module_versions("matplotlib", "3.11")
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        y = np.asarray(kw.get("y"))
        yndim = y.ndim
        if yndim == 1:
            y = y[:, None]
        elif 2 < yndim | yndim < 1:
            raise FraudAxis("配列の次元数が不正です")
        x = kw.get("x")
        if x is None:
            x = np.arange(y.shape[1])
        self._graph = self._ax.grouped_bar(
            y, tick_labels=x, **_setDefaultValues2(kw, {"x", "y"})
        )
        if kw["labels"] is not None:
            self._ax.legend()
        self._redraw()

    def update(self, x=None, y=None, **kw):
        self._clear()
        self._update(kw)
        if x is not None:
            self._common_dict["x"] = self._exclusive_dict["x"] = x
        if y is not None:
            self._common_dict["y"] = self._exclusive_dict["y"] = y
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)

    def bar_label(self, labels=None, *, fmt="%g", label_type="edge", padding=0, **kw):
        barlabel = [
            self._ax.bar_label(
                container, labels, fmt=fmt, label_type=label_type, padding=padding, **kw
            )
            for container in self._graph.bar_containers
        ]
        self._redraw()
        return barlabel

    @property
    def bar_containers(self):
        return self._graph.bar_containers
