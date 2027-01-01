from tkinter import BooleanVar
from tkinter.ttk import Radiobutton

from sgg._models import _do_func, _setDefaultValues2

__all__ = ("TRadiobutton",)


class TRadiobutton(Radiobutton):
    _group_setting = {}

    def __init__(self, master=None, **kw):
        groupname = kw["group"]
        if not isinstance(groupname, str):
            groupname = "default"
        if groupname in self._group_setting:
            var = self._group_setting[groupname]
        else:
            var = BooleanVar(value=True, name=f"TRadio_{groupname}")
            self._group_setting[groupname] = var
        super().__init__(
            master,
            variable=var,
            value=self,
            command=lambda x=kw["command"]: _do_func(x),
            class_="TRadiobutton",
            style="TRadiobutton",
            **_setDefaultValues2(kw, {"command", "group", "value", "variable"}),
        )
