"""例外を収めたモジュール"""

from numpy import dtype
from numpy.exceptions import AxisError

__all__ = (
    "ArrayDTypeError",
    "ColorError",
    "FirstWeekdayError",
    "FraudAxis",
    "FraudLessAxis",
    "FraudMoreAxis",
    "RangeError",
    "VersionError",
)


# 日付関連
class FirstWeekdayError(ValueError):
    """カレンダーの週の開始日の設定に関する例外"""


# 数値関連
class RangeError(ValueError):
    """数値が範囲外に存在する時に発生させる例外"""


# 値関連
class ColorError(ValueError):
    """色に関する例外"""


# バージョン関連
class VersionError(AttributeError):
    """ライブラリのバージョンが不正の時に発生させる例外"""


# 配列関連
class ArrayDTypeError(TypeError):
    """配列のデータ型が不正の場合に発生させる例外"""

    __slots__ = ("type_",)

    def __init__(self, type_, /):
        if isinstance(type_, type):
            self.type_ = type_.__name__
        elif isinstance(type_, dtype):
            self.type_ = type_.names
        else:
            self.type_ = type(type_).__name__

    def __str__(self):
        return f"unsupported type '{self.type_}' for the array"


class FraudAxis(AxisError):
    """配列の次元数が特定の次元数の時に発生させる例外"""


class FraudLessAxis(FraudAxis):
    """配列の次元数が特定の次元数以下の時に発生させる例外"""

    def __str__(self):
        axis = self.axis
        ndim = self.ndim

        if axis is ndim is None:
            return self._msg
        else:
            msg = f"axis {ndim} is out of bounds for array of dimension {axis} or more"
            if self._msg is not None:
                msg = f"{self._msg}: {msg}"
            return msg


class FraudMoreAxis(FraudAxis):
    """配列の次元数が特定の次元数以上の時に発生させる例外"""

    def __str__(self):
        axis = self.axis
        ndim = self.ndim

        if axis is ndim is None:
            return self._msg
        else:
            msg = f"axis {ndim} is out of bounds for an array with {axis} or fewer dimensions"
            if self._msg is not None:
                msg = f"{self._msg}: {msg}"
            return msg
