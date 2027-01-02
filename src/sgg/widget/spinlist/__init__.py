from tkinter import Spinbox

from sgg._models import _do_func, _setDefaultValues
from sgg._widget.spinlist import _Spinlist, _to_array

__all__ = ("Spinlist",)


class Spinlist(Spinbox, _Spinlist):
    def __init__(self, master=None, **kw):
        self._value = _to_array(kw["values"])
        super().__init__(
            master,
            values=self._value,
            command=lambda x=kw["command"]: _do_func(x),
            **_setDefaultValues(kw, {"command", "values"}),
        )
