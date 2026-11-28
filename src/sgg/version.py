"""インストール済みの`sgg`のより詳細なバージョン情報を表示するモジュール"""

from collections import namedtuple
from re import split
from typing import final

from matplotlib import __version__ as __matplotlib_version__
from numpy import __version__ as __np_version__
from PIL import __version__ as __pil_version__

__all__ = (
    "__matplotlib_version_info__",
    "__numpy_version_info__",
    "__version__",
    "__version_info__",
    "__PIL_version_info__",
)


@final
class _Version:
    __slots__ = ("_major", "_minor", "_micro")
    __match_args__ = ("_major", "_minor", "_micro")

    def __init__(self, var):
        self._major, self._minor, self._micro = tuple(map(int, split(r"[.]", var)))

    @property
    def major(self):
        return self._major

    @property
    def minor(self):
        return self._minor

    @property
    def micro(self):
        return self._micro


def _varsion_info(var):
    v = _Version(var)
    return VersionInfo(v.major, v.minor, v.micro)


VersionInfo = namedtuple("VersionInfo", "major, minor, micro")
__version__ = "0.0.0"
__version_info__ = _varsion_info(__version__)
__matplotlib_version_info__ = _varsion_info(__matplotlib_version__)
__numpy_version_info__ = _varsion_info(__np_version__)
__PIL_version_info__ = _varsion_info(__pil_version__)
