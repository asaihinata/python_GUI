from numbers import Real
from tkinter import DoubleVar, IntVar, Spinbox

from sgg._models import _do_func, _setDefaultValues1, _setDefaultValues2, _update_dict
from sgg._widget.spinnumber import _Spinnumber

__all__ = ("SpinNumber",)


class SpinNumber(Spinbox, _Spinnumber):
    def __init__(self, master=None, **kw):
        to = kw["to"]
        from_ = kw["from_"]
        if not isinstance(to, Real):
            raise TypeError
        if not isinstance(from_, Real):
            raise TypeError
        if to < from_:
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
            command=lambda x=kw["command"]: _do_func(x),
            textvariable=self._textvariable,
            from_=from_,
            to=to,
            **_setDefaultValues2(
                kw,
                {"command", "values", "value", "textvariable", "from_", "to"},
            ),
        )

    def configure(self, cnf={}, **kw):
        if not cnf and not kw:
            return super().configure()
        cnf.update(kw)
        super().configure(
            command=lambda x=kw.get("command"): _do_func(x),
            **_setDefaultValues2(kw, {"command", "values", "value"}),
        )
