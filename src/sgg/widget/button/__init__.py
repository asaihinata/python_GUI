from tkinter import Button as tkbutton

from sgg._models import _do_func, _setDefaultValues2

__all__ = ("Button",)


class Button(tkbutton):
    def __init__(self, master=None, **kw):
        super().__init__(
            master,
            command=lambda x=kw["command"]: _do_func(x),
            **_setDefaultValues2(kw, {"command"}),
        )
