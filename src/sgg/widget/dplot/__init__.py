"""
References:
    https://matplotlib.org/stable/api/_as_gen/mpl_toolkits.mplot3d.axes3d.Axes3D.plot.html
"""

from sgg._graph.base.threedimensional import ThreeDimensional
from sgg._models import _setDefaultValues, _update_dict
from sgg._widget.plot import _Plot3D

__all__ = ("DPlot",)


class DPlot(ThreeDimensional, _Plot3D):
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        self._graph = self._ax.plot(
            kw["x"], kw["y"], kw["z"], **_setDefaultValues(kw, {"x", "y", "z"})
        )
        if kw["label"] is not None:
            self._ax.legend()
        self._redraw()

    def update(self, x=None, y=None, z=None, **kw):
        self._clear()
        if x is not None:
            self._common_dict["x"] = self._exclusive_dict["x"] = x
        if y is not None:
            self._common_dict["y"] = self._exclusive_dict["y"] = y
        if z is not None:
            self._common_dict["z"] = self._exclusive_dict["z"] = z
        self._update(kw)
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)
        self._redraw()
