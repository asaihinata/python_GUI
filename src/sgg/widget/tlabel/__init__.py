from tkinter import Variable
from tkinter.ttk import Label

__all__ = ("TLabel",)


class TLabel(Label):
    def __init__(self, master=None, **kw):
        textvariable = Variable(value=kw["text"])
        super().__init__(
            master,
            textvariable=textvariable,
            class_="TLabel",
            style="TLabel",
            **kw,
        )
