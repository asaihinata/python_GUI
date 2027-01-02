from tkinter import BooleanVar
from tkinter import Radiobutton as tkradiobutton

from sgg._models import _do_func, _setDefaultValues

__all__ = ("Radiobutton",)


class Radiobutton(tkradiobutton):
    _group_setting = {}

    def __init__(self, master=None, **kw):
        groupname = kw["group"]
        if not isinstance(groupname, str):
            groupname = "default"
        if groupname in self._group_setting:
            self._variable = self._group_setting[groupname]
        else:
            self._variable = BooleanVar(value=True, name=f"Radio_{groupname}")
            self._group_setting[groupname] = self._variable
        super().__init__(
            master,
            command=lambda x=kw["command"]: _do_func(x),
            variable=self._variable,
            value=self,
            **_setDefaultValues(kw, {"command", "group", "value", "variable"}),
        )
