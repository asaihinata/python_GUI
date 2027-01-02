import copy
from tkinter.ttk import Button

from sgg._widget.askbtn import _Ask_File_Btn
from sgg.dialog.openfile import AskOpenFilename

__all__ = ("TAskFileButton",)


class TAskFileButton(Button, _Ask_File_Btn):
    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._kwargs_dict = copy.copy(kw)
        cls._ask_keyname_set = set(
            [
                "defaultextension",
                "filetypes",
                "initialdir",
                "initialfile",
                "parent",
                "typevariable",
                "title",
            ]
        )
        cls._common_dict = dict()
        for key in cls._ask_keyname_set:
            if key in kw:
                cls._common_dict[key] = kw.pop(key)
        cls._exclusive_dict = kw
        return cls

    def __init__(self, master=None, **kw):
        def _click_ask(kw):
            self._path = AskOpenFilename(**kw)

        super().__init__(
            master,
            command=lambda: _click_ask(self._common_dict),
            class_="TButton",
            style="TButton",
            **self._exclusive_dict,
        )
