"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.bar.html
    https://matplotlib.org/stable/api/container_api.html#matplotlib.container.BarContainer
"""

import numpy as np

from sgg._constant import _TWODIMENSIONAL_PROPERTY_DICT
from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues1, _setDefaultValues2, _update_dict
from sgg.exceptions import FraudAxis

__all__ = ("PercentageBar",)


class PercentageBar(TwoDimensional):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._exclusive_dict = {
            "align": "center",
            "label": None,
            "width": 0.8,
            "log": False,
            "x": None,
            "y": None,
        }
        cls._default_dict = cls._exclusive_dict | _TWODIMENSIONAL_PROPERTY_DICT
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
        x = kw.get("x")
        y = np.asarray(kw.get("y"))
        yshape = y.shape
        if y.ndim != 2:
            raise FraudAxis(2, y.ndim)
        if label is not None and not np.isscalar(label):
            label = np.asarray(label)
            if label.ndim != 1:
                raise FraudAxis(1, label.ndim)
            if yshape[0] != label.shape[0]:
                raise ValueError("'y'と'label'のサイズが合いません")
        y = y / y.sum(axis=0, keepdims=True)
        bottom = np.vstack([np.zeros(yshape[1]), np.cumsum(y, axis=0)[:-1]])
        label = kw.get("label", None)
        if label is None:
            self._graph = [
                self._ax.bar(
                    x,
                    ys,
                    bottom=bottom[i],
                    **_setDefaultValues2(kw, {"x", "y", "left", "label"}),
                )
                for i, ys in enumerate(y)
            ]
        else:
            self._graph = [
                self._ax.bar(
                    x,
                    ys,
                    bottom=bottom[i],
                    label=label[i],
                    **_setDefaultValues2(kw, {"x", "y", "left", "label"}),
                )
                for i, ys in enumerate(y)
            ]
            self._ax.legend()

    def update(self, x=None, y=None, **kw):
        self._clear()
        if x is not None:
            self._default_dict["x"] = self._exclusive_dict["x"] = x
        if y is not None:
            self._default_dict["y"] = self._exclusive_dict["y"] = y
        self._update(kw)
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)
        self._redraw()
