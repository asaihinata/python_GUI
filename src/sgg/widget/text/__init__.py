import re
from tkinter import Text as tktext

import numpy as np
from numpy.strings import add

from sgg._models import _setDefaultValues2

__all__ = ("Text", "TextInsert")


class Text(tktext):
    def __init__(self, master=None, **kw):
        super().__init__(master, **_setDefaultValues2(kw, {"text"}))
        text = kw["text"]
        if text is not None:
            for i in reversed(TextInsert(text)):
                self.insert("1.0", i)

    # def configure(self, cnf={}, **kw):
    #     if not cnf and not kw:
    #         return super().configure()
    #     self._common_dict = _setDefaultValues1(self._common_dict, cnf, **kw)
    #     super().configure(_setDefaultValues2(self._common_dict, {"text"}))
    #     text = self._common_dict["text"]
    #     if text is not None:
    #         self.all_clear()
    #         for i in reversed(TextInsert(text)):
    #             self.insert("1.0", i)

    # config = configure

    @property
    def text(self):
        return self.get("1.0", "end")

    @text.setter
    def text(self, text):
        if text is not None:
            self.delete("1.0", "end")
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
