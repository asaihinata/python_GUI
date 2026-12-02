from numbers import Real
from tkinter import DoubleVar, IntVar, Spinbox

from sgg.models import (_do_func, _setDefaultValues1, _setDefaultValues2,
                        _update_dict)

__all__ = ("SpinNumber",)


class SpinNumber(Spinbox):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._default_dict = {
            "activebackground": None,
            "background": None,
            "bd": None,
            "bg": None,
            "border": None,
            "borderwidth": None,
            "buttonbackground": None,
            "buttoncursor": "",
            "buttondownrelief": None,
            "buttonuprelief": None,
            "command": None,
            "cursor": "xterm",
            "disabledbackground": None,
            "disabledforeground": None,
            "exportselection": True,
            "fg": None,
            "font": None,
            "foreground": None,
            "format": "",
            "from_": 0.0,
            "highlightbackground": None,
            "highlightcolor": None,
            "highlightthickness": None,
            "increment": 1.0,
            "insertbackground": None,
            "insertborderwidth": 0,
            "insertofftime": 300,
            "insertontime": 600,
            "insertwidth": None,
            "invalidcommand": "",
            "invcmd": "",
            "justify": "left",
            "name": None,
            "readonlybackground": None,
            "relief": "sunken",
            "repeatdelay": 400,
            "repeatinterval": 100,
            "selectbackground": None,
            "selectborderwidth": None,
            "selectforeground": None,
            "state": "normal",
            "takefocus": "",
            "value": 0.0,
            "to": 100.0,
            "validate": "none",
            "validatecommand": "",
            "vcmd": "",
            "width": 20,
            "wrap": False,
        }
        return cls

    def __init__(self, master=None, cnf={}, **kw):
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kw)
        to = self._default_dict["to"]
        from_ = self._default_dict["from_"]
        if not isinstance(to, Real):
            raise TypeError
        if not isinstance(from_, Real):
            raise TypeError
        if to < from_:
            to, from_ = from_, to
        val = self._default_dict["value"]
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
            command=lambda x=self._default_dict["command"]: _do_func(x),
            textvariable=self._textvariable,
            from_=from_,
            to=to,
            **_setDefaultValues2(
                self._default_dict,
                {"command", "values", "value", "textvariable", "from_", "to"},
            ),
        )

    def __int__(self):
        return int(self._textvariable.get())

    def __float__(self):
        return float(self._textvariable.get())

    def __complex__(self):
        return complex(self._textvariable.get())

    def __format__(self, format_spec):
        self.configure(format=format_spec)
        self._default_dict["format"] = format_spec

    format = __format__

    def set(self,value):
        if not isinstance(value, Real):
            raise TypeError
        self._textvariable.set(value)

    def configure(self, cnf={}, **kw):
        if not cnf and not kw:
            return super().configure()
        self._default_dict = _update_dict(self._default_dict, cnf | kw)
        return super().configure(
            command=lambda x=self._default_dict["command"]: _do_func(x),
            **_setDefaultValues2(self._default_dict,{"command", "values", "value"}),
        )

    config = configure
