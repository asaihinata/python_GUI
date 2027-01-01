from tkinter.ttk import Notebook

__all__ = ("TNotebook",)


class TNotebook(Notebook):
    def __init__(self, master=None, **kw):
        super().__init__(master, class_="TNotebook", style="TNotebook", **kw)
