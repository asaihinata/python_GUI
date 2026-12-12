"""
References:
    https://docs.python.org/ja/3.15/library/dialog.html#module-tkinter.filedialog
    https://www.tcl-lang.org/man/tcl9.0/TkCmd/chooseDirectory.html
"""

from sgg.dialog._dialog import Dialog

__all__ = ("AskDirectoryname",)


class Directory(Dialog):
    command = "tk_chooseDirectory"

    def _fixresult(self, widget, result):
        if result:
            try:
                result = result.string
            except AttributeError:
                pass
            self.options["initialdir"] = result
        self.directory = result
        return result


class AskDirectoryname:
    __slots__ = ("_path",)

    def __new__(cls, **options):
        cls = super().__new__(cls)
        cls._path = Directory(**options).show()
        return cls

    def __str__(self):
        return str(self._path)

    def __fspath__(self):
        return str(self._path)
