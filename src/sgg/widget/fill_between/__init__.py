from sgg._constant import _TWODIMENSIONAL_PROPERTY_DICT
from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues1, _setDefaultValues2, _update_dict

__all__ = ("Fill_Between",)


class Fill_Between(TwoDimensional):
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        self._graph = self._ax.fill_between(
            kw["x"], kw["y1"], kw["y2"], **_setDefaultValues2(kw, {"x", "y1", "y2"})
        )
        if kw["label"] is not None:
            self._ax.legend()
        self._redraw()

    def update(self, x=None, y1=None, y2=None, **kw):
        self._clear()
        self._update(kw)
        if x is not None:
            self._common_dict["x"] = self._exclusive_dict["x"] = x
        if y1 is not None:
            self._common_dict["y1"] = self._exclusive_dict["y1"] = y1
        if y2 is not None:
            self._common_dict["y2"] = self._exclusive_dict["y2"] = y2
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)
