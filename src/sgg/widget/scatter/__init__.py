import numpy as np

from sgg._constant import _TWODIMENSIONAL_PROPERTY_DICT
from sgg._graph.base.twodimensional import TwoDimensional
from sgg.models import _setDefaultValues1, _setDefaultValues2, _update_dict

__all__ = ("Scatter",)


class Scatter(TwoDimensional):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._exclusive_dict = {
            "alpha": None,
            "c": None,
            "cmap": None,
            "colorizer": None,
            "edgecolors": None,
            "label": None,
            "linestyle": "-",
            "linewidths": None,
            "marker": None,
            "norm": None,
            "plotnonfinite": False,
            "regressionanalysis": False,
            "regressionanalysis_type": 1,
            "s": None,
            "vmax": None,
            "vmin": None,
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
        self._graph = self._ax.scatter(
            kw["x"],
            kw["y"],
            **_setDefaultValues2(
                kw, {"x", "y", "regressionanalysis_type", "regressionanalysis"}
            ),
        )
        if kw["regressionanalysis"]:
            deg = kw["regressionanalysis_type"]
            if not isinstance(deg, int):
                raise TypeError("regressionanalysis_typeにはint型で指定してください")
            elif deg < 0:
                raise ValueError(
                    "regressionanalysis_typeには正の整数を指定してください"
                )
            x, y = self._graph.get_offsets().T
            poly_func = np.poly1d(np.polyfit(x, y, deg=kw["regressionanalysis_type"]))
            x_smooth = np.linspace(x.min(), x.max(), 100)
            self._graph = (
                self._graph,
                self._ax.plot(x_smooth, poly_func(x_smooth)),
            )
        if kw["label"] is not None:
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

    def point_coordinates(self):
        target = self._graph[0] if isinstance(self._graph, tuple) else self._graph
        x, y = target.get_offsets().T
        return x, y
