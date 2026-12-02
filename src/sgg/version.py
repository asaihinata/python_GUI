"""インストール済みの`sgg`のより詳細なバージョン情報を表示するモジュール"""

from collections import namedtuple
from platform import python_version
from re import split
from tkinter import TclVersion, TkVersion
from typing import final

from matplotlib import __version__ as __matplotlib_version__
from numpy import __version__ as __np_version__
from PIL import __version__ as __pil_version__

__all__ = (
    "__matplotlib_version_info__",
    "__numpy_version_info__",
    "__PIL_version_info__",
    "__py__version_info__",
    "__tclversion_info__",
    "__tkversion_info__",
    "__version__",
    "__version_info__",
)


@final
class _Version:
    __slots__ = ("_major", "_minor", "_micro")
    __match_args__ = ("_major", "_minor", "_micro")

    def __init__(self, ver):
        self._major, self._minor, self._micro = tuple(map(int, split(r"[.]", ver)))

    @property
    def major(self):
        return self._major

    @property
    def minor(self):
        return self._minor

    @property
    def micro(self):
        return self._micro


@final
class _TkVersion:
    __slots__ = ("_major", "_minor")
    __match_args__ = ("_major", "_minor")

    def __init__(self, ver):
        self._major, self._minor = tuple(map(int, split(r"[.]", str(ver))))

    @property
    def major(self):
        return self._major

    @property
    def minor(self):
        return self._minor


def _version_info(ver):
    v = _Version(ver)
    return VersionInfo(v.major, v.minor, v.micro)


def _tkversion_info(ver):
    v = _TkVersion(ver)
    return TkVersionInfo(v.major, v.minor)


VersionInfo = namedtuple("VersionInfo", "major, minor, micro")
TkVersionInfo = namedtuple("TkVersionInfo", "major, minor")

__version__ = "0.0.0"
__version_info__ = _version_info(__version__)
__py__version_info__ = _version_info(python_version())
__tkversion_info__ = _tkversion_info(TkVersion)
__tclversion_info__ = _tkversion_info(TclVersion)
__matplotlib_version_info__ = _version_info(__matplotlib_version__)
__numpy_version_info__ = _version_info(__np_version__)
__PIL_version_info__ = _version_info(__pil_version__)
