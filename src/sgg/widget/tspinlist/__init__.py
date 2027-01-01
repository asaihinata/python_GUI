from tkinter.ttk import Spinbox

from sgg._models import _do_func, _setDefaultValues2
from sgg._widget.spinlist import _Spinlist, _to_array

__all__ = ("TSpinlist",)


class TSpinlist(Spinbox, _Spinlist):
    def __init__(self, master=None, **kw):
        self._value = _to_array(kw["values"])
        super().__init__(
            master,
            class_="TSpinbox",
            style="TSpinbox",
            command=lambda x=kw["command"]: _do_func(x),
            values=self._value,
            **_setDefaultValues2(kw, {"command", "values"}),
        )
        self.set(self._value[0])
