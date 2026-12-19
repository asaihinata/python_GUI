import re
from tkinter import Text as tktext

import numpy as np
from numpy.strings import add

from sgg._models import _setDefaultValues1, _setDefaultValues2

__all__ = ("Text", "TextInsert")


class TextInsert:
    __slots__ = ("_text",)

    def __init__(self, text, /):
        if np.isscalar(text):
            text = np.asarray([text], dtype=np.str_)
        else:
            text = np.asarray(text, dtype=np.str_)
        self._text = np.concatenate([add(text[:-1], "\n"), text[-1:]]).tolist()

    def __iter__(self):
        return iter(self._text)

    def __len__(self):
        return len(self._text)

    def __contains__(self, key):
        return key in self._text

    def __reversed__(self):
        return reversed(self._text)


class Text(tktext):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._default_dict = {
            "autoseparators": True,
            "background": None,
            "bd": None,
            "bg": None,
            "blockcursor": False,
            "border": None,
            "borderwidth": None,
            "cursor": "xterm",
            "endline": "",
            "exportselection": True,
            "fg": None,
            "font": None,
            "foreground": None,
            "height": 5,
            "highlightbackground": None,
            "highlightcolor": None,
            "highlightthickness": None,
            "inactiveselectbackground": None,
            "insertbackground": None,
            "insertborderwidth": 0,
            "insertofftime": 300,
            "insertontime": 600,
            "insertunfocussed": "none",
            "insertwidth": None,
            "maxundo": 0,
            "name": None,
            "padx": 1,
            "pady": 1,
            "relief": None,
            "selectbackground": None,
            "selectborderwidth": None,
            "selectforeground": None,
            "setgrid": False,
            "spacing1": 0,
            "spacing2": 0,
            "spacing3": 0,
            "startline": "",
            "state": "normal",
            "tabs": "",
            "tabstyle": "tabular",
            "takefocus": "",
            "text": None,
            "undo": False,
            "width": 40,
            "wrap": "char",
        }
        return cls

    def __init__(self, master=None, cnf={}, **kw):
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kw)
        super().__init__(master, **_setDefaultValues2(self._default_dict, {"text"}))
        text = self._default_dict["text"]
        if text is not None:
            for i in reversed(TextInsert(text)):
                self.insert("1.0", i)

    def configure(self, cnf={}, **kw):
        if not cnf and not kw:
            return super().configure()
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kw)
        super().configure(_setDefaultValues2(self._default_dict, {"text"}))
        text = self._default_dict["text"]
        if text is not None:
            self.all_clear()
            for i in reversed(TextInsert(text)):
                self.insert("1.0", i)

    config = configure

    @property
    def text(self):
        return self.get("1.0", "end")

    @text.setter
    def text(self, text):
        if text is not None:
            self.delete("1.0", "end")
            self._default_dict["text"] = text
            for i in reversed(TextInsert(text)):
                self.insert("1.0", i)

    def all_clear(self):
        self.delete("1.0", "end")

    def all_get(self):
        return self.get("1.0", "end")

    def numberlines(self):
        return int(self.index("end-1c").split(".")[0])

    def add_height(self, add, /):
        if not isinstance(add, int):
            raise TypeError(f"{add}の型が不正です")
        self.config(height=self.cget("height") + add)

    def max_set_height(self):
        return self.config(height=int(self.index("end-1c").split(".")[0]))

    def sub(self, pattern, repl, count=0, flags=0):
        self.text = re.sub(pattern, repl, self.text, count=count, flags=flags)
        return self.text

    def split(self, pattern, repl, count=0, flags=0):
        return re.split(pattern, repl, self.text, count=count, flags=flags)

    def search(self, pattern, flags=0):
        return re.search(pattern, self.text, flags)

    def match(self, pattern, flags=0):
        return re.match(pattern, self.text, flags)

    def fullmatch(self, pattern, flags=0):
        return re.fullmatch(pattern, self.text, flags)

    def findall(self, pattern, flags=0):
        return re.findall(pattern, self.text, flags)
