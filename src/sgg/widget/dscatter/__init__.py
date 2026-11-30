"""
References:
    https://matplotlib.org/stable/api/_as_gen/mpl_toolkits.mplot3d.axes3d.Axes3D.scatter.html
"""

from sgg._constant import _THREEDIMENSIONAL_PROPERTY_DICT
from sgg._graph.base.threedimensional import ThreeDimensional
from sgg.models import _setDefaultValues1, _setDefaultValues2, _update_dict

__all__ = ("DScatter",)


class DScatter(ThreeDimensional):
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
            "s": 20,
            "zdir": "z",
            "vmax": None,
            "vmin": None,
            "x": None,
            "y": None,
            "z": 0,
        }
        cls._default_dict = cls._exclusive_dict | _THREEDIMENSIONAL_PROPERTY_DICT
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
            kw["x"], kw["y"], kw["z"], **_setDefaultValues2(kw, {"x", "y", "z"})
        )
        if kw["label"] is not None:
            self._ax.legend()

    def update(self, x=None, y=None, z=None, **kw):
        self._clear()
        if x is not None:
            self._default_dict["x"] = self._exclusive_dict["x"] = x
        if y is not None:
            self._default_dict["y"] = self._exclusive_dict["y"] = y
        if z is not None:
            self._default_dict["z"] = self._exclusive_dict["z"] = z
        self._update(kw)
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)
        self._redraw()

    def coordinate(self, position=None):
        if isinstance(position, str):
            position = position.lower()
        if position == "x":
            return self._graph._offsets3d[0]
        elif position == "y":
            return self._graph._offsets3d[1]
        elif position == "z":
            return self._graph._offsets3d[2]
        else:
            return self._graph._offsets3d

    def coordinate_x(self):
        return self.coordinate("x")

    def coordinate_y(self):
        return self.coordinate("y")

    def coordinate_z(self):
        return self.coordinate("z")
