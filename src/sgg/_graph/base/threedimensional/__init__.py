from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

from sgg._graph._axes import _AXES3D
from sgg._graph._base import _Top_Graph
from sgg._models import _setDefaultValues1

__all__ = ("ThreeDimensional",)


class ThreeDimensional(_Top_Graph, _AXES3D):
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
            "xlabel": None,
            "ylabel": None,
            "zlabel": None,
        }
        return cls

    def __init__(self, cnf={}, **kwargs):
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kwargs)
        self._fig = Figure(
            figsize=(5, 4),
            dpi=self._default_dict["dpi"],
            facecolor=self._default_dict["facecolor"],
            edgecolor=self._default_dict["edgecolor"],
        )
        self._ax: Axes3D = self._fig.add_subplot(111, projection="3d")
        self._set_style()

    def _set_style(self):
        dicts = self._default_dict
        ax = self._ax
        if dicts["grid"]:
            self._ax.grid(
                alpha=dicts["grid_alpha"],
                axis=dicts["grid_axis"],
                color=dicts["grid_color"],
                linestyle=dicts["grid_linestyle"],
                linewidth=dicts["grid_linewidth"],
                which=dicts["grid_which"],
            )
        ax.set_title(dicts["title"])
        ax.set_xlabel(dicts["xlabel"])
        ax.set_ylabel(dicts["ylabel"])
        ax.set_zlabel(dicts["zlabel"])

    def disable_mouse_rotation(self):
        self._ax.disable_mouse_rotation()

    def view_init(
        self, elev=None, azim=None, roll=None, vertical_axis="z", share=False
    ):
        if vertical_axis not in {"x", "y", "z"}:
            vertical_axis = "z"
        self._ax.view_init(elev, azim, roll, vertical_axis, share)

    def Text(self, text, x=0, y=0, z=0, zdir=None, **kwargs):
        text = self._ax.text(x, y, z, text, zdir, **kwargs)
        self._redraw()
        return text
