from tkinter.ttk import Frame

__all__ = ("TFrame",)


class TFrame(Frame):
    def __init__(self, master=None, **kw):
        super().__init__(master, style="TFrame", class_="TFrame", **kw)
