from tkinter import Frame as tkframe

__all__ = ("Frame",)


class Frame(tkframe):
    def __init__(self, master=None, **kw):
        super().__init__(master, kw, class_="Frame")
