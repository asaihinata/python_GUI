from tkinter import Scale as tkscale

from sgg._models import _do_func, _setDefaultValues

__all__ = ("Scale",)


class Scale(tkscale):
    def __init__(self, master=None, **kw):
        super().__init__(
            master,
            command=lambda _: _do_func(kw["command"]),
            **_setDefaultValues(kw, {"command"}),
        )
