import copy
from tkinter.ttk import Button

from sgg._models import _delete_keys, _setDefaultValues2
from sgg._widget.askbtn import _Ask_Color_Btn
from sgg.dialog.chooser import AskColor

__all__ = ("TAskColorButton",)


class TAskColorButton(Button, _Ask_Color_Btn):
    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._kwargs_dict = copy.copy(kw)
        cls._ask_keyname_set = set(["color", "initialcolor", "parent", "title"])
        cls._common_dict = dict()
        for key in cls._ask_keyname_set:
            if key in kw:
                cls._common_dict[key] = kw.pop(key)
        cls._exclusive_dict = kw
        return cls

    def __init__(self, master=None, **kw):
        def _click_ask(kw):
            self._color = AskColor(
                color=kw["color"], **_setDefaultValues2(kw, {"color"})
            )

        super().__init__(
            master,
            class_="TButton",
            style="TButton",
            command=lambda: _click_ask(self._common_dict),
            **_delete_keys(self._exclusive_dict, self._common_dict),
        )
