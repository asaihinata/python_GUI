from inspect import stack
from pathlib import Path

__all__ = ("Paths",)


class Paths(Path):
    __new__ = Path.__new__
    __add__ = Path.__truediv__
    __radd__ = Path.__rtruediv__

    @classmethod
    def nowfile(cls):
        return cls(stack()[1].filename)

    @classmethod
    def nowfolder(cls):
        return cls(stack()[1].filename).parent
