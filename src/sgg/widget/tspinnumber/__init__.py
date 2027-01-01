from numbers import Real
from tkinter import DoubleVar, IntVar
from tkinter.ttk import Spinbox

from sgg._models import _do_func, _setDefaultValues2
from sgg._widget.spinnumber import _Spinnumber

__all__ = ("TSpinNumber",)


class TSpinNumber(Spinbox, _Spinnumber):
    def __init__(self, master=None, **kw):
        to = kw["to"]
        from_ = kw["from_"]
        if not isinstance(to, Real):
            raise TypeError
        if not isinstance(from_, Real):
            raise TypeError
        if to <= from_:
            to, from_ = from_, to
        val = kw["value"]
        if not (from_ <= val <= to):
            val = from_
        if isinstance(val, int):
            self._textvariable = IntVar(value=val)
        elif isinstance(val, float):
            self._textvariable = DoubleVar(value=val)
        else:
            raise TypeError
        super().__init__(
            master,
            class_="TSpinbox",
            style="TSpinbox",
            command=lambda x=kw["command"]: _do_func(x),
            textvariable=self._textvariable,
            from_=from_,
            to=to,
            **_setDefaultValues2(
                kw,
                {"command", "values", "value", "textvariable", "from_", "to"},
            ),
        )
