from tkinter import Menu as tkmenu

from sgg._models import _do_func, _setDefaultValues2

__all__ = ("Menu",)


class Menu(tkmenu):
    def __init__(self, master=None, **kw):
        _set_dict = _setDefaultValues2(kw, {"menubar"})
        super().__init__(master, **_set_dict)
        menubar = kw.get("menubar")
        if menubar is not None:
            self._create_menu(menubar, _set_dict)

    def _create_menu(self, menu, kw):
        self.delete(0, "end")
        for menus in menu:
            if not isinstance(menus, dict):
                continue
            for key, val in menus.items():
                submenu = tkmenu(self, **kw)
                self._add_items_recursive(submenu, val)
                self.add_cascade(label=key, menu=submenu)

    def _add_items_recursive(self, menu: tkmenu, item):
        for items in item:
            if items == "---":
                menu.add_separator()
            elif isinstance(items, str):
                menu.add_command(label=items)
            elif isinstance(items, dict):
                menu.add_command(
                    label=items.get("label", ""),
                    command=lambda x=items.get("command", None): _do_func(x),
                )
