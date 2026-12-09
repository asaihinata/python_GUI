from tkinter import Variable
from tkinter.ttk import Label

from sgg.models import _setDefaultValues1

__all__ = ("TLabel",)


class TLabel(Label):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._default_dict = {
            "anchor": None,
            "background": "",
            "border": None,
            "borderwidth": None,
            "compound": "",
            "cursor": "",
            "font": None,
            "foreground": "",
            "image": "",
            "justify": None,
            "name": None,
            "padding": None,
            "relief": None,
            "state": "normal",
            "takefocus": "",
            "text": "",
            "underline": -1,
            "width": "",
            "wraplength": None,
        }
        return cls

    def __init__(self, master=None, cnf={}, **kw):
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kw)
        textvariable = Variable(value=self._default_dict["text"])
        super().__init__(
            master,
            textvariable=textvariable,
            class_="TLabel",
            style="TLabel",
            **self._default_dict,
        )
