from tkinter import LabelFrame as tklabelframe

from sgg._models import _setDefaultValues2

__all__ = ("FrameLabel",)


class FrameLabel(tklabelframe):
    def __init__(self, master=None, **kw):
        super().__init__(
            master,
            text=kw["title"],
            class_="Labelframe",
            **_setDefaultValues2(kw, {"title"}),
        )

    @property
    def title(self):
        return self["text"]

    @title.setter
    def title(self, title):
        self["text"] = title
