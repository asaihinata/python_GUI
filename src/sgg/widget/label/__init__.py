from tkinter import Label as tklabel
from tkinter import Variable

__all__ = ("Label",)


class Label(tklabel):
    def __init__(self, master=None, **kw):
        textvariable = Variable(value=kw["text"])
        super().__init__(master, kw, textvariable=textvariable)
