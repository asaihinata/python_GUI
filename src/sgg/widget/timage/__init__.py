from pathlib import Path
from tkinter import PhotoImage
from tkinter.ttk import Label as ttklabel

from PIL.Image import open
from PIL.ImageTk import PhotoImage

from sgg._widget.image import _Image
from sgg.models import _setDefaultValues1, _setDefaultValues2

__all__ = ("TImage",)


class TImage(ttklabel, _Image):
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
            "justify": None,
            "name": None,
            "padding": None,
            "relief": None,
            "state": "normal",
            "takefocus": "",
            "text": "",
            "textvariable": None,
            "underline": -1,
            "width": "",
            "wraplength": None,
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
            master,
            class_="TLabel",
            style="TLabel",
            image=images,
            **_setDefaultValues2(self._default_dict, {"file"}),
        )
        self.image = images
