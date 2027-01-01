from sgg._constant import _POLAR_PROPERTY_DICT
from sgg._graph.base.polar import Polar
from sgg._models import _setDefaultValues1, _setDefaultValues2, _update_dict

__all__ = ("Polarstem",)


class Polarstem(Polar):

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._exclusive_dict = {
            "basefmt": None,
            "bottom": 0,
            "label": None,
            "linefmt": None,
            "markerfmt": None,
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
        self._graph = self._ax.stem(
            kw["x"],
            kw["y"],
            orientation="vertical",
            **_setDefaultValues2(kw, {"x", "y"}),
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
