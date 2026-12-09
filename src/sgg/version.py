"""`sgg`のバージョンやライブラリのバージョンのに関する処理を行うモジュール"""

__lazy_modules__ = (
    "importlib",
    "matplotlib",
    "packaging",
    "platform",
    "tkinter",
)

from collections import namedtuple
from importlib import import_module
from platform import python_version
from re import split
from tkinter import Tcl, TclVersion, TkVersion
from typing import final

from matplotlib import __version__ as __matplotlib_version__
from packaging.version import parse

from sgg.exceptions import VersionError

__all__ = (
    "__matplotlib_version_info__",
    "__py_version_info__",
    "__tk_version_info__",
    "__tclversion_info__",
    "__tkversion_info__",
    "__version__",
    "__version_info__",
    "_check_module_versions",
)


def _check_module_versions(module, version):
    if parse(import_module(module).__version__) < parse(version):
        raise VersionError(f"{module}のバージョンを{version}以上にしてください")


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
__py_version_info__ = _version_info(python_version())
__tk_version_info__ = _version_info(Tcl().eval("info patchlevel"))
__tkversion_info__ = _tkversion_info(TkVersion)
__tclversion_info__ = _tkversion_info(TclVersion)
__matplotlib_version_info__ = _version_info(__matplotlib_version__)
