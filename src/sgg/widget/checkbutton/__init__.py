from tkinter import BooleanVar
from tkinter import Checkbutton as tkcheckbutton

from sgg._models import _do_func, _setDefaultValues2

__all__ = ("Checkbutton",)


class Checkbutton(tkcheckbutton):
    _group_setting = {}
    _count = 0

    def __init__(self, master=None, **kw):
        groupname = kw["group"]
        if not isinstance(groupname, str):
            groupname = "default"
        self._variable = BooleanVar(
            value=False, name=f"Checkbutton_{groupname}_{Checkbutton._count}"
        )
        Checkbutton._count = Checkbutton._count + 1
        super().__init__(
            master,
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

    def configure(self, cnf={}, **kw):
        if not cnf and not kw:
            return super().configure()
        cnf.update(kw)
        if "command" in cnf:
            super().configure(
                command=lambda x=cnf["command"]: _do_func(x),
                **_setDefaultValues2(cnf, {"variable", "command", "group"}),
            )
        else:
            super().configure(
                **_setDefaultValues2(cnf, {"variable", "group"}),
            )

    config = configure

    def get(self):
        return self._variable.get()

    def set(self, value):
        if not isinstance(value, bool):
            raise TypeError("値の型が不正です")
        self._variable.set(value=value)
