"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.bar.html
    https://matplotlib.org/stable/api/container_api.html#matplotlib.container.BarContainer
"""

import numpy as np

from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues2, _update_dict
from sgg.exceptions import FraudAxis

__all__ = ("StackedBar",)


class StackedBar(TwoDimensional):
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        y = np.asarray(kw.get("y"))
        yshape = y.shape
        if y.ndim != 2:
            raise FraudAxis(2, y.ndim)
        bottom = np.zeros(yshape[1])
        label = kw.get("label", None)
        if label is not None and not np.isscalar(label):
            label = np.asarray(label)
            if label.ndim != 1:
                raise FraudAxis(1, label.ndim)
            if yshape[0] != label.shape[0]:
                raise ValueError("'y'と'label'のサイズが合いません")
        self._graph = []
        for i, ys in enumerate(y):
            self._graph.append(
                self._ax.bar(
                    kw["x"],
                    ys,
                    label=None if label is None else label[min(i, len(label) - 1)],
                    bottom=bottom,
                    **_setDefaultValues2(kw, {"x", "y", "bottom", "label"}),
                )
            )
            bottom += ys
        if label is not None:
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
