from tkinter import Spinbox

from numpy import ndarray

from sgg.models import (_do_func, _setDefaultValues1, _setDefaultValues2,
                        _update_dict)

__all__ = ("Spinlist",)


def _to_array(arr):
    if isinstance(arr, range):
        return list(arr)
    elif isinstance(arr, ndarray):
        return arr.tolist()
    elif isinstance(arr, list | tuple):
        return arr
    raise TypeError


class Spinlist(Spinbox):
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
            "highlightbackground": None,
            "highlightcolor": None,
            "highlightthickness": None,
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
            "textvariable": None,
            "validate": "none",
            "validatecommand": "",
            "vcmd": "",
            "values": None,
            "width": 20,
            "wrap": False,
        }
        return cls

    def __init__(self, master=None, cnf={}, **kw):
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kw)
        self._value = _to_array(self._default_dict["values"])
        super().__init__(
            master,
            values=self._value,
            command=lambda x=self._default_dict["command"]: _do_func(x),
            **_setDefaultValues2(self._default_dict, {"command", "values"}),
        )

    def __len__(self):
        self._val_check()
        return len(self._value)

    def __iter__(self):
        self._val_check()
        return iter(self._value)

    def __contains__(self, item):
        self._val_check()
        return item in self._value

    def __reversed__(self):
        self._val_check()
        return reversed(self._value)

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

    def _val_check(self):
        if not isinstance(self._value, list | tuple):
            raise NameError("値が存在しません")
