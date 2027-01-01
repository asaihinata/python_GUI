from sgg._constant import _POLAR_PROPERTY_DICT
from sgg._graph.base.polar import Polar
from sgg._models import _setDefaultValues1, _setDefaultValues2, _update_dict
from sgg._widget.plot import _Plot

__all__ = ("Polarplot",)


class Polarplot(Polar, _Plot):

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._exclusive_dict = {
            "antialiased": None,
            "color": None,
            "dash_capstyle": None,
            "dash_joinstyle": None,
            "drawstyle": None,
            "fillstyle": None,
            "gapcolor": None,
            "label": None,
            "linestyle": None,
            "linewidth": None,
            "marker": None,
            "markeredgecolor": None,
            "markeredgewidth": None,
            "markerfacecolor": None,
            "markerfacecoloralt": "none",
            "markersize": None,
            "markevery": None,
            "pickradius": 5,
            "solid_capstyle": None,
            "solid_joinstyle": None,
            "x": None,
            "y": None,
        }
        cls._common_dict = cls._exclusive_dict | _POLAR_PROPERTY_DICT
        return cls

    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        self._graph = self._ax.plot(
            kw["x"], kw["y"], **_setDefaultValues2(kw, {"x", "y"})
        )
        if kw["label"] is not None:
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
