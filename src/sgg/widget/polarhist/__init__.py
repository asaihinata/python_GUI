from sgg._constant import _POLAR_PROPERTY_DICT
from sgg._graph.base.polar import Polar
from sgg._models import _setDefaultValues1, _setDefaultValues2, _update_dict
from sgg._widget.hist import _Hist

__all__ = ("Polarhist",)


class Polarhist(Polar, _Hist):
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        self._graph = self._ax.hist(
            kw["values"],
            rwidth=kw["width"],
            orientation="vertical",
            **_setDefaultValues2(kw, {"values", "orientation", "width"}),
        )
        if kw["label"] is not None:
            self._ax.legend()

    def update(self, values=None, **kw):
        self._clear()
        if values is not None:
            self._common_dict["values"] = self._exclusive_dict["values"] = values
        self._update(kw)
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)
        self._redraw()
