import copy

from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

from sgg._graph._axes import _AXES3D
from sgg._graph._base import _Top_Graph
from sgg._models import _getdictkv

__all__ = ("ThreeDimensional",)


class ThreeDimensional(_Top_Graph, _AXES3D):
    def __new__(cls, **kw):
        cls = super().__new__(cls)
        cls._kwargs_dict = copy.copy(kw)
        cls._common_set = set(
            [
                "dpi",
                "facecolor",
                "edgecolor",
                "grid",
                "xlabel",
                "ylabel",
                "zlabel",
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
        self._ax: Axes3D = self._fig.add_subplot(111, projection="3d")
        self._set_style()

    def _set_style(self):
        if self._common_dict["grid"]:
            self._ax.grid(True)
        self._ax.set_title(self._common_dict["title"])
        self._ax.set_xlabel(self._common_dict["xlabel"])
        self._ax.set_ylabel(self._common_dict["ylabel"])
        self._ax.set_zlabel(self._common_dict["zlabel"])
        self._redraw()

    def disable_mouse_rotation(self):
        self._ax.disable_mouse_rotation()

    def view_init(self, elev=None, azim=None, roll=None, vertical="z", share=False):
        if vertical not in {"x", "y", "z"}:
            vertical = "z"
        self._ax.view_init(elev, azim, roll, vertical, share)

    def text(self, text, x=0, y=0, z=0, zdir=None, **kwargs):
        text = self._ax.text(x, y, z, text, zdir, **kwargs)
        self._redraw()
        return text
