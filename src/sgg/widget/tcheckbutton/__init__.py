from tkinter import BooleanVar
from tkinter.ttk import Checkbutton

from sgg._models import _do_func, _setDefaultValues2

__all__ = ("TCheckbutton",)


class TCheckbutton(Checkbutton):
    _group_setting = {}
    _count = 0

    def __init__(self, master=None, **kw):
        groupname = kw["group"]
        if not isinstance(groupname, str):
            groupname = "default"
        self._variable = BooleanVar(
            value=False, name=f"TCheckbutton_{groupname}_{TCheckbutton._count}"
        )
        TCheckbutton._count = TCheckbutton._count + 1
        super().__init__(
            master,
            class_="TCheckbutton",
            style="TCheckbutton",
            variable=self._variable,
            command=lambda x=kw["command"]: _do_func(x),
            onvalue=True,
            offvalue=False,
            **_setDefaultValues2(kw, {"variable", "command", "group"}),
        )
        if groupname in self._group_setting:
            self._group_setting[groupname].append(self)
        else:
            self._group_setting[groupname] = [self]

    def __bool__(self):
        return self._variable.get()

    def get(self):
        return self._variable.get()

    def set(self, value):
        if not isinstance(value, bool):
            raise TypeError("値の型が不正です")
        self._variable.set(value=value)
