from tkinter import Variable
from tkinter.ttk import Entry

from sgg._models import _setDefaultValues2

__all__ = ("TEntry",)


class TEntry(Entry):
    def __init__(self, master=None, **kw):
        self._variable = Variable(value=kw["value"])
        super().__init__(
            master,
            textvariable=self._variable,
            class_="TEntry",
            style="TEntry",
            **_setDefaultValues2(kw, {"value", "textvariable"}),
        )

    def set(self, value):
        self._variable.set(value=value)
