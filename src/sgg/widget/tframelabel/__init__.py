from tkinter.ttk import LabelFrame as ttklabelframe

from sgg.models import _setDefaultValues1, _setDefaultValues2

__all__ = ("TFrameLabel",)


class TFrameLabel(ttklabelframe):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._default_dict = {
            "border": None,
            "borderwidth": None,
            "cursor": "",
            "labelanchor": "nw",
            "name": None,
            "padding": None,
            "relief": None,
            "takefocus": "",
            "title": "",
            "underline": -1,
        }
        return cls

    def __init__(self, master=None, cnf={}, **kw):
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kw)
        super().__init__(
            master,
            text=self._default_dict["title"],
            class_="TLabelframe",
            style="TLabelframe",
            **_setDefaultValues2(self._default_dict, {"title"}),
        )

    @property
    def title(self):
        return self["text"]

    @title.setter
    def title(self, title):
        self._default_dict["title"] = title
        self["text"] = title
