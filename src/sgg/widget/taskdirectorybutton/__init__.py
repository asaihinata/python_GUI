import copy
from tkinter.ttk import Button

from sgg._models import _delete_keys
from sgg._widget.askbtn import _Ask_Directory_Btn
from sgg.dialog.opendirectory import AskDirectoryname

__all__ = ("TAskDirectoryButton",)


class TAskDirectoryButton(Button, _Ask_Directory_Btn):
    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._kwargs_dict = copy.copy(kw)
        cls._ask_keyname_set = set(["initialdir", "mustexist", "parent", "title"])
        cls._common_dict = dict()
        for key in cls._ask_keyname_set:
            if key in kw:
                cls._common_dict[key] = kw.pop(key)
        cls._exclusive_dict = kw
        return cls

    def __init__(self, master=None, **kw):
        def _click_ask(kw):
            self._path = AskDirectoryname(**kw)

        super().__init__(
            master,
            command=lambda: _click_ask(self._exclusive_dict),
            class_="TButton",
            style="TButton",
            **_delete_keys(self._common_dict, self._exclusive_dict),
        )
