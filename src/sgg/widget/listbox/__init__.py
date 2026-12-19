from tkinter import Listbox as tklistbox
from tkinter import Variable

from sgg._models import (_setDefaultValues1, _setDefaultValues2, _to_list,
                         _update_dict)

__all__ = ("Listbox",)


class Listbox(tklistbox):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._default_dict = {
            "activestyle": None,
            "background": None,
            "bd": 1,
            "bg": None,
            "border": 1,
            "borderwidth": 1,
            "cursor": "",
            "disabledforeground": None,
            "exportselection": 1,
            "fg": None,
            "font": None,
            "foreground": None,
            "height": 5,
            "highlightbackground": None,
            "highlightcolor": None,
            "highlightthickness": None,
            "justify": "left",
            "name": None,
            "relief": None,
            "selectbackground": None,
            "selectborderwidth": 0,
            "selectforeground": None,
            "state": "normal",
            "takefocus": "",
            "values": None,
            "width": 20,
        }
        return cls

    def __init__(self, master=None, cnf={}, **kw):
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kw)
        values = self._default_dict["values"]
        if values is None:
            values = [""]
        else:
            values = _to_list(values)
        super().__init__(
            master,
            listvariable=Variable(value=values),
            **_setDefaultValues2(self._default_dict, {"values"}),
        )

    def __len__(self):
        return self.size()

    def __iter__(self):
        return iter(self.get(0, "end"))

    def __contains__(self, items):
        return items in self.get(0, "end")

    def configure(self, cnf={}, **kw):
        if not cnf and not kw:
            return super().configure()
        self._default_dict = _update_dict(self._default_dict, cnf | kw)
        values = self._default_dict.get("values")
        if values is not None:
            values = _to_list(values)
        super().configure(
            listvariable=Variable(value=values),
            **_setDefaultValues2(self._default_dict, {"values"}),
        )

    config = configure

    def all_items(self):
        return self.get(0, "end")

    def add_height(self, add, /):
        if not isinstance(add, int):
            raise TypeError('"add"の型が不正です')
        self.config(height=self.cget("height") + add)

    def max_set_height(self):
        return self.config(height=self.size())
