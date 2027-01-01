from tkinter.ttk import Scale

from sgg._models import _do_func, _setDefaultValues2

__all__ = ("TScale",)


class TScale(Scale):
    def __init__(self, master=None, **kw):
        orient = kw["orient"]
        if orient not in ("horizontal", "vertical"):
            orient = "horizontal"
        stylename = "Horizontal.TScale" if orient == "horizontal" else "Vertical.TScale"
        super().__init__(
            master,
            class_="TScale",
            style=stylename,
            command=lambda _: _do_func(kw["command"]),
            **_setDefaultValues2(kw, {"command"}),
        )
