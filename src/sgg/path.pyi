from pathlib import Path
from typing import Self

from _typeshed import StrPath, Unused

__all__ = ("Paths",)

class Paths(Path):
    def __add__(self, key: StrPath) -> Self: ...
    def __radd__(self, key: StrPath) -> Self: ...
    @classmethod
    def nowfile(cls) -> Self: ...
    @classmethod
    def nowfolder(cls) -> Self: ...
