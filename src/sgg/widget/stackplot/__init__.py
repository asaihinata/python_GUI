from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _update_dict

__all__ = ("Stackplot",)


class Stackplot(TwoDimensional):
    def __init__(self, **kw):
        super().__init__(**kw)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        self._graph = self._ax.stackplot(
            kw["x"],
            kw["y"],
            colors=kw["colors"],
            labels=kw["labels"],
            hatch=kw["hatch"],
            baseline=kw["baseline"],
        )
        if len(kw["labels"]):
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
