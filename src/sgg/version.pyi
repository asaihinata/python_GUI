"""`sgg`のバージョンやライブラリのバージョンのに関する処理を行うモジュール"""

from typing import Final, NamedTuple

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

def _check_module_versions(module: str, version: str) -> None: ...

class VersionInfo(NamedTuple):
    major: int
    minor: int
    micro: int

class TkVersionInfo(NamedTuple):
    major: int
    minor: int

__version__: Final[str]
__version_info__: Final[VersionInfo]
__py_version_info__: Final[VersionInfo]
__tk_version_info__: Final[VersionInfo]
__tkversion_info__: Final[TkVersionInfo]
__tclversion_info__: Final[TkVersionInfo]
__matplotlib_version_info__: Final[VersionInfo]
