from sgg.version import _check_module_versions

__all__ = ("_Bar", "_Waterfall")


class _Waterfall:
    @property
    def bottoms(self):
        _check_module_versions("matplotlib", "3.11")
        return self._graph.bottoms

    @property
    def tops(self):
        _check_module_versions("matplotlib", "3.11")
        return self._graph.tops

    @property
    def position_centers(self):
        _check_module_versions("matplotlib", "3.11")
        return self._graph.position_centers


class _Bar(_Waterfall):
    def bar_label(
        self, labels=None, *, fmt="%g", label_type="edge", padding=0, **kwargs
    ):
        if label_type not in ("edge", "center"):
            label_type = "edge"
        barlabel = self._ax.bar_label(
            self._graph,
            labels,
            fmt=fmt,
            label_type=label_type,
            padding=padding,
            **kwargs,
        )
        self._redraw()
        return barlabel
