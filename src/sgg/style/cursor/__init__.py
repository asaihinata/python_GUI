"""
カーソルのスタイルを設定するモジュール

References:
    https://www.tcl-lang.org/man/tcl9.0/TkCmd/cursors.html
"""

from sgg.style.cursor._cursor import Cursor_enum

__all__ = ("Curosr", "Cursor_enum")


class Cursor:
    __slots__ = ("_cursor",)

    def __new__(cls, cursor):
        return cursor if cursor in Cursor_enum else ""

    @staticmethod
    def use_cursor():
        return Cursor_enum
