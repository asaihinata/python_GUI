from tkinter.ttk import LabelFrame

from sgg._models import _setDefaultValues2

__all__ = ("TFrameLabel",)


class TFrameLabel(LabelFrame):
    def __init__(self, master=None, **kw):
        super().__init__(
            master,
            text=kw["title"],
            class_="TLabelframe",
            style="TLabelframe",
            **_setDefaultValues2(kw, {"title"}),
        )

    @property
    def title(self):
        return self["text"]

    @title.setter
    def title(self, title):
        self["text"] = title
