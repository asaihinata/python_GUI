from collections.abc import Mapping
from os.path import split
from tkinter import Misc, _destroy_temp_root, _get_temp_root
from typing import Any, ClassVar

__all__ = ("Dialog", "_Dialog")


class Dialog:
    command: ClassVar[str | None] = None
    master: Misc | None
    options: Mapping[str, Any]

    def __init__(self, master: Misc | None = None, **options: Any) -> None:
        if master is None:
            master = options.get("parent")
        self.master = master
        self.options = options

    def show(self, **options: Any) -> Any:
        for k, v in options.items():
            self.options[k] = v
        self._fixoptions()
        master = self.master
        if master is None:
            master = _get_temp_root()
        try:
            self._test_callback(master)
            s = master.tk.call(self.command, *master._options(self.options))
            s = self._fixresult(master, s)
        finally:
            _destroy_temp_root(master)
        return s

    def _fixoptions(self):
        pass

    def _fixresult(self, widget, result):
        return result

    def _test_callback(self, master):
        pass


class _Dialog(Dialog):
    def _fixoptions(self):
        try:
            self.options["filetypes"] = tuple(self.options["filetypes"])
        except KeyError:
            pass

    def _fixresult(self, widget, result):
        if result:
            try:
                result = result.string
            except AttributeError:
                pass
            path, file = split(result)
            self.options["initialdir"] = path
            self.options["initialfile"] = file
        self.filename = result
        return result
