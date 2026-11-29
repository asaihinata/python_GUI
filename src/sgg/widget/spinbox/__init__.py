from tkinter import Spinbox as tkspinbox

from numpy import ndarray

from sgg.models import (_do_func, _setDefaultValues1, _setDefaultValues2,
                        _update_dict)

__all__ = ("Spinbox",)


def _to_array(arr):
    if isinstance(arr, range):
        return tuple(arr)
    elif isinstance(arr, ndarray):
        return arr.tolist()
    return arr


class Spinbox(tkspinbox):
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
            "from_": 100.0,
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
            "textvariable": None,
            "to": 0.0,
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
        super().__init__(
            master,
            values=_to_array(self._default_dict["values"]),
            command=lambda x=self._default_dict["command"]: _do_func(x),
            **_setDefaultValues2(self._default_dict, {"command", "values"}),
        )

    def __int__(self):
        return int(self.get())

    def __float__(self):
        return float(self.get())

    def configure(self, cnf={}, **kw):
        if not cnf and not kw:
            return super().configure()
        self._default_dict = _update_dict(self._default_dict, cnf | kw)
        return super().configure(
            command=lambda x=self._default_dict["command"]: _do_func(x),
            **_setDefaultValues2(self._default_dict, {"command"}),
        )

    config = configure
