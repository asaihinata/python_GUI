from pathlib import Path
from tkinter import PhotoImage
from tkinter.ttk import Label

from PIL.Image import open
from PIL.ImageTk import PhotoImage

from sgg._models import _setDefaultValues2
from sgg._widget.image import _Image

__all__ = ("TImage",)


class TImage(Label, _Image):
    def __init__(self, master=None, **kw):
        file = kw["file"]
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
            **_setDefaultValues2(kw, {"file"}),
        )
        self.image = images
