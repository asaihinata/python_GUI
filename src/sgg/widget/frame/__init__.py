from tkinter import Frame as tkframe

from sgg._models import _setDefaultValues1

__all__ = ("Frame",)


class Frame(tkframe):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._default_dict = {
            "cursor": "",
            "name": None,
            "padx": 0,
            "pady": 0,
            "takefocus": 0,
        }
        return cls

    def __init__(self, master=None, cnf={}, **kw):
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kw)
        super().__init__(master, self._default_dict, class_="Frame")
