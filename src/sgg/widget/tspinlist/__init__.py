from tkinter.ttk import Spinbox

from sgg._widget.spinlist import _Spinlist, _to_array
from sgg.models import (_do_func, _setDefaultValues1, _setDefaultValues2,
                        _update_dict)

__all__ = ("TSpinlist",)


class TSpinlist(Spinbox, _Spinlist):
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
            "invalidcommand": None,
            "justify": None,
            "name": None,
            "show": None,
            "state": "normal",
            "takefocus": None,
            "textvariable": None,
            "validate": "none",
            "validatecommand": "",
            "values": None,
            "width": None,
            "wrap": False,
        }
        return cls

    def __init__(self, master=None, cnf={}, **kw):
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kw)
        self._value = _to_array(self._default_dict["values"])
        super().__init__(
            master,
            class_="TSpinbox",
            style="TSpinbox",
            command=lambda x=self._default_dict["command"]: _do_func(x),
            values=self._value,
            **_setDefaultValues2(self._default_dict, {"command", "values"}),
        )
        self.set(self._value[0])

    def configure(self, cnf={}, **kw):
        if not cnf and not kw:
            return super().configure()
        self._default_dict = _update_dict(self._default_dict, cnf | kw)
        self._value = _to_array(self._default_dict["values"])
        return super().configure(
            values=self._value,
            command=lambda x=self._default_dict["command"]: _do_func(x),
            **_setDefaultValues2(self._default_dict, {"command", "values"}),
        )

    config = configure
