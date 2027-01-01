from tkinter import Listbox as tklistbox
from tkinter import Variable

from sgg._models import _setDefaultValues2, _to_list

__all__ = ("Listbox",)


class Listbox(tklistbox):
    def __init__(self, master=None, **kw):
        values = kw.get("values")
        if values is None:
            values = [""]
        else:
            values = _to_list(values)
        super().__init__(
            master,
            listvariable=Variable(value=values),
            **_setDefaultValues2(kw, {"values"}),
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
        values = kw.get("values")
        if values is not None:
            values = _to_list(values)
        super().configure(
            listvariable=Variable(value=values),
            **_setDefaultValues2(kw, {"values"}),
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
