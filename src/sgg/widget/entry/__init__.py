from tkinter import Entry as tkentry
from tkinter import Variable

from sgg._models import _setDefaultValues2

__all__ = ("Entry",)


class Entry(tkentry):
    def __init__(self, master=None, **kw):
        self._variable = Variable(value=kw["value"])
        super().__init__(
            master,
            textvariable=self._variable,
            **_setDefaultValues2(kw, {"value", "textvariable"}),
        )

    def set(self, value):
        self._variable.set(value=value)
