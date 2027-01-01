from tkinter.ttk import Button

from sgg._models import _do_func, _setDefaultValues2, _update_dict

__all__ = ("TButton",)


class TButton(Button):
    def __init__(self, master=None, **kw):
        super().__init__(
            master,
            class_="TButton",
            style="TButton",
            command=lambda x=kw["command"]: _do_func(x),
            **_setDefaultValues2(kw, {"command"}),
        )
