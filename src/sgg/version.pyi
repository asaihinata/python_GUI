"""インストール済みの`sgg`のより詳細なバージョン情報を表示するモジュール"""

from typing import Final, NamedTuple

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

class VersionInfo(NamedTuple):
    major: int
    minor: int
    micro: int

class TkVersionInfo(NamedTuple):
    major: int
    minor: int

__version__: Final[str]
__version_info__: Final[VersionInfo]
__py__version_info__: Final[VersionInfo]
__tkversion_info__: Final[TkVersionInfo]
__tclversion_info__: Final[TkVersionInfo]
__matplotlib_version_info__: Final[VersionInfo]
__numpy_version_info__: Final[VersionInfo]
__PIL_version_info__: Final[VersionInfo]
