from tkinter import LabelFrame as tklabelframe

from sgg._models import _setDefaultValues1, _setDefaultValues2

__all__ = ("FrameLabel",)


class FrameLabel(tklabelframe):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._default_dict = {
            "background": None,
            "bd": 2,
            "bg": None,
            "border": 2,
            "borderwidth": 2,
            "cursor": "",
            "fg": None,
            "font": None,
            "foreground": None,
            "labelanchor": "nw",
            "name": None,
            "padx": 0,
            "pady": 0,
            "relief": "groove",
            "takefocus": 0,
            "title": "",
        }
        return cls

    def __init__(self, master=None, cnf={}, **kw):
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kw)
        super().__init__(
            master,
            text=self._default_dict["title"],
            class_="Labelframe",
            **_setDefaultValues2(self._default_dict, {"title"}),
        )

    @property
    def title(self):
        return self["text"]

    @title.setter
    def title(self, title):
        self._default_dict["title"] = title
        self["text"] = title
