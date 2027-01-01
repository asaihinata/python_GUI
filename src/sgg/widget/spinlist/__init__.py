from tkinter import Spinbox

from sgg._models import _do_func, _setDefaultValues2
from sgg._widget.spinlist import _Spinlist, _to_array

__all__ = ("Spinlist",)


class Spinlist(Spinbox, _Spinlist):
    def __init__(self, master=None, **kw):
        self._value = _to_array(kw["values"])
        super().__init__(
            master,
            values=self._value,
            command=lambda x=kw["command"]: _do_func(x),
            **_setDefaultValues2(kw, {"command", "values"}),
        )

    def configure(self, cnf={}, **kw):
        if not cnf and not kw:
            return super().configure()
        cnf.update(kw)
        if "values" in kw:
            self._value = _to_array(cnf["values"])
        if "command" in cnf:
            super().configure(
                values=self._value,
                command=lambda x=cnf["command"]: _do_func(x),
                **_setDefaultValues2(cnf, {"command", "values"}),
            )
        else:
            super().configure(values=self._value, **_setDefaultValues2(cnf, {"values"}))
