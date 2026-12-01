from tkinter.ttk import Spinbox

from numpy import ndarray

from sgg.models import (_do_func, _setDefaultValues1, _setDefaultValues2,
                        _update_dict)

__all__ = ("TSpinNumber",)


class TSpinNumber(Spinbox):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._default_dict = {
            "background": None,
            "command": None,
            "cursor": "",
            "exportselection": None,
            "font": None,
            "foreground": None,
            "format": "",
            "from_": 0.0,
            "increment": 1.0,
            "invalidcommand": None,
            "justify": None,
            "name": None,
            "show": None,
            "state": "normal",
            "takefocus": None,
            "textvariable": None,
            "to": 100.0,
            "validate": "none",
            "validatecommand": "",
            "width": None,
            "wrap": False,
        }
        return cls

    def __init__(self, master=None, cnf={}, **kw):
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kw)
        super().__init__(
            master,
            class_="TSpinbox",
            style="TSpinbox",
            command=lambda x=self._default_dict["command"]: _do_func(x),
            **_setDefaultValues2(self._default_dict, {"command", "values"}),
        )
        self.set(0 if self._value is None else self._value[0])

    def __int__(self):
        return int(self.get())

    def __float__(self):
        return float(self.get())

    def __complex__(self):
        return complex(self.get())

    def configure(self, cnf={}, **kw):
        if not cnf and not kw:
            return super().configure()
        self._default_dict = _update_dict(self._default_dict, cnf | kw)
        return super().configure(
            command=lambda x=self._default_dict["command"]: _do_func(x),
            **_setDefaultValues2(self._default_dict, {"command"}),
        )

    config = configure
