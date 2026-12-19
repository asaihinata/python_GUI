from pathlib import Path
from tkinter import Label as tklabel

from PIL.Image import open
from PIL.ImageTk import PhotoImage

from sgg._models import _setDefaultValues1, _setDefaultValues2
from sgg._widget.image import _Image

__all__ = ("Image",)


class Image(tklabel, _Image):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._default_dict = {
            "activebackground": None,
            "activeforeground": None,
            "anchor": "center",
            "background": None,
            "bd": None,
            "bg": None,
            "bitmap": "",
            "border": None,
            "borderwidth": None,
            "compound": "none",
            "cursor": "",
            "disabledforeground": None,
            "fg": None,
            "font": None,
            "foreground": None,
            "height": 0,
            "highlightbackground": None,
            "highlightcolor": None,
            "highlightthickness": 0,
            "justify": "center",
            "name": None,
            "padx": 1,
            "pady": 1,
            "relief": "flat",
            "state": "normal",
            "takefocus": 0,
            "text": "",
            "textvariable": None,
            "underline": -1,
            "width": 0,
            "wraplength": 0,
            "file": None,
        }
        return cls

    def __init__(self, master=None, cnf={}, **kw):
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kw)
        file = self._default_dict["file"]
        if not isinstance(file, str | Path):
            raise TypeError(f'"{file}"にはファイルパスを指定してください')
        elif isinstance(file, Path):
            file = str(file)
        self._img = open(file)
        images = PhotoImage(self._img)
        super().__init__(
            master, image=images, **_setDefaultValues2(self._default_dict, {"file"})
        )
        self.image = images
